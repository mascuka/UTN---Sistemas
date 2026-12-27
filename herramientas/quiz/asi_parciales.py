#!/usr/bin/env python3
"""Análisis de Sistemas de Información (ASI): los parciales en papel, resueltos a mano encima.

Cada examen es un PDF: primero la hoja pasada en limpio, como la entregó la cátedra (encabezado de la UTN, el caso, «Se
pide:» con las consignas y sus puntajes, las tablas para marcar y la plantilla de caso de uso), con lo que entra resuelto a
mano en azul (la opción marcada, lo que se completa en los renglones, la respuesta debajo de cada consigna) y el resaltador
en lo que pide cada consigna; después, en hojas aparte, el desarrollo de lo que no entra: el mapa de procesos, el BPMN, el
diagrama de casos de uso con los objetivos, la plantilla completa, el modelo de dominio y los prototipos, dibujados a mano
(asi_dibujos.py). Los enunciados salen de fotos con nombres y notas de alumnos: no se publican, acá van transcriptos.

Salida: material/analisis-de-sistemas-de-informacion/{p1,p2}/parciales/<nombre>.pdf
Desde la raíz: python3 herramientas/quiz/asi_parciales.py [parte del nombre]   (necesita Chromium y pymupdf)
"""
import os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ssl_papel as SP              # noqa: E402  (CSS de la letra a mano, escudo, a_pdf)
import anotar as AN                 # noqa: E402  (chromium)
from asi_dibujos import Dibujo      # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-de-sistemas-de-informacion')
AZUL = '#1d4ed8'

CSS = """
.hj { font-family: Carlito, Calibri, sans-serif; font-size: 11.4pt; line-height: 1.32; color: #111; }
.hj .cab { display: grid; grid-template-columns: 31% 42% 27%; align-items: center; border-bottom: .9pt solid #000; padding-bottom: 5pt; margin-bottom: 9pt; }
.hj .cab .uni { text-align: center; font-size: 6.6pt; line-height: 1.2; color: #222; }
.hj .cab .uni img { width: 17pt; display: block; margin: 0 auto 2pt; }
.hj .cab .t { text-align: center; } .hj .cab .t1 { font-size: 15pt; font-weight: 700; } .hj .cab .t2 { font-size: 12pt; margin-top: 3pt; }
.hj .cab .d { font-size: 10.6pt; line-height: 1.5; }
.hj .alu { display: flex; justify-content: space-between; margin: 0 6pt 10pt; font-size: 11.4pt; }
.hj .caso p { margin: 0; text-indent: 30pt; text-align: justify; }
.hj .caso .somb { background: #d9d9d9; }
.hj .sp { font-weight: 700; text-decoration: underline; margin: 10pt 0 4pt; }
.hj ol.cons { margin: 0; padding-left: 22pt; } .hj ol.cons > li { margin: 0 0 6pt; padding-left: 4pt; font-weight: 700; }
.hj ol.cons > li > * { font-weight: 400; }
.hj ol.cons > li .en { font-weight: 700; }
.hj ul.bl { margin: 3pt 0 3pt 10pt; padding-left: 14pt; font-weight: 700; list-style: disc; } .hj ul.bl li { margin: 3pt 0; }
.hj .mi { font-family: Mano; color: #1d4ed8; font-size: 15pt; line-height: .9; font-weight: 500; }
.hj .ren { display: block; border-bottom: .7pt dotted #555; min-height: 18pt; margin: 2pt 0 0 14pt; font-weight: 400; }
.hj .ren .mi { margin-left: 4pt; }
.hj .rot { margin: 5pt 0 0 6pt; font-weight: 700; }
.hj .mano { margin: 3pt 0 4pt 10pt; font-size: 14pt; font-weight: 400; }
.hj table.sel { border-collapse: collapse; font-size: 10.4pt; line-height: 1.2; }
.hj table.sel th { font-weight: 700; text-align: center; border: .7pt solid #000; padding: 1pt 5pt; background: #fff; }
.hj table.sel td { border: .7pt solid #000; padding: 1pt 5pt; font-weight: 400; vertical-align: middle; }
.hj table.sel td.x { width: 58pt; text-align: center; }
.hj table.sel caption { font-weight: 700; font-style: italic; text-decoration: underline; text-align: left; caption-side: top; padding-bottom: 1pt; }
.hj .con8 { display: flex; gap: 10pt; align-items: flex-start; margin-top: 4pt; font-weight: 400; }
.hj .salto { break-before: page; }
/* plantilla de caso de uso de la cátedra */
.hj .plcab { display: flex; justify-content: space-between; font-size: 10.6pt; margin: 0 0 6pt 30pt; }
.hj table.pl { width: 100%; border-collapse: collapse; font-size: 10.6pt; }
.hj table.pl td { border: .7pt solid #777; padding: 1pt 5pt; height: 15pt; vertical-align: top; }
.hj table.pl td.g { background: #d9d9d9; text-align: center; font-weight: 700; }
.hj table.pl b { font-weight: 700; }
.hj table.pl .mi { font-size: 13.5pt; line-height: 1.05; }
.hj table.pl td.ln { height: auto; padding: 0 5pt; border-top: none; border-bottom: .6pt solid #aaa; }
.hj .cb { display: inline-block; width: 9pt; height: 9pt; border: .8pt solid #222; vertical-align: -1pt; margin: 0 4pt 0 14pt; position: relative; }
.hj .cb svg { position: absolute; left: -3pt; top: -4pt; width: 15pt; height: 15pt; overflow: visible; }
/* 2º parcial 2024 */
.hj .cab2 { display: grid; grid-template-columns: 30% 34% 36%; align-items: center; margin-bottom: 4pt; }
.hj .cab2 .uni { display: flex; gap: 5pt; align-items: center; font-size: 7.6pt; line-height: 1.25; }
.hj .cab2 .uni img { width: 20pt; }
.hj .cab2 .t { text-align: center; } .hj .cab2 .t1 { font-weight: 700; font-size: 11.5pt; } .hj .cab2 .t2 { font-size: 11pt; }
.hj .cab2 .d { font-size: 11pt; line-height: 1.45; }
.hj .alu2 { font-weight: 700; display: flex; gap: 6pt; margin-bottom: 7pt; font-size: 11pt; }
.hj .alu2 span.l { flex: 1; border-bottom: .7pt solid #000; }
.hj h3.caso { font-size: 12.6pt; margin: 0 0 1pt; }
.hj table.rn { width: 100%; border-collapse: collapse; font-size: 10.8pt; line-height: 1.22; margin: 3pt 0 4pt; }
.hj table.rn th { background: #808080; text-align: left; padding: 1pt 4pt; font-weight: 700; }
.hj table.rn td { padding: 3pt 4pt; border-bottom: 3pt solid #fff; border-top: 1pt solid #9a9a9a; vertical-align: middle; }
.hj table.rn td.n { background: #6e6e6e; font-weight: 700; width: 22pt; }
.hj table.rn td.nm { width: 70pt; }
.hj .figder { float: right; margin: 0 0 4pt 8pt; }
.hj ol.cons2 { margin: 0; padding-left: 22pt; } .hj ol.cons2 > li { margin: 0 0 6pt; padding-left: 4pt; }
.hj ol.al { list-style: lower-alpha; margin: 2pt 0 0; padding-left: 26pt; } .hj ol.al li { margin: 1pt 0; }
.hj table.vf { width: 94%; margin: 3pt auto; border-collapse: collapse; font-size: 10.6pt; line-height: 1.15; }
.hj table.vf th { border: .7pt solid #000; font-weight: 700; padding: 0 4pt; }
.hj table.vf td { border: .7pt solid #000; padding: 0 4pt; }
.hj table.vf td.x { width: 60pt; text-align: center; }
.hj table.vf .mi { font-size: 14pt; line-height: .95; }
.hj .ops { font-size: 10.2pt; margin: 1pt 3% 0; line-height: 1.3; display: grid; grid-template-columns: 52% 48%; }
.hj .pie { text-align: right; font-size: 9.6pt; font-weight: 700; margin-top: 10pt; }
.hj .pie b { font-weight: 700; }
.hj table.cu { width: 100%; border-collapse: collapse; font-size: 10.8pt; line-height: 1.2; margin: 4pt 0; }
.hj table.cu td { border: .6pt solid #999; padding: 1.5pt 4pt; vertical-align: top; }
.hj table.cu td.gr { background: #d0d0d0; }
.hj table.cu td.h { background: #d0d0d0; text-align: center; font-weight: 700; }
.hj table.cu td.nro { width: 14pt; text-align: right; padding-right: 3pt; }
.hj table.cu .mi { font-size: 13.5pt; line-height: 1.02; }
.hj table.cu tr.ins td { border-top: none; }
.hj s.t { text-decoration: line-through; text-decoration-color: #1d4ed8; text-decoration-thickness: 1.4pt; }
.hj table.cu td.al { padding: 3pt 8pt 2pt; }
.hj table.cu td.al .mi { display: block; line-height: 1.1; }
.hj .dere { float: right; }
/* evaluación parcial conceptual 2022 */
.hj .cab3 { display: grid; grid-template-columns: 30% 36% 34%; align-items: center; border-bottom: .9pt solid #000; padding-bottom: 4pt; margin-bottom: 8pt; }
.hj .cab3 .uni { text-align: center; font-size: 7.6pt; line-height: 1.25; } .hj .cab3 .uni img { width: 18pt; display: block; margin: 0 auto 2pt; }
.hj .cab3 .t { text-align: center; } .hj .cab3 .t1 { font-size: 16pt; font-weight: 700; } .hj .cab3 .t2 { font-variant: small-caps; font-size: 12pt; margin-top: 2pt; }
.hj .cab3 .t3 { font-size: 11.5pt; } .hj .cab3 .d { font-size: 11.5pt; }
.hj .alu3 { display: grid; grid-template-columns: 1fr auto; row-gap: 6pt; column-gap: 20pt; margin-bottom: 10pt; font-size: 11.5pt; }
.hj .alu3 .r { text-align: right; }
.hj h2.sec { font-size: 13.5pt; margin: 10pt 0 4pt; font-family: 'DejaVu Sans', Verdana, sans-serif; font-weight: 700; letter-spacing: .1pt; }
.hj h2.sec span { font-family: Carlito, Calibri, sans-serif; font-weight: 400; font-size: 11.5pt; letter-spacing: 0; }
.hj .sub { margin: 6pt 0 3pt 22pt; font-weight: 700; } .hj .sub span { font-weight: 400; } .hj .sub .nro { display: inline-block; width: 30pt; }
.hj .preg { margin: 5pt 0 2pt 22pt; font-weight: 700; font-style: italic; }
.hj table.af { width: 96%; margin: 2pt 0 4pt 22pt; border-collapse: collapse; font-size: 11pt; line-height: 1.2; }
.hj table.af th { border: .7pt solid #000; font-weight: 700; padding: 0 4pt; }
.hj table.af td { border: .7pt solid #000; padding: 0 5pt; text-align: justify; }
.hj table.af td.x { width: 58pt; text-align: center; }
.hj table.af .mi { font-size: 15pt; line-height: .95; }
.hj .pie3 { display: grid; grid-template-columns: 1fr 1fr 1fr; border-top: .7pt solid #000; margin-top: 14pt; padding-top: 2pt; font-size: 11pt; }
.hj .pie3 span:nth-child(2) { text-align: center; } .hj .pie3 span:nth-child(3) { text-align: right; }
.hj .pie3 small { grid-column: 1 / 4; font-size: 7pt; }
/* parcial de aplicación práctica 2022 */
.hj .cab4 { display: grid; grid-template-columns: 30% 46% 24%; align-items: center; border-bottom: .8pt solid #000; padding-bottom: 4pt; margin-bottom: 8pt; }
.hj .cab4 .uni { text-align: center; font-size: 7.6pt; line-height: 1.25; } .hj .cab4 .uni img { width: 18pt; display: block; margin: 0 auto 2pt; }
.hj .cab4 .t { text-align: center; font-weight: 700; } .hj .cab4 .t1 { font-size: 12.5pt; } .hj .cab4 .t2 { font-size: 14pt; margin-top: 2pt; }
.hj .cab4 .d { font-weight: 700; font-size: 11.5pt; line-height: 1.5; text-align: right; }
.hj .caso4 p { margin: 0; text-indent: 26pt; text-align: justify; font-size: 11.6pt; line-height: 1.36; }
.hj .caso4 p b.ce { font-size: 13.5pt; }
.hj ol.sp4 { margin: 4pt 0 0; padding-left: 40pt; } .hj ol.sp4 li { margin: 3pt 0; text-align: justify; }
table.pp { width: 100%; border-collapse: collapse; font-family: Carlito, Calibri, sans-serif; font-size: 10.8pt; color: #111; }
table.pp td { border: .9pt solid #333; padding: 3pt 6pt; vertical-align: middle; }
table.pp td.l { background: #c9c9c9; font-weight: 700; width: 25%; }
table.pp td.n { background: #111; color: #fff; text-align: center; font-weight: 700; padding: 1pt 4pt; }
table.pp .mi, table.pp td.m { font-family: Mano; color: #1d4ed8; font-size: 13.5pt; line-height: 1.08; font-weight: 500; }
table.pp td.ln { border-top: .5pt solid #777; border-bottom: .5pt solid #777; }
.hj h3.pp { font-size: 15pt; margin: 0 0 8pt; }
/* desarrollo */
.dev .fila .c .mano { margin: 2pt 0 3pt; font-size: 14pt; }
.dev table.tm { border-collapse: collapse; margin: 4pt 0; font-family: Mano; color: #1d4ed8; font-size: 13.5pt; line-height: 1.05; }
.dev table.tm td, .dev table.tm th { border: .8pt solid #1d4ed8; padding: 1pt 6pt; vertical-align: top; text-align: left; font-weight: 500; }
.dev table.tm th { font-weight: 700; text-align: center; }
.dev .fig { text-align: center; margin: 4pt 0; }
"""

CRUZ = f'<svg viewBox="0 0 15 15"><path d="M2.5 3.2 L12.6 12.4 M12.2 2.6 L3.1 12.8" stroke="{AZUL}" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>'


def cb(x=False): return f'<span class="cb">{CRUZ if x else ""}</span>'
def mi(t): return f'<span class="mi">{t}</span>'
def mano(*ls): return '<div class="mano">' + '<br>'.join(ls) + '</div>'
def ren(t=''): return f'<span class="ren">{mi(t) if t else ""}</span>'
def mk(t): return f'<mark>{t}</mark>'
ATRAS = ' <span class="atras">(sigue atrás)</span>'


def cab_utn(t1, t2, fecha, nota=True):
    d = (f'Nota: ……… (………………)<br>Fecha: {fecha}<br>Puntaje: ………' if nota else f'Fecha: {fecha}')
    return (f'<div class="cab"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
            f'Ing. en Sistemas de Información</div><div class="t"><div class="t1">{t1}</div><div class="t2">{t2}</div></div><div class="d">{d}</div></div>')


def alumno(): return '<div class="alu"><span>Apellido y Nombres: ……………………………………………………………</span><span>Legajo: ……………</span></div>'


def desarrollo(titulo, filas):
    """hoja de desarrollo: el número y el puntaje de la consigna a la izquierda y el desarrollo al lado"""
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


def tabla_mano(cab, filas, anchos=None):
    h = '<table class="tm"><tr>' + ''.join(f'<th{f" style=width:{anchos[i]}" if anchos else ""}>{c}</th>' for i, c in enumerate(cab)) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def plantilla_cu(cab, nombre, actor, secundario, concreto, objetivo, pre, normal, alternativos, exito, fracaso, obs, renglones=(22, 12)):
    """la plantilla de descripción de caso de uso de la cátedra, completada a mano (los renglones vacíos quedan)"""
    def lineas(xs, n):
        filas = ''.join(f'<tr><td class="ln" colspan="4">{mi(x.replace("    ", "&nbsp;" * 6))}</td></tr>' for x in xs)
        return filas + ''.join('<tr><td class="ln" colspan="4">&nbsp;</td></tr>' for _ in range(max(0, n - len(xs))))
    return (cab +
            '<table class="pl">'
            f'<tr><td colspan="4"><b>Nombre Caso de Uso:</b> {mi(nombre)}</td></tr>'
            f'<tr><td colspan="2"><b>Actor Principal:</b> {mi(actor)}</td><td colspan="2"><b>Actor Secundario:</b> {mi(secundario)}</td></tr>'
            f'<tr><td colspan="2"><b>Tipo de Caso de uso</b> {cb(concreto)} Concreto</td><td colspan="2">{cb(not concreto)} Abstracto</td></tr>'
            f'<tr><td colspan="4"><b>Objetivo:</b> {mi(objetivo)}</td></tr>'
            f'<tr><td colspan="4"><b>Pre-Condición:</b> {mi(pre)}</td></tr>'
            '<tr><td class="g" colspan="4">Curso Normal</td></tr>' + lineas(normal, renglones[0]) +
            '<tr><td class="g" colspan="4">Cursos Alternativos</td></tr>' + lineas(alternativos, renglones[1]) +
            f'<tr><td colspan="4" style="height:auto"><b>Post-Condiciones:</b><br><b>Éxito:</b> {mi(exito)}<br><br><b>Fracaso:</b><br><b>EL CU se cancela cuando:</b><br>'
            + '<br>'.join(mi('• ' + f) for f in fracaso) + '<br>&nbsp;</td></tr>'
            f'<tr><td colspan="4" style="height:auto"><b>Observaciones:</b> {mi(obs)}<br>&nbsp;</td></tr></table>')


# ═════════════════════════ 1º parcial 2024 · 2K10 · 03/07/24 · Estetic Center ═════════════════════════
CASO_EC = [
    ('Estetic Center es un centro de estética unisex ubicado en la ciudad de Córdoba Capital, que brinda alternativas en tratamientos estéticos: '
     'solárium, depilación, spa y belleza para hombres y mujeres de diferentes edades. Es líder en belleza facial y corporal. Emplean aparatos de alta '
     'gama para llevar adelante terapias no invasivas, realizados por profesionales altamente calificados, sujetos permanentemente a programas de '
     'capacitación e innovación. Las instalaciones con las que cuenta, son de última tecnología, camas solares, ultracavitadores, aparatos láser para '
     'depilación definitiva, entre otros En la zona se encuentran otros importantes centros de estética, como Soul Esthetic Center y Estética Nueva '
     'Córdoba. La actividad de los centros de estéticas es regulada por la Asociación de Cosmetólogas y Cosmiatras.', False),
    ('Cada tratamiento estético necesita de diferentes cremas o geles, que son provistos en su mayoría por Laboratorios Exel y la empresa Lidherma. '
     'La empresa cuenta con stock propio de cremas y geles específicos para las terapias aplicadas. Cada día la encargada del depósito revisa la '
     'cantidad de cada producto y si llegó a su nivel mínimo de stock realiza un pedido de reposición que envía al encargado de compras.', False),
    ('En compras se recibe el pedido de reposición, el administrativo de compras analiza los productos necesarios y explora los proveedores que los '
     'suministran. Una vez identificados los proveedores se confecciona el pedido de cotización y se lo envía.', False),
    ('Cuando los proveedores envían las cotizaciones, el administrativo de compras las analiza y selecciona el proveedor más conveniente. Si el monto '
     'a comprar excede los $700 mil, se debe solicitar autorización al responsable de finanzas, si no se autoriza se cancela la compra. Si autoriza se '
     'realiza la orden de compra y se la envía al proveedor.', False),
    ('El proveedor envía los productos, el encargado de recepción de productos los recibe junto al Remito y los controla. Una vez realizado el control '
     'se emite el Parte de Recepción por triplicado. Una copia se envía a compras, otra a cuentas a pagar y la última al depósito junto con los '
     'productos para almacenar.', False),
    ('Para la prestación del servicio, cuenta con un amplio margen de horarios para los clientes y atención personalizada. Se trabaja con distintos '
     'medios de pago, con promociones y precios convenientes para los clientes. Para la atención, el cliente debe solicitar un turno; la recepcionista '
     'le solicita el tipo de tratamiento que desea realizarse y en base a la disponibilidad de día, hora y profesional se le asigna el turno, '
     'ingresando los datos del clientes si es que no figuraba ya registrado. El comprobante del turno generado se envía al mail del cliente.', True),
    ('Cuando se presenta el cliente para su atención, la recepcionista verifica en los registros que el Cliente tenga turno asignado y si lo tiene le '
     'indica que se dirija a la Caja para abonar. Se le cobra la atención, previa consulta sobre forma de pago de preferencia, generando la factura y '
     'el comprobante de tarjeta si corresponde y se indica el sector donde debe esperar el llamado del profesional para efectuar el tratamiento '
     'correspondiente. Finalizado el tratamiento, el profesional registra los detalles del servicio realizado y los productos utilizados', True),
]


def fig_cu_agencia():
    """el fragmento de diagrama de casos de uso de la consigna 8, como viene impreso"""
    D = Dibujo(300, 190, mano=False)
    D.casos_de_uso([('v', 38, 62, 'Vendedor'), ('s', 38, 162, 'Sistema Entidad Cobro')],
                   [('c7', 165, 26, '7. Registrar Cliente', 50), ('c4', 150, 98, '4. Registrar venta de servicio turístico', 54),
                    ('c5', 252, 98, '5. Registrar Pasajero de paquete turístico', 44)],
                   [('v', 'c7', 'asoc>'), ('v', 'c4', 'asoc>'), ('c7', 'c4', 'ext'), ('c4', 'c5', 'inc'), ('c4', 's', 'asoc>')], ry=18, tam=7.2)
    return D.svg(285)


def ec_hoja():
    caso = ''.join(f'<p{" class=somb" if s else ""}>{t}</p>' for t, s in CASO_EC)
    filas8 = [('El caso de uso Registrar Venta de servicio turístico incorpora de manera implícita al caso de uso Registrar cliente.', True),
              ('El caso de uso Registrar Cliente es un caso de uso abstracto.', False),
              ('El actor Sistema de Entidad Cobro es un actor secundario.', True),
              ('El caso de uso Registrar Pasajero de paquete turístico es un caso de uso concreto.', False),
              ('El caso de uso Registrar Pasajero de paquete turístico es llamado por un curso alternativo del caso de uso Registrar Venta de Servicio turístico.', False)]
    t8 = ('<table class="sel"><caption>Indicar cuál/es de las siguientes afirmaciones es/son correcta/s ( 10 pts.)</caption>'
          '<tr><th>AFIRMACIÓN</th><th>SELECCIÓN</th></tr>' + ''.join(f'<tr><td>{a}</td><td class="x">{mi("X") if x else ""}</td></tr>' for a, x in filas8) + '</table>')
    cab = cab_utn('PRIMER PARCIAL', 'Análisis de Sistemas de Información', '03/07/24')
    return (f'<div class="hj">{cab}{alumno()}<div class="caso">{caso}</div>'
            '<div class="sp">Se pide:</div><ol class="cons">'
            f'<li><span class="en">Realiza el {mk("Mapa de Proceso de Negocio")} correspondiente al caso de estudio descripto, teniendo en cuenta no solo lo explicitado, sino también lo necesario '
            'para el correcto funcionamiento del negocio. Diferencie los distintos tipos de procesos (10 Pts.)</span>' + mano('Mapa de procesos con los tres tipos.' + ATRAS) + '</li>'
            f'<li><span class="en">Modelar a través de {mk("BPMN el proceso esencial")}. (10 Pts,)</span>' + mano('Proceso esencial: «Brindar tratamiento estético».' + ATRAS) + '</li>'
            f'<li><span class="en">Identifique señalando {mk("RF")} (Requerimiento Funcional) o {mk("RNF")} (Requerimiento No Funcional) cuáles de los siguientes postulados se corresponde con esa '
            f'categorización; para las afirmaciones que no correspondan a requerimientos indique {mk("NC")} (No corresponde): (4 pts)</span><ul class="bl">'
            f'<li>{mi("RF")}&nbsp; El sistema deberá permitir registrar turno para tratamiento estético</li>'
            f'<li>{mi("NC")}&nbsp; El paciente podrá solicitar turno en forma telefónica o personalmente.</li>'
            f'<li>{mi("RNF")}&nbsp; El formato del comprobante de turno a enviar deberá ser “.PDF”</li>'
            f'<li>{mi("RF")}&nbsp; Verificar turno del cliente</li></ul></li>'
            '</ol></div>'
            f'\x00<div class="hj">{cab}<ol class="cons" start="4">'
            f'<li><span class="en">Explique por qué la siguiente afirmación {mk("NO constituye un Requerimiento")} del sistema. (4 pts)</span>'
            '<div style="text-align:center;margin:3pt 0;font-weight:400">“La Secretaria envía al cliente el comprobante de turno vía mail”</div>'
            + mano('Porque describe una actividad que hace una persona (la secretaria) en el proceso de negocio,',
                   'no algo que tenga que hacer el sistema. Un requerimiento dice qué debe hacer el sistema (RF)',
                   'o qué condición debe cumplir (RNF), con el sistema como sujeto.') + '</li>'
            f'<li><span class="en">Convierta la afirmación de la consigna anterior en: (10 pts)</span>'
            '<div class="rot">-&nbsp; Un requerimiento funcional:</div>' + ren('Enviar automáticamente al mail del cliente el comprobante del turno registrado.') +
            '<div class="rot">-&nbsp; Un requerimiento No Funcional</div>' + ren('El comprobante de turno deberá enviarse por mail, en formato PDF, al registrar el turno.') + '</li>'
            f'<li><span class="en">Enumera {mk("dos requerimientos funcionales")} que resuelvan necesidades de información de la fracción del proceso de negocio enmarcada más arriba. '
            f'Establece la {mk("vinculación de cada requerimiento con el modelo")} realizado con BPMN. (10 Pts.):</span>'
            '<div class="rot">a)</div>' + ren('Registrar turno → actividad «Asignar turno» (Recepcionista).') +
            '<div class="rot">b)</div>' + ren('Registrar cobro de turno → actividades «Cobrar…» y «Emitir factura» (Cajero).') + '</li>'
            f'<li><span class="en">Poniéndose en lugar de dueño del local defina al menos {mk("2 posibles requerimientos no funcionales")} que pudieran ser parte de este dominio y '
            'explique por qué son no funcionales. ( 10 ptos)</span>'
            + mano('a) Solo podrán ingresar al sistema usuarios registrados, con usuario y contraseña.',
                   'b) El sistema deberá funcionar en entorno web, desde la recepción, la caja y los consultorios.',
                   'Son no funcionales porque no agregan una función: ponen condiciones de seguridad y de',
                   'entorno sobre cómo debe funcionar el sistema.') + '</li>'
            f'<li><span class="en">Considerando el siguiente fragmento de un diagrama de casos de uso para el sistema Gestión de agencia de viajes:</span>'
            f'<div class="con8"><div>{fig_cu_agencia()}</div><div>{t8}</div></div></li>'
            f'<li><span class="en">Para la porción de texto sombrada Construir el {mk("Diagrama de Casos de Uso")} identificando todos los casos de uso esenciales y dos de soporte. '
            f'Defina el {mk("objetivo de cada caso de uso")} modelado. (20 Pts)</span>' + mano('7 CU esenciales y 2 de soporte.' + ATRAS) + '</li>'
            f'<li><span class="en">Describe, a través de {mk("Plantilla de especificación de Caso de uso")} la <b>funcionalidad que resuelve el cobro del tratamiento al cliente</b>. '
            '<u>Observación</u>: No hace falta repetir el objetivo del CU ya que el mismo debe incluirse en la consigna 9. (12 pts)</span>'
            + mano('CU «Registrar cobro de turno» en la plantilla.' + ATRAS) + '</li>'
            '</ol></div>')


def ec_mapa():
    D = Dibujo(690, 222)
    D.mapa([('Procesos estratégicos', ['Definir tratamientos y precios', 'Definir medios de pago y promociones', 'Planificar la capacitación de los profesionales'], 'chevron'),
            ('Proceso esencial', ['Brindar tratamiento estético'], 'chevron'),
            ('Procesos de soporte', ['Comprar cremas y geles', 'Pagar a proveedores', 'Liquidar sueldos', 'Mantener aparatos e instalaciones'], 'caja')],
           ancho_rot=104, alto=60, tam=15)
    return D.svg()


def ec_bpmn():
    """el proceso esencial (la porción sombreada): los carriles en columnas y el flujo de arriba hacia abajo"""
    D = Dibujo(690, 1345)
    Y = dict(i=60, t1=118, t2=190, g1=262, g2=330, tr=392, g3=452, t3=512, t4=582, e1=650, t5=712, g4=790,
             t6=790, g5=858, t7=928, g6=1000, t9=1062, t10=1132, t11=1132, t12=1222, f=1302)
    D.bpmn_v([('Recepcionista', 262), ('Cajero', 236), ('Profesional', 184)], {
        'i': ('ini_msg', Y['i'], 0, 'Cliente solicita turno'),
        't1': ('tarea', Y['t1'], 0, 'Solicitar tipo de tratamiento'),
        't2': ('tarea', Y['t2'], 0, 'Verificar disponibilidad de día, hora y profesional', 0, 100),
        'db1': ('db', Y['t2'], 0, 'Turnos', -96),
        'g1': ('gw', Y['g1'], 0, '¿Hay disponibilidad?'),
        'fx1': ('fin_x', Y['g1'] + 2, 0, '', 98),
        'g2': ('gw', Y['g2'], 0, '¿Cliente registrado?'),
        'tr': ('tarea', Y['tr'], 0, 'Registrar datos del cliente', 72, 80),
        'db2': ('db', Y['tr'], 0, 'Clientes', -96),
        'g3': ('gw', Y['g3'], 0, ''),
        't3': ('tarea', Y['t3'], 0, 'Asignar turno'),
        't4': ('tarea', Y['t4'], 0, 'Enviar comprobante de turno al mail del cliente', 0, 100),
        'd1': ('doc', Y['t4'], 0, 'Comprobante de turno', -96),
        'e1': ('msg', Y['e1'], 0, 'Cliente se presenta'),
        't5': ('tarea', Y['t5'], 0, 'Verificar turno asignado'),
        'g4': ('gw', Y['g4'], 0, '¿Tiene turno?'),
        'fx2': ('fin_x', Y['g4'] + 74, 0, ''),
        't6': ('tarea', Y['t6'], 1, 'Consultar forma de pago', 0),
        'g5': ('gw', Y['g5'], 1, ''),
        't7': ('tarea', Y['t7'], 1, 'Cobrar en efectivo', -58, 84),
        't8': ('tarea', Y['t7'], 1, 'Cobrar con tarjeta', 58, 84),
        'd2': ('doc', Y['t7'] + 56, 1, '', 86),
        'g6': ('gw', Y['g6'], 1, ''),
        't9': ('tarea', Y['t9'], 1, 'Emitir factura'),
        'd3': ('doc', Y['t9'], 1, 'Factura', -78),
        't10': ('tarea', Y['t10'], 1, 'Indicar sector de espera'),
        't11': ('tarea', Y['t11'], 2, 'Llamar al cliente y realizar el tratamiento', 0, 96),
        't12': ('tarea', Y['t12'], 2, 'Registrar detalle del servicio y productos utilizados', 0, 104),
        'db3': ('db', Y['t12'] + 64, 2, 'Servicios', -60),
        'f': ('fin', Y['f'], 2, 'Tratamiento realizado'),
    }, [
        ('i', 't1'), ('t1', 't2'), ('t2', 'g1'), ('g1', 'fx1', 'No'), ('g1', 'g2', 'Sí'), ('g2', 'tr', 'No'), ('g2', 'g3', 'Sí'),
        ('tr', 'g3', '', None, ('b', 'r')), ('g3', 't3'), ('t3', 't4'), ('t4', 'e1'), ('e1', 't5'), ('t5', 'g4'),
        ('g4', 'fx2', 'No'), ('g4', 't6', 'Sí'), ('t6', 'g5'), ('g5', 't7', 'Efectivo', None, ('l', 't')), ('g5', 't8', 'Tarjeta', None, ('r', 't')),
        ('t7', 'g6', '', None, ('b', 'l')), ('t8', 'g6', '', None, ('b', 'r')), ('g6', 't9'), ('t9', 't10'), ('t10', 't11'), ('t11', 't12'),
        ('t12', 'f'),
    ], asoc=[('db1', 't2'), ('db2', 'tr'), ('d1', 't4'), ('d2', 't8'), ('d3', 't9'), ('db3', 't12')])
    D.texto(D._G['fx1'][1], D._G['fx1'][2] + 22, 'Sin turno disponible', tam=11.5)
    D.texto(D._G['fx2'][1] + 16, D._G['fx2'][2], 'Sin turno: no se atiende', tam=11.5, ancla='start', ancho=100)
    D.texto(D._G['d2'][1], D._G['d2'][2] + 24, 'Comprobante de tarjeta', tam=11, ancho=90)
    D.texto(D._G['g5'][1] - 8, D._G['g5'][2] - 31, '¿Forma de pago?', tam=11.5, ancla='end')
    return D.svg()


def ec_cu():
    D = Dibujo(690, 622)
    D.casos_de_uso(
        [('r', 52, 135, 'Recepcionista'), ('c', 52, 392, 'Cajero'), ('p', 640, 270, 'Profesional'),
         ('a', 640, 392, 'Sistema autorizador de tarjetas'), ('e', 52, 522, 'Encargado del centro')],
        [('u1', 245, 80, '1. Registrar turno', 80), ('u2', 452, 48, '2. Registrar cliente', 80), ('u3', 452, 132, '3. Emitir comprobante de turno', 84),
         ('u4', 245, 196, '4. Consultar turno del cliente', 84), ('u5', 452, 232, '5. Consultar turnos pendientes de atención', 88),
         ('u6', 452, 312, '6. Registrar tratamiento realizado', 88), ('u7', 320, 392, '7. Registrar cobro de turno', 84),
         ('u8', 300, 486, '8. Registrar medio de pago', 82), ('u9', 300, 568, '9. Registrar promoción', 80)],
        [('r', 'u1', 'asoc>'), ('r', 'u4', 'asoc>'), ('u2', 'u1', 'ext'), ('u1', 'u3', 'inc'),
         ('p', 'u5', 'asoc>'), ('p', 'u6', 'asoc>'), ('c', 'u7', 'asoc>'), ('u7', 'a', 'asoc>'),
         ('e', 'u8', 'asoc>'), ('e', 'u9', 'asoc>')],
        sistema=(128, 10, 438, 604, 'Sistema de gestión de Estetic Center'), ry=25, tam=13.5)
    return D.svg()


EC_OBJ = [
    ('1', 'Registrar turno', 'E', 'Registrar el turno de un cliente para un tratamiento, según la disponibilidad de día, hora y profesional.'),
    ('2', 'Registrar cliente', 'E', 'Registrar los datos de un cliente que no figura registrado (extiende a 1).'),
    ('3', 'Emitir comprobante de turno', 'E', 'Generar el comprobante del turno y enviarlo al mail del cliente (incluido en 1).'),
    ('4', 'Consultar turno del cliente', 'E', 'Verificar que el cliente que se presenta tenga un turno asignado.'),
    ('5', 'Consultar turnos pendientes de atención', 'E', 'Mostrar al profesional los clientes con turno cobrado que esperan su llamado.'),
    ('6', 'Registrar tratamiento realizado', 'E', 'Registrar el detalle del servicio realizado y los productos utilizados.'),
    ('7', 'Registrar cobro de turno', 'E', 'Registrar el cobro del tratamiento en la forma de pago elegida, generando la factura y el comprobante de tarjeta si corresponde.'),
    ('8', 'Registrar medio de pago', 'S', 'Registrar los medios de pago que acepta el centro.'),
    ('9', 'Registrar promoción', 'S', 'Registrar las promociones vigentes y sus condiciones.'),
]


def ec_plantilla():
    cab = '<div class="plcab"><span>Nombre:</span><span>Legajo:</span><span>Análisis y Sistemas de Información – 2k10</span></div>'
    normal = ['1. El Cajero selecciona la opción «Registrar cobro de turno».',
              '2. El sistema solicita se ingrese el tipo y número de documento del cliente.',
              '3. El Cajero ingresa el tipo y número de documento del cliente.',
              '4. El sistema busca el turno del cliente para el día de hoy, verifica que exista y que no',
              '    esté cobrado, y muestra cliente, tratamiento, profesional, hora e importe.',
              '5. El sistema busca y muestra las formas de pago y las promociones vigentes, y solicita',
              '    se seleccione la forma de pago.',
              '6. El Cajero selecciona la forma de pago efectivo.',
              '7. El sistema calcula y muestra el importe a cobrar (con la promoción, si corresponde)',
              '    y solicita confirmación.',
              '8. El Cajero confirma el cobro.',
              '9. El sistema registra el cobro, genera e imprime la factura y actualiza el estado',
              '    del turno a «Cobrado».',
              '10. El sistema muestra el sector donde el cliente debe esperar al profesional.',
              '11. Fin del CU.']
    alt = ['A1: Paso 4: no existe turno del cliente para hoy o ya está cobrado.',
           '      A1.1 El sistema informa la situación. A1.2 Se cancela el CU.',
           'A2: Paso 6: el Cajero selecciona tarjeta de débito o de crédito.',
           '      A2.1 El sistema solicita los datos de la tarjeta. A2.2 El Cajero los ingresa.',
           '      A2.3 Al confirmar (paso 8), el sistema pide autorización al Sistema autorizador',
           '      de tarjetas, que la aprueba; genera el comprobante de tarjeta y sigue en el paso 9.',
           'A3: Paso A2.3: el Sistema autorizador rechaza la transacción.',
           '      A3.1 El sistema informa el rechazo. A3.2 Vuelve al paso 5.',
           'A4: Paso 8: el Cajero no confirma el cobro. A4.1 Se cancela el CU.']
    return plantilla_cu(cab, 'Registrar cobro de turno', 'Cajero', 'Sistema autorizador de tarjetas', True, '(ver consigna 9)',
                        'El Cajero está logueado en el sistema con una sesión activa.', normal, alt,
                        'Cobro registrado, factura (y comprobante de tarjeta, si corresponde) emitida y turno en estado «Cobrado».',
                        ['No existe turno del cliente para hoy, o ya fue cobrado.', 'El Cajero no confirma el cobro.'],
                        'El Cajero puede cancelar el CU en cualquier momento antes de confirmar el cobro.', renglones=(17, 10))


def ec_paginas():
    t = '1º parcial · 2K10 · 03/07/2024 · Estetic Center'
    obj = tabla_mano(['Nº', 'Caso de uso', 'Tipo', 'Objetivo'], EC_OBJ, ['18pt', '140pt', '30pt', 'auto'])
    h1, h2 = ec_hoja().split('\x00')
    return [
        ('largo', h1), ('largo', h2),
        ('largo:240', desarrollo(t, [('1', '10', f'<div class="fig">{ec_mapa()}</div>')])),
        ('largo:240', desarrollo(t, [('2', '10', f'<div class="fig">{ec_bpmn()}</div>')])),
        ('largo:240', desarrollo(t, [('9', '20', f'<div class="fig">{ec_cu()}</div>' + mano('E: esencial · S: de soporte') + obj)])),
        ('largo', f'<div class="hj">{ec_plantilla()}</div>'),
    ]


# ═════════════════════════ 2º parcial 2024 · 2K7 · 23/10/24 · Comercio de venta de bicicletas ═════════════════════════
def cab_2p(t1, fecha, curso):
    return (f'<div class="cab2"><div class="uni"><img src="{SP.escudo_uri()}" alt=""><div>Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
            f'Ing. en Sistemas de Información</div></div><div class="t"><div class="t1">{t1}</div><div class="t2">Análisis de Sistemas de Información</div></div>'
            f'<div class="d">Puntaje: ……… Nota: …… (……………)<br>Fecha: {fecha}</div></div>'
            f'<div class="alu2">Apellido y Nombre<span class="l"></span>Legajo: <span class="l" style="flex:.45"></span>Curso: {curso}</div>')


BI_RN = [('01', 'Tipo Cliente', 'Se trabaja con dos tipos de clientes: Grandes clientes y pequeños clientes. La categorización la realiza la Gerencia de Ventas en base a los '
          'siguientes parámetros: Categoría tributaria del cliente (condición inicialmente considerada para clientes nuevos), volumen de compras del año anterior, '
          'cumplimiento de plazos de pago (las últimas dos para clientes ya registrados)'),
         ('02', 'Descuentos', 'Todos los meses se dispone de descuentos especiales para pequeños clientes, consistente en un % de descuento para ciertas fechas del mes.'),
         ('03', 'Formas de Pago', 'El cliente puede pagar en efectivo, débito o con tarjeta de crédito. En el caso de tarjeta de crédito debe elegir el plan de pago que ofrece la '
          'tarjeta seleccionada de todas las que el comercio ofrece.'),
         ('04', 'Registración de cliente', 'Para registrar un cliente debe contarse mínimamente con los siguientes datos: nombre, mail, domicilio, tipo de contribuyente frente al '
          'IVA y número de CUIT y/o CUIL. Se le asigna un número generado de forma correlativa.')]


def fig_producto_tipo():
    D = Dibujo(330, 240, mano=False)
    D.clases([('p', 4, 4, 'Producto', ['codigo', 'nombre', 'descripcion', 'tipo : Tipo', 'rodado', 'stock', 'precioCostoActual', 'precioVentaActual'],
               ['crear ( )', 'mostrarDatos ( )', 'mostrarTipo ( )', 'mostrarStock ( )', '... otras ( )'], 118),
              ('t', 226, 44, 'Tipo', ['nombre', 'descripcion'], ['crear ( )', 'mostrarDatos ( )'], 100)],
             [('p', 't', 'asoc', '', '1', [(170, 80)])], tam=9)
    return D.svg(300)


def bi_hoja1():
    rn = ('<table class="rn"><tr><th>Nº</th><th>Nombre RN</th><th>Regla de Negocio</th></tr>'
          + ''.join(f'<tr><td class="n">{n}</td><td class="nm">{nm}</td><td>{t}</td></tr>' for n, nm, t in BI_RN) + '</table>')
    vf = [('Una clase se define mediante sus atributos, comportamiento y relaciones.', 'V'),
          ('Los objetos modelan conceptos reales que debe manejar el sistema que se está construyendo.', 'F'),
          ('La abstracción se centra en la visión externa de los elementos del dominio de problema', 'V'),
          ('Los elementos esenciales del POO son abstracción, encapsulamiento, jerarquía e identidad.', 'F'),
          ('El encapsulamiento permite a los objetos conocer el valor de los atributos de otros objetos.', 'F')]
    t3 = '<table class="vf"><tr><th>AFIRMACIÓN</th><th>V-F</th></tr>' + ''.join(f'<tr><td>{a}</td><td class="x">{mi(v)}</td></tr>' for a, v in vf) + '</table>'
    ers = [('Clientes del sistema', 'c'), ('Ingenieros de prueba del sistema', 'a'), ('Administradores del proyecto', 'e')]
    t4 = ('<table class="vf"><tr><th>Usuario documento de ERS</th><th>¿Para qué la usan? Indique la letra o escriba lo que corresponde</th></tr>'
          + ''.join(f'<tr><td style="width:38%">{u}</td><td>&nbsp;{mi(l)}</td></tr>' for u, l in ers) + '</table>'
          '<div class="ops"><span><b>a.</b> Utilizan la ERS para desarrollar las pruebas del sistema</span><span><b>b.</b> Utilizan la ERS para crear el diseño del sistema</span>'
          '<span><b>c.</b> Validan los requerimientos especificados en la ERS</span><span><b>d.</b> La utilizan para describir los requerimientos en detalle</span>'
          '<span style="grid-column:1/3"><b>e.</b> Utilizan la ERS como entrada para la planificación del proyecto</span></div>')
    return (f'<div class="hj">{cab_2p("SEGUNDO PARCIAL", "23/10/24", "2K7")}'
            '<h3 class="caso">CASO DE ESTUDIO: Comercio de venta de bicicletas</h3>'
            '<div class="caso"><p>La empresa cuenta con amplia trayectoria en la provincia en la venta de bicicletas, patines, monopatines y rodados infantiles. El proceso de '
            'comercialización de sus productos contempla las siguientes reglas de negocio:</p></div>' + rn +
            '<div><u>Considerar también</u>:</div>'
            '<p style="margin:3pt 0;text-align:justify"><b>Emisión de factura</b>: Como comprobante de la venta realizada al cliente y de su respectivo pago se emite la factura '
            'correspondiente, vía conexión directa del sistema con los Web Services de la AFIP.</p>'
            '<p style="margin:3pt 0 6pt;text-align:justify"><b>Emisión de reporte</b>: Todos los días, al cierre de las actividades, se debe informar el monto total recaudado por cada forma de pago.</p>'
            '<div class="sp">Resolver las siguientes consignas:</div>'
            f'<div class="figder">{fig_producto_tipo()}</div><ol class="cons2">'
            f'<li>Se muestran dos clases correspondientes al dominio presentado. Indique {mk("cuál es la relación")} modelada entre las dos clases y <b><u>explique en detalle</u></b> la misma. (10 pts)'
            + mano('Asociación unidireccional, navegable de Producto a Tipo: cada Producto conoce a un solo Tipo (multiplicidad 1, atributo '
                   'tipo: Tipo y mostrarTipo()). Del lado de Producto no figura la multiplicidad: un Tipo clasifica a muchos productos (0..*) y no los '
                   'conoce. Patrón #12 Asociación – otra asociación.') + '</li>'
            f'<li style="clear:both">Construir el {mk("Modelo de Objetos de Dominio")} que represente la situación descripta, a través del diagrama de Clases (considere las clases ya modeladas en la consigna 1, '
            'no hace falta transcribir completas): (40 pts)<ol class="al">'
            f'<li>Definir las clases con la identificación de {mk("atributos")} correspondientes. (20 Pts.)</li>'
            f'<li>Graficar las relaciones entre las clases identificando para las asociaciones, {mk("multiplicidad y navegabilidad")}, aplicando los {mk("patrones")} estructurales para modelado de dominio (10 Pts.)</li>'
            f'<li>Completar las clases con las {mk("responsabilidades")} que permitan informar acerca de todo lo planteado en la situación descripta. (10 Pts.)</li></ol>'
            + mano('Diagrama de clases del dominio con 12 clases.' + ATRAS) + '</li>'
            f'<li>Paradigma Orientado a Objetos. Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación. (5 pts){t3}</li>'
            f'<li><b>Especificación de Requerimientos:</b> {mk("Complete el siguiente cuadro")} (6 pts){t4}</li></ol>'
            '<div class="pie">Página <b>1</b> de <b>2</b></div></div>')


def t(x): return f'<s class="t">{x}</s>'


def bi_hoja2():
    pasos = [
        '<b>Vendedor (Ven)</b>: Selecciona la opción “Registrar venta”',
        '<b>Sistema</b> muestra los clientes registrados y solicita se seleccione uno.',
        '<b>Ven:</b> Selecciona el cliente',
        f'{t("Se muestran")} {mi("Sistema muestra")} los datos del cliente: nombre, mail, tipo de contribuyente{mi(", tipo de cliente")}.',
        f'<b>Sistema</b> solicita se seleccione <b>{t("cada")}</b> {mi("un")} producto para la venta',
        f'<b>Ven:</b> Selecciona {t("cada")} {mi("el")} producto.',
        '<b>Sistema</b> muestra los datos del producto: código, nombre, tipo, marca, rodado, precio de venta actual.',
        f'<b>Sistema</b> solicita se ingrese la cantidad a vender {t("de <b>cada</b> producto")}.',
        None,
        f'<b>Sistema</b> calcula y muestra: el importe total para cada producto a vender, {t("el importe total de descuento -si corresponde-,")} el monto total de la venta. {mi("(descuento → A3)")}',
        '<b>Sistema</b> solicita se seleccione la forma de pago.',
        f'<b>Ven</b> selecciona {t("forma de pago que no es con tarjeta de crédito")} {mi("la forma de pago: efectivo o débito")}.',
        '<b>Sistema</b> solicita se confirme la venta.',
        '<b>Ven</b> confirma la venta.',
        t('<b>Sistema</b> genera el número de factura y lo muestra.') + ' ' + mi('(va después del 15)'),
        '<b>Sistema</b> registra la venta al cliente con el detalle de productos vendidos y la forma de pago seleccionada, actualizando el stock de los productos vendidos.',
        None,
        '<b>Sistema</b> imprime la factura.']
    filas, n = '', 0
    for pz in pasos:
        if pz is None:
            txt = (mi('8.1 Ven ingresa la cantidad. 8.2 Sistema verifica que haya stock. 8.3 Se repiten los pasos 5 a 8.2 por cada producto.') if n == 8
                   else mi('Sistema solicita a la AFIP (Web Services) la autorización, genera la factura y muestra su número.'))
            filas += f'<tr class="ins"><td class="nro">{mi("+")}</td><td colspan="2">{txt}</td></tr>'
            continue
        n += 1
        filas += f'<tr><td class="nro">{n}.</td><td colspan="2">{pz}</td></tr>'
    alt = [(0, 'A1: Paso 3: el cliente no está registrado.'),
           (1, 'A1.1 Ven selecciona registrar cliente y se llama al CU “Registrar cliente”.'),
           (1, 'A1.2 Si se registró, sigue en el paso 4; si no, mensaje “Cliente no fue registrado – No se puede registrar la venta” y se cancela el CU.'),
           (0, 'A2: Paso 8.2: no hay stock suficiente del producto.'),
           (1, 'A2.1 Sistema informa el stock disponible y vuelve al paso 8.'),
           (0, 'A3: Paso 9: el cliente es pequeño y hay un descuento vigente para la fecha.'),
           (1, 'A3.1 Sistema calcula y muestra el importe de descuento y el monto total con descuento. Sigue en el paso 10.'),
           (0, 'A4: Paso 11: Ven selecciona tarjeta de crédito.'),
           (1, 'A4.1 Sistema muestra las tarjetas que acepta el comercio y solicita se seleccione una. A4.2 Ven selecciona la tarjeta.'),
           (1, 'A4.3 Sistema muestra los planes de pago de esa tarjeta y solicita se seleccione uno. A4.4 Ven selecciona el plan. Sigue en el paso 12.'),
           (0, 'A5: Paso 13: Ven no confirma la venta. A5.1 Se cancela el CU.'),
           (0, 'A6: Ven cancela el CU en cualquier momento previo a su confirmación. A6.1 Se cancela el CU.')]
    alt_h = ''.join(f'<span class="mi" style="padding-left:{24 * n}pt">{a}</span>' for n, a in alt)
    cu = ('<table class="cu">'
          '<tr><td class="gr" colspan="2">Nombre del caso de uso: <b>Registrar Venta</b></td><td class="gr" style="width:28%">Nro. de orden: 3</td></tr>'
          f'<tr><td colspan="2">Actor Principal: <b>Vendedor (Ven)</b></td><td>Actor Secundario: <b>{t("No Aplica")}</b> {mi("AFIP (Web Services)")}</td></tr>'
          '<tr><td colspan="3"><b>Objetivo</b>: Registrar la venta de productos realizadas considerando distintas formas de pago.</td></tr>'
          '<tr><td class="h" colspan="3">Flujo Básico</td></tr>' + filas +
          '<tr><td colspan="3"><b>Fin del caso de uso.</b></td></tr>'
          '<tr><td class="gr" colspan="3"><b>Flujos Alternativos</b></td></tr>'
          f'<tr><td class="al" colspan="3">{alt_h}<span class="dere">(completar)</span></td></tr>'
          '<tr><td class="gr" colspan="3"><b>Post-Condiciones</b></td></tr>'
          '<tr><td colspan="3"><b>Éxito:</b> Se registró la venta de productos para la forma de pago seleccionada.<br><b>Fracaso:</b> El CU se cancela cuando:'
          '<ul style="margin:0;padding-left:30pt;list-style:\'-   \'"><li>El cliente no está registrado, se llamó al CU “Registrar cliente” pero no se registró el nuevo cliente.<br>'
          'Mensaje “Cliente no fue registrado – No se puede registrar la venta”</li><li>El VEN no confirma la venta.</li>'
          '<li>El VEN cancela el caso de uso en cualquier momento previo a su confirmación.</li></ul></td></tr></table>')
    vf = [('Los prototipos deben ser ejecutables para que sean de utilidad y los usuarios puedan experimentar.', 'F'),
          ('El resultado de la comprobación de consistencia es la identificación de requerimientos funcionales o no funcionales contradictorios.', 'V'),
          ('Si un caso de prueba es difícil o imposible de diseñar debería reconsiderarse el requerimiento.', 'V'),
          ('La Validación traduce la información recopilada en la actividad de Elicitación en un documento.', 'F'),
          ('El proceso de validación certifica la consistencia del modelo de dominio especificado mediante casos de uso con las intenciones de clientes y usuarios.', 'F'),
          ('Las comprobaciones de consistencia buscan determinar que no haya restricciones contradictorias.', 'V')]
    t8 = '<table class="vf"><tr><th>AFIRMACIÓN</th><th>V-F</th></tr>' + ''.join(f'<tr><td>{a}</td><td class="x">{mi(v)}</td></tr>' for a, v in vf) + '</table>'
    return ('<div class="hj"><ol class="cons2" start="5">'
            f'<li>Considere la plantilla descriptiva del caso de uso “Registrar Venta” que se provee a continuación: (15 pts)<ol class="al">'
            f'<li>{mk("Identifique y corrija los errores")} en la escritura del curso normal de la misma. (6 pts)</li>'
            f'<li>Completar el apartado correspondiente a {mk("“Flujos alternativos”")} (9 pts)</li></ol>{cu}</li>'
            f'<li>Modelar el {mk("prototipo de interfaz")} que permita a un usuario ejecutar de manera completa la funcionalidad del caso de uso presentado en la consigna 5 (10 Pts.)'
            + mano('Pantalla “Registrar Venta”.' + ATRAS) + '</li>'
            f'<li><b>Validación de Requerimientos.</b> Dados los siguientes tipos de verificación {mk("explique en qué consisten y dé un ejemplo concreto")} de cada uno: '
            'a) Comprobación de realismo &nbsp; b) Comprobación de validez. (8 pts)'
            + mano('a) Realismo: asegurar que los requerimientos se pueden implementar con la tecnología existente,',
                   'dentro del presupuesto y del calendario del proyecto. Ej.: verificar que el sistema puede conectarse',
                   'a los Web Services de la AFIP para emitir la factura, en el plazo y con el costo previstos.',
                   'b) Validez: el usuario puede creer que necesita ciertas funciones, pero el razonamiento y el análisis',
                   'muestran que se requieren funciones distintas o adicionales. Ej.: la Gerencia pide cargar a mano el tipo',
                   'de cliente; analizando la RN 01, el sistema debe calcular el volumen de compras del año anterior y el',
                   'cumplimiento de los plazos de pago para categorizar a los clientes ya registrados.') + '</li>'
            f'<li><b>Validación de Requerimientos:</b> Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación. (6 pts){t8}</li></ol>'
            '<div class="pie">Página <b>2</b> de <b>2</b></div></div>')


def bi_dominio():
    D = Dibujo(1010, 610)
    D.clases([
        ('tcont', 10, 8, 'TipoContribuyente', ['nombre', 'descripcion'], ['crear()', 'mostrarDatos()'], 160),
        ('tcli', 200, 8, 'TipoCliente', ['nombre', 'descripcion'], ['crear()', 'mostrarDatos()'], 130),
        ('cli', 10, 150, 'Cliente', ['numero', 'nombre', 'mail', 'domicilio', 'cuit', 'cuil', 'tipoContribuyente: TipoContribuyente', 'tipoCliente: TipoCliente', 'venta: Venta'],
         ['crear()', 'mostrarDatos()', 'conocerTipoContribuyente()', 'conocerTipoCliente()', 'calcularVolumenComprasAñoAnterior()', 'verificarCumplimientoPlazosPago()', 'conocerVenta()'], 236),
        ('ven', 330, 150, 'Venta', ['numero', 'fecha', 'hora', 'detalle: DetalleVenta', 'formaPago: FormaPago', 'planPago: PlanPago', 'descuento: Descuento', 'factura: Factura'],
         ['crear()', 'mostrarDatos()', 'calcularTotal()', 'calcularImporteDescuento()', 'esDeFecha()', 'conocerDetalle()', 'conocerFormaPago()', 'conocerPlanPago()',
          'conocerDescuento()', 'conocerFactura()'], 200),
        ('det', 640, 150, 'DetalleVenta', ['producto: Producto', 'cantidad', 'precioUnitario'], ['crear()', 'mostrarDatos()', 'calcularSubtotal()', 'conocerProducto()'], 170),
        ('pro', 640, 330, 'Producto', ['(los de la consigna 1)', 'marca'], ['(los de la consigna 1)', 'actualizarStock()', 'verificarStock()'], 170),
        ('tip', 880, 330, 'Tipo', ['(consigna 1)'], None, 110),
        ('des', 10, 470, 'Descuento', ['mes', 'diaDesde', 'diaHasta', 'porcentaje'], ['crear()', 'mostrarDatos()', 'estaVigente()', 'calcularImporte()'], 150),
        ('fac', 190, 470, 'Factura', ['numero', 'tipo', 'fecha', 'cae', 'importeTotal'], ['crear()', 'mostrarDatos()', 'imprimir()'], 130),
        ('fp', 360, 470, 'FormaPago', ['nombre', 'descripcion', 'venta: Venta'], ['crear()', 'mostrarDatos()', 'calcularTotalRecaudado()', 'conocerVenta()'], 180),
        ('pp', 640, 470, 'PlanPago', ['nombre', 'cantidadCuotas', 'porcentajeRecargo'], ['crear()', 'mostrarDatos()', 'calcularImporteCuota()'], 160),
        ('tar', 850, 470, 'Tarjeta', ['nombre', 'planPago: PlanPago'], ['crear()', 'mostrarDatos()', 'mostrarPlanes()'], 150),
    ], [
        ('cli', 'tcont', 'asoc', '0..*', '1', [(90, 120)], '#12'),
        ('cli', 'tcli', 'asoc', '0..*', '1', [(200, 120), (265, 120)], '#12'),
        ('cli', 'ven', 'asoc', '1', '0..*', [(288, 268)], '#3'),
        ('ven', 'det', 'asoc', '1', '1..*', [(585, 200)], '#6'),
        ('det', 'pro', 'asoc', '0..*', '1', [(725, 300)], '#9'),
        ('pro', 'tip', 'asoc', '0..*', '1', [(845, 350)], '#12'),
        ('ven', 'des', 'asoc', '0..*', '0..1', [(345, 440), (85, 440)], '#12'),
        ('ven', 'fac', 'asoc', '1', '1', [(405, 452), (255, 452)], '#7'),
        ('ven', 'fp', 'asoc-', '0..*', '1', [(470, 440)], '#12'),
        ('ven', 'pp', 'asoc', '0..*', '0..1', [(520, 440), (720, 440)], '#12'),
        ('tar', 'pp', 'asoc-', '1', '1..*', [(825, 520)], '#12'),
    ])
    return D.svg()


def bi_curso():
    pasos = ['1. Ven selecciona la opción “Registrar venta”.', '2. Sistema muestra los clientes registrados y solicita se seleccione uno.',
             '3. Ven selecciona el cliente.', '4. Sistema muestra los datos del cliente: número, nombre, mail, tipo de contribuyente y tipo de cliente.',
             '5. Sistema solicita se seleccione un producto para la venta.', '6. Ven selecciona el producto.',
             '7. Sistema muestra los datos del producto: código, nombre, tipo, marca, rodado y precio de venta actual.',
             '8. Sistema solicita se ingrese la cantidad a vender.', '&nbsp;&nbsp;&nbsp;8.1 Ven ingresa la cantidad.',
             '&nbsp;&nbsp;&nbsp;8.2 Sistema verifica que haya stock suficiente.', '&nbsp;&nbsp;&nbsp;8.3 Se repiten los pasos 5 a 8.2 por cada producto a vender.',
             '9. Sistema calcula y muestra el importe de cada producto y el monto total de la venta.',
             '10. Sistema solicita se seleccione la forma de pago.', '11. Ven selecciona la forma de pago: efectivo o débito.', '12. Sistema solicita se confirme la venta.',
             '13. Ven confirma la venta.', '14. Sistema registra la venta con el detalle de productos y la forma de pago, y actualiza el stock de los productos vendidos.',
             '15. Sistema solicita a la AFIP (Web Services) la autorización de la factura, la genera y muestra su número.', '16. Sistema imprime la factura.', 'Fin del caso de uso.']
    return mano('<b>Curso normal corregido</b>', *pasos)


def bi_proto():
    D = Dibujo(690, 486)
    D.ventana(8, 6, 674, 474, 'Registrar Venta')
    D.texto(22, 46, 'Cliente', tam=14, ancla='start', peso=700)
    D.campo(22, 70, 'Cliente:', 300, 'Bicicletería Ruedas del Sur (Nº 1045)', combo=True, ancho_rot=60)
    D.texto(22, 96, 'Mail: ventas@ruedasdelsur.com', tam=13, ancla='start')
    D.texto(250, 96, 'Tipo de contribuyente: Responsable inscripto', tam=13, ancla='start')
    D.texto(520, 96, 'Tipo de cliente: Pequeño', tam=13, ancla='start')
    D.linea(18, 112, 672, 112, 1)
    D.texto(22, 128, 'Productos', tam=14, ancla='start', peso=700)
    x = D.campo(22, 152, 'Producto:', 250, 'Bicicleta MTB rodado 29', combo=True, ancho_rot=66)
    x = D.campo(x + 14, 152, 'Cantidad:', 44, '1', ancho_rot=64)
    D.boton(x + 16, 152, 80, 'Agregar')
    D.grilla(22, 172, [('Código', 52), ('Producto', 150), ('Tipo', 76), ('Marca', 70), ('Rodado', 52), ('Precio', 78), ('Cant.', 42), ('Subtotal', 84)],
             [['B-029', 'Bicicleta MTB', 'Bicicleta', 'Venzo', '29', '$ 450.000', '1', '$ 450.000'], ['C-114', 'Casco urbano', 'Accesorio', 'Raleigh', '-', '$ 38.000', '2', '$ 76.000'],
              ['', '', '', '', '', '', '', '']], alto=21)
    D.boton(22, 274, 110, 'Quitar producto')
    D.texto(668, 270, 'Monto total: $ 526.000', tam=13, ancla='end')
    D.texto(668, 290, 'Descuento (10 %): $ 52.600', tam=13, ancla='end')
    D.texto(668, 312, 'Total a pagar: $ 473.400', tam=14.5, ancla='end', peso=700)
    D.linea(18, 328, 672, 328, 1)
    D.texto(22, 344, 'Pago', tam=14, ancla='start', peso=700)
    D.campo(22, 370, 'Forma de pago:', 170, 'Tarjeta de crédito', combo=True, ancho_rot=104)
    D.campo(330, 370, 'Tarjeta:', 130, 'Visa', combo=True, ancho_rot=58)
    D.campo(22, 404, 'Plan de pago:', 200, '3 cuotas sin interés', combo=True, ancho_rot=104)
    D.texto(350, 404, 'Importe de cada cuota: $ 157.800', tam=12.5, ancla='start')
    D.linea(18, 424, 672, 424, 1)
    D.boton(452, 452, 100, 'Confirmar')
    D.boton(566, 452, 100, 'Cancelar')
    return D.svg()


def bi_paginas():
    tt = '2º parcial · 2K7 · 23/10/2024 · Venta de bicicletas'
    return [
        ('largo', bi_hoja1()), ('largo', bi_hoja2()),
        ('largo:297', desarrollo(tt, [('2', '40', f'<div class="fig">{bi_dominio()}</div>')])),
        ('largo', desarrollo(tt, [('5 a)', '6', bi_curso())])),
        ('largo:240', desarrollo(tt, [('6', '10', f'<div class="fig">{bi_proto()}</div>')])),
    ]


# ═════════════════════════ 1º parcial conceptual 2022 · 2K10 · 15/06/2022 ═════════════════════════
def cab_conceptual(t3, curso, fecha, hoja, de, puntaje=False):
    cab = (f'<div class="cab3"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
           f'Ing. en Sistemas de Información</div><div class="t"><div class="t1">EVALUACIÓN PARCIAL</div><div class="t2">Análisis de Sistemas</div>'
           f'<div class="t3">{t3}</div></div><div class="d">Curso {curso} &nbsp; &nbsp; Fecha: {fecha}</div></div>'
           '<div class="alu3"><span>Apellido y Nombres: …………………………………………………………………</span><span class="r">Legajo: ……………</span>')
    if puntaje: cab += '<span class="r">Puntaje Total: ………</span><span class="r">Nota: ……………</span>'
    return cab + '</div>'


def pie_conceptual(hoja, de):
    return f'<div class="pie3"><span>Ciclo lectivo 2019</span><span>Turno: Tarde</span><span>Hoja: {hoja} de {de}</span><small>F0025-W-201102</small></div>'


def tabla_af(filas, col='V-F'):
    return ('<table class="af"><tr><th>AFIRMACIÓN</th><th>' + ('SELECCIÓN' if col == 'X' else col) + '</th></tr>'
            + ''.join(f'<tr><td>{a}</td><td class="x">{mi(v) if v else ""}</td></tr>' for a, v in filas) + '</table>')


def manoi(*ls): return '<div class="mano" style="margin-left:52pt">' + '<br>'.join(ls) + '</div>'


def sub(n, t, pts): return f'<div class="sub"><span class="nro" style="font-weight:700">{n}</span>{t} <span>({pts})</span></div>'
def marcar(n, pts): return sub(n, f'Marcar con una X la/las respuesta/s <s>correcta/s</s>.', pts)


def c22_hojas():
    h1 = (cab_conceptual('1° Parcial Conceptual', '2K10', '15/06/2022', 1, 3, True)
          + '<h2 class="sec">1. &nbsp;Modelado de Procesos de Negocio. <span>(22 pts.)</span></h2>'
          + sub('1.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', '3 pts.')
          + tabla_af([('Un proceso abarca hasta que se obtiene y entrega el producto objetivo de ese proceso al cliente.', 'V'),
                      ('El “dueño” del proceso de negocio es responsable de cualquier modificación en el diseño del mismo.', 'V'),
                      ('Los insumos de cualquier proceso son materiales provistos por personas o roles externos a la organización.', 'F')])
          + sub('1.2.', f'¿Qué nos muestra un {mk("Mapa de Procesos")}? Describa en detalle y ejemplifique.', '9 Pts.')
          + manoi('La visión de conjunto (holística) de todos los procesos de la organización, en sus tres tipos.' + ATRAS)
          + marcar('1.3.', '10 pts.')
          + '<div class="preg">En el contexto del modelado de procesos de negocio, ¿cuál/es de las siguientes afirmaciones son ' + mk('correctas') + '?</div>'
          + tabla_af([('Los procesos de negocio atienden directamente al objetivo de la organización', 'X'),
                      ('En las ONG (organizaciones no gubernamentales) no se pueden identificar procesos de negocio.', ''),
                      ('Los procesos estratégicos se asocian, en términos generales, a la planificación, implementación, verificación y retroalimentación del plan estratégico de la organización.', 'X'),
                      ('Los procesos de apoyo son iguales, los mismos para todas las organizaciones.', ''),
                      ('Los procesos de negocio se relacionan con los clientes de la organización.', 'X')], 'X')
          + '<div class="preg">En el contexto del modelado de procesos de negocio, ¿cuál/es de las siguientes afirmaciones son ' + mk('incorrectas') + '?</div>'
          + tabla_af([('Los procesos estratégicos responden directamente al cumplimiento del objetivo y el plan estratégico de la organización.', 'X'),
                      ('En las organizaciones sin fines de lucro no se pueden identificar procesos de negocio asociados al cliente de la organización.', 'X'),
                      ('Los procesos estratégicos se asocian, en términos generales, a la planificación, implementación, verificación y retroalimentación del plan estratégico de la organización.', ''),
                      ('Los procesos de apoyo son iguales, los mismos para todas las organizaciones.', 'X'),
                      ('Los procesos de negocio se relacionan con los clientes de la organización.', '')], 'X')
          + '<h2 class="sec">2. &nbsp;Sistemas de Información y Procesos de desarrollo. <span>(24 pts.)</span></h2>'
          + sub('2.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación sobre los sistemas de información.', '3 pts.')
          + tabla_af([('En los sistemas de información administrativa, la información se presenta en base a datos y modelos previamente establecidos y bien conocidos.', 'V'),
                      ('Los sistemas de información administrativa proporcionan a sus usuarios reportes basados en información transaccional.', 'V'),
                      ('Un sistema transaccional tiene por objetivo proporcionar a los Directivos la información y la ayuda necesaria para tomar sus decisiones.', 'F')])
          + pie_conceptual(1, 3))
    h2 = (cab_conceptual('1° Parcial Conceptual', '2K10', '15/06/2022', 2, 3)
          + sub('2.2.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación sobre procesos de desarrollo.', '5 pts')
          + tabla_af([('Dentro de las actividades genéricas de todo proceso de desarrollo de software, la actividad de “Desarrollo” se centra en identificar los requisitos no funcionales claves del sistema de información.', 'F'),
                      ('Dentro de las actividades genéricas de todo proceso de desarrollo de software, la actividad “Definición” se centra en el análisis de requisitos.', 'V'),
                      ('En el modelo en cascada, el cliente cuenta con una versión funcional del software al final de cada etapa.', 'F'),
                      ('La diferencia entre un modelo de proceso simplemente iterativo y un modelo de proceso incremental es que en éstos últimos se van entregando resultados que le sirven al usuario al final de cada ciclo.', 'V'),
                      ('Los procesos prescriptivos enfatizan la definición, la identificación y la aplicación detalladas de las actividades y tareas del proceso.', 'V')])
          + sub('2.3.', f'Mencione las {mk("4 “P”")} que están presentes en el Desarrollo del Software. Comente la {mk("participación de cada una")} en el proceso de desarrollo.', '8 Pts.')
          + manoi('Personas, Proyecto, Producto y Proceso.' + ATRAS)
          + marcar('2.4.', '8 Pts.')
          + '<div class="preg">¿Cuáles de las siguientes afirmaciones sobre procesos de desarrollo son ' + mk('incorrectas') + '?</div>'
          + tabla_af([('Los procesos de desarrollo permiten a los desarrolladores contar con una guía para definir tiempos y recursos', 'X'),
                      ('Los procesos de desarrollo ofrecen criterios para el control y la medición de productos y actividades del proyecto.', ''),
                      ('Todos los procesos de desarrollo especifican en detalle los artefactos, modelos y especificaciones a desarrollar.', 'X'),
                      ('Un proceso de desarrollo permite transformar los requisitos de un usuario en un sistema software.', '')], 'X')
          + '<div class="preg">¿Cuáles de las siguientes afirmaciones sobre las actividades genéricas de los procesos de desarrollo de software son ' + mk('correctas') + '?</div>'
          + tabla_af([('Detectar el comportamiento y rendimiento se desea del sistema se realiza en la actividad de “Definición”', 'X'),
                      ('Identificar las restricciones de diseño que existen corresponde a la actividad de “Desarrollo”', ''),
                      ('La corrección de errores y/o adaptaciones por requisitos cambiantes del usuario se realiza en la actividad de “Definición”.', ''),
                      ('Traducir el diseño a un lenguaje de programación corresponde a la actividad de “Desarrollo”', 'X')], 'X')
          + '<h2 class="sec">3. &nbsp;Paradigma Orientado a Objetos <span>(32 pts.)</span></h2>'
          + sub('3.1.', f'Cuando afirmamos “El encapsulamiento se refiere al ocultamiento de información…”, ¿a qué “información” nos referimos? ¿{mk("Qué es lo que se oculta")}? Exponer un {mk("ejemplo propio")} que demuestre el concepto.', '10 pts')
          + manoi('Se ocultan los atributos (el estado) y la implementación de las operaciones; queda visible la interfaz.' + ATRAS)
          + sub('3.2.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', '10 pts')
          + tabla_af([('El encapsulamiento permite a los objetos conocer el valor de los atributos de otros objetos.', 'F'),
                      ('El polimorfismo implica que diferentes subclases implementan una misma operación de la superclase, de diferentes maneras.', 'V'),
                      ('La abstracción de una clase se centra en la implementación de las operaciones de la clase.', 'F'),
                      ('Dos objetos no pueden tener valores iguales en todos sus atributos porque no se podrían distinguir', 'F'),
                      ('El estado de un objeto varía a través del comportamiento del mismo.', 'V')])
          + pie_conceptual(2, 3))
    h3 = (cab_conceptual('1° Parcial Conceptual', '2K10', '15/06/2022', 3, 3)
          + marcar('3.3.', '12 Pts.')
          + '<div class="preg">Un sistema orientado a objetos</div>'
          + tabla_af([('Es un conjunto de objetos.', 'X'), ('En él, los objetos colaboran entre sí para lograr un comportamiento mayor.', 'X'),
                      ('Los objetos se relacionan a través de relaciones de asociación.', ''),
                      ('Los objetos se envían mensajes que responden a responsabilidades definidas en sus clases.', 'X'),
                      ('Es aquel en el que los datos y el comportamiento se modelan por separado.', '')], 'X')
          + '<div class="preg">¿Cuál de las siguientes afirmaciones sobre relaciones en un diagrama de clases es/son ' + mk('correcta/s') + '?</div>'
          + tabla_af([('La asociación permite expresar el polimorfismo', ''), ('La agregación es un tipo de relación jerárquica', 'X'),
                      ('La generalización es una relación que se usa para mostrar conocimiento entre dos clases', ''),
                      ('Una asociación establece una relación jerárquica entre clases', ''),
                      ('La generalización permite la reutilización de atributos y comportamiento por las subclases', 'X')], 'X')
          + '<h2 class="sec">4. &nbsp;Ingeniería de Requerimientos <span>(22 pts.)</span></h2>'
          + sub('4.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', '6 pts')
          + tabla_af([('Los requerimientos permiten a los desarrolladores comunicar lo que hará el sistema, cómo será utilizado por los usuarios y las restricciones a considerar.', 'V'),
                      ('Los niveles de descripción de los requerimientos son: Requerimiento Funcional y Requerimiento No Funcional.', 'F'),
                      ('El requerimiento “El sistema debe manejar los pedidos” es no ambiguo.', 'F')])
          + sub('4.2.', f'<b>Explique</b> <span>la {mk("utilidad e importancia")} de la ingeniería de requerimientos en el marco de un proceso de desarrollo de software.</span>', '10 pts')
          + manoi('Define qué debe hacer el sistema y con qué restricciones: es la base de todo el desarrollo.' + ATRAS)
          + marcar('4.3.', '6 Pts.')
          + '<div class="preg">¿Cuál de las siguientes afirmaciones es/son ' + mk('correcta/s') + '?</div>'
          + tabla_af([('La ingeniería de requerimientos es el proceso de descubrir y especificar los servicios y restricciones del sistema a desarrollar.', 'X'),
                      ('La ingeniería de requerimientos consta de las siguientes actividades: Elicitación, Especificación y Validación.', 'X'),
                      ('Los requerimientos se obtienen únicamente a partir de las necesidades y expectativas del cliente.', ''),
                      ('La especificación de requerimientos implica describir los requerimientos del sistema.', 'X'),
                      ('La ingeniería de requerimientos constituye una actividad opcional en el desarrollo de software.', '')], 'X')
          + pie_conceptual(3, 3))
    return [f'<div class="hj">{h}</div>' for h in (h1, h2, h3)]


def c22_mapa():
    D = Dibujo(690, 222)
    D.mapa([('Procesos estratégicos', ['Definir políticas comerciales', 'Definir precios y promociones', 'Planificar compras de temporada'], 'chevron'),
            ('Proceso del negocio (esencial)', ['Vender artículos de librería'], 'chevron'),
            ('Procesos de apoyo', ['Comprar mercadería', 'Administrar el personal', 'Pagar a proveedores', 'Mantener el local'], 'caja')],
           ancho_rot=110, alto=60, tam=15)
    return D.svg()


def c22_caja():
    D = Dibujo(470, 150)
    D.clases([('c', 10, 8, 'CajaDeAhorro', ['- numero', '- titular', '- saldo'], ['+ depositar(monto)', '+ extraer(monto)', '+ mostrarSaldo()'], 170)], [], tam=14)
    D.texto(196, 48, '← ocultos: solo la caja los lee y los cambia', tam=14, ancla='start')
    D.texto(196, 108, '← interfaz visible: lo único que', tam=14, ancla='start')
    D.texto(210, 126, 'pueden pedirle otros objetos', tam=14, ancla='start')
    return D.svg()


def c22_paginas():
    t = '1º parcial conceptual · 2K10 · 15/06/2022'
    h = c22_hojas()
    p4 = tabla_mano(['P', 'Qué es', 'Cómo participa en el desarrollo'], [
        ('Personas', 'Arquitectos, desarrolladores, ingenieros de prueba, personal de gestión, usuarios, clientes y demás interesados.',
         'Están durante todo el ciclo de vida: financian el producto, lo planifican, lo desarrollan, lo gestionan, lo prueban, lo usan y se benefician con él.'),
        ('Proyecto', 'Elemento organizativo con el que se gestiona el desarrollo: un trabajo singular con alcance, tiempos y recursos acotados de antemano.',
         'Organiza el trabajo de las personas; su resultado es una versión del producto.'),
        ('Producto', 'Los artefactos que se crean durante el proyecto: modelos, código fuente, ejecutables y documentación.',
         'Es lo que se entrega: el sistema entero, no solo el código.'),
        ('Proceso', 'La definición del conjunto completo de actividades para transformar los requisitos de un usuario en un producto.',
         'Es la plantilla para crear proyectos: guía y ordena las actividades del equipo (es la definición, no su ejecución).')], ['56pt', '190pt', 'auto'])
    return [
        ('largo', h[0]), ('largo', h[1]), ('largo', h[2]),
        ('largo', desarrollo(t, [
            ('1.2', '9', mano('El mapa de procesos global muestra, en una sola figura, todos los procesos de la organización y cómo se relacionan: una visión de conjunto, holística. Distingue los tres tipos:',
                              '• Estratégicos: planificar, implementar, verificar y retroalimentar el plan; definen el marco, las normas y los objetivos de los demás procesos.',
                              '• Del negocio (esenciales): atienden directamente la misión, se relacionan con los clientes y están asociados a los productos o servicios que presta la organización (pocos: de 1 a 3 en una pyme).',
                              '• De apoyo: las acciones necesarias para que funcionen los esenciales (compras, personal, pagos…).',
                              'Sirve para entender el negocio, ver dónde se agrega valor al cliente y elegir qué proceso modelar en detalle (mapa del ámbito o BPMN). Ejemplo, una librería:')
             + f'<div class="fig">{c22_mapa()}</div>'),
            ('2.3', '8', p4),
            ('3.1', '10', mano('La “información” son los detalles internos del objeto: su estructura (los atributos y sus valores, o sea, el estado) y la implementación de sus operaciones (cómo hace lo que hace). '
                               'Lo único visible es la interfaz: las operaciones que ofrece. Los demás objetos le envían mensajes y no pueden leer ni cambiar sus atributos directamente.')
             + f'<div class="fig">{c22_caja()}</div>'
             + mano('El cajero no hace saldo = saldo − 500: le envía extraer(500) y la caja controla que alcance el saldo. Si mañana la caja admite descubierto, cambia solo su implementación; quienes la usan no cambian.')),
            ('4.2', '10', mano('La ingeniería de requerimientos es el proceso de descubrir, analizar, documentar y verificar los servicios y restricciones del sistema (elicitación, especificación y validación).',
                               'Utilidad: define qué debe hacer el sistema y con qué restricciones, y deja un acuerdo entre clientes, usuarios y desarrolladores. Es la base para planificar el proyecto, estimar costos y plazos, diseñar, programar y probar (los casos de prueba salen de los requerimientos).',
                               'Importancia: es la primera actividad del proceso (Definición). Un error en los requerimientos se arrastra a todas las etapas y corregirlo tarde cuesta mucho más; muchos proyectos fracasan por requerimientos incompletos, ambiguos o cambiantes. Además permite gestionar los cambios durante todo el proyecto.')),
        ])),
    ]


# ═════════════════════════ 1º parcial de aplicación práctica 2022 · 2K10 · 3/5/22 · alquiler de fotocopiadoras ═════════════════════════
FO_CASO = [
    '<b class="ce">Caso de Estudio:</b> Una empresa de la ciudad de Córdoba, presta servicio de alquiler de fotocopiadoras para uso administrativo en oficinas y tareas de '
    'copiado en organizaciones específicas como colegios, centros de salud, entre otros. Periódicamente se establecen formatos y lineamientos estratégicos para llevar '
    'adelante la gestión del negocio teniendo en cuenta las cuestiones políticas y económicas del país. Respecto a la gestión de personal es importante señalar que se '
    'cuenta con empleados permanentes a cargo de la venta y mantenimiento de maquinarias, pero también se suele contratar personal técnico especializado y personal de '
    'mantenimiento de manera temporal según la época del año para poder cubrir la demanda de los clientes; para cada tipo de empleo se efectúan contratos y liquidaciones '
    'de sueldos diferentes. El abastecimiento de máquinas fotocopiadoras y repuestos e insumos es realizado por personal de Compras tanto en la ciudad de Buenos Aires '
    'como en el exterior del país.',
    'Para llevar adelante las actividades, la organización cuenta con dos sectores de trabajo, uno destinado a la venta del servicio y otro referida a la reparación y '
    'mantenimiento de las máquinas que se ofrecen en alquiler.',
    'Los interesados en el alquiler se comunican con la empresa, solicitando la visita de un vendedor para que asista al lugar donde se instalará la fotocopiadora a fin '
    'de revisar las instalaciones (ventilación, seguridad, conexión eléctrica, etc.). Si las condiciones son las esperadas se completa un formulario denominado Solicitud '
    'de Servicio de Alquiler, en el cual se vuelcan los datos de identificación de la organización, los datos personales del responsable de uso de la máquina, dia del mes '
    'y forma de pago convenientes para la organización, y principalmente el volumen de trabajo respecto al uso de la máquina ya que este define el tipo de fotocopiadora '
    'a instalar en la organización y en consecuencia el precio mensual del servicio, el cual se conforma de un precio base por un tope de fotocopias, más un porcentaje '
    'sobre la cantidad de copias que exceden dicho tope.',
    'El vendedor, con dicho formulario se dirige a la organización, registra dicha Solicitud en el sistema, quedando toda la información a disposición del Responsable de '
    'Ventas para evaluar la misma. De ser válida la Solicitud, el RV valida a través del sistema de software la disponibilidad de equipamiento y en caso de ser posible, '
    'se efectúa la asignación de la máquina correspondiente. De no haber disponibilidad se informa vía telefónica al cliente y se archiva definitivamente la Solicitud de '
    'Servicio de Alquiler. De haber disponibilidad, se efectúa la asignación de equipo y automáticamente se genera una Orden de Mantenimiento de equipo, a los fines de '
    'realizar una revisión general, limpieza y puesta a punto, indicando el operario que debe realizar el trabajo y fecha de finalización de dicho servicio. En ese momento '
    'también se informa al cliente la confirmación de la prestación del servicio de alquiler.',
    'Cuando el empleado a cargo del servicio de mantenimiento y puesta a punto de máquinas finaliza su trabajo firma la orden de mantenimiento como finalizada y la envía a '
    'ventas. Allí se registra el estado de finalizada a la Orden, se genera el Contrato de Alquiler con los datos ya cargados en el sistema, se consulta el cronograma de '
    'disponibilidad de distribución e instalación de máquinas, se asigna al técnico para realizar la entrega en el cliente, con quien se efectúa una comunicación '
    'telefónica para acordar fecha y hora de la instalación. Una vez concluida la instalación se solicita al cliente la firma del contrato. Cuando el vendedor vuelve a la '
    'organización, entrega el contrato al responsable de cobranzas, quien procede a realizar la apertura de la cuenta del nuevo cliente. Cabe aclarar que los contratos no '
    'tienen fecha de finalización, la manera de poner fin al acuerdo es cuando una de las partes solicita la finalización del mismo, por lo que no existe renovación de los contratos.',
    'Periódicamente, una vez al mes, según las fechas acordadas, el vendedor, visita al cliente a tomar la cantidad de copias realizadas, calcula el costo correspondiente al '
    'mes y genera la factura electrónica a través de una aplicación móvil, enviando vía mail dicha factura al cliente. Dicha factura se carga automáticamente en la cuenta '
    'del cliente. En caso de pagar con tarjeta de crédito o débito el vendedor dispone de un postnet a fin de efectuar dicho cobro o también puede el cliente efectuar una '
    'transferencia bancaria en el término de las 48 horas. Una vez confirmado los pagos, deben cargarse al sistema en la cuenta del cliente las cancelaciones por los '
    'servicios mensuales prestados.']


def fo_hoja():
    cab = (f'<div class="cab4"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
           'Ing. en Sistemas de Información</div><div class="t"><div class="t1">PRIMER PARCIAL DE APLICACIÓN PRÁCTICA</div><div class="t2">ANÁLISIS DE SISTEMAS</div></div>'
           '<div class="d">Curso: 2K10<br>Fecha: 3/5/22</div></div>'
           '<div class="alu3"><span>Apellido y Nombres: …………………………………………………………………</span><span class="r">Legajo: ……………</span></div>')
    caso = '<div class="caso4">' + ''.join(f'<p>{t}</p>' for t in FO_CASO) + '</div>'
    return (f'<div class="hj">{cab}{caso}<p style="margin:12pt 0 2pt">Se pide desarrollar:</p><ol class="sp4">'
            f'<li>Identificar los procesos de negocio: Realizar un {mk("listado de los procesos de negocio")}, definir el {mk("objetivo de cada uno")} y construir el '
            f'{mk("mapa de procesos")}. 30 Pts.' + mano('3 estratégicos, 1 esencial y 2 de soporte.' + ATRAS) + '</li>'
            f'<li>{mk("Describir el/los proceso/s de negocio indicado/s esencial")}. Utilizar la plantilla de descripción de procesos de negocio presente en el anexo de esta guía. 70 Pts.'
            + mano('«Prestar servicio de alquiler de fotocopiadoras» en la plantilla.' + ATRAS) + '</li></ol></div>')


FO_PROC = [
    ('Definir formatos y lineamientos estratégicos', 'Estratégico', 'Establecer periódicamente los formatos y lineamientos para gestionar el negocio según las cuestiones políticas y económicas del país.'),
    ('Definir servicios y precios de alquiler', 'Estratégico', 'Definir los tipos de fotocopiadora que se alquilan según el volumen de trabajo, y su precio base, tope de copias y porcentaje por copia excedente.'),
    ('Definir convenios con entidades bancarias', 'Estratégico', 'Acordar con bancos y tarjetas los medios de cobro (postnet, transferencias) que se ofrecen a los clientes.'),
    ('Prestar servicio de alquiler de fotocopiadoras', 'Esencial', 'Alquilar a las organizaciones fotocopiadoras puestas a punto e instaladas, y facturar y cobrar cada mes el servicio según las copias realizadas.'),
    ('Administrar personal', 'Soporte', 'Contratar y liquidar los sueldos del personal permanente y temporal (vendedores, técnicos y operarios de mantenimiento).'),
    ('Comprar fotocopiadoras, repuestos e insumos', 'Soporte', 'Abastecer a la empresa de las máquinas, repuestos e insumos que necesita, en Buenos Aires y en el exterior.'),
]


def fo_mapa():
    D = Dibujo(520, 236)
    D.mapa([('Procesos estratégicos', ['Definir formatos y lineamientos estratégicos', 'Definir servicios y precios de alquiler', 'Definir convenios con entidades bancarias'], 'chevron'),
            ('Proceso esencial', ['Prestar servicio de alquiler de fotocopiadoras'], 'chevron'),
            ('Procesos de soporte', ['Administrar personal', 'Comprar fotocopiadoras, repuestos e insumos'], 'caja')],
           ancho_rot=86, alto=66, tam=13.5)
    return D.svg()


def plantilla_proceso(nombre, objetivo, cliente, producto, proveedores, recursos, formularios, registros, reglas, restricciones, actividades, excepciones, obs):
    def m(t): return f'<span class="mi">{t}</span>'
    h = ('<h3 class="pp">Plantilla modelo para definición de Procesos de Negocio</h3><table class="pp">'
         f'<tr><td class="l" style="border-right:none">Proceso de Negocio:</td><td style="border-left:none" class="m" colspan="2">{nombre}</td></tr>'
         f'<tr><td class="l">Objetivo</td><td class="m" colspan="2">{objetivo}</td></tr>'
         f'<tr><td class="l">Cliente del Proceso</td><td class="m" colspan="2">{cliente}</td></tr>'
         f'<tr><td class="l">Producto del Proceso</td><td class="m" colspan="2">{producto}</td></tr>')
    h += f'<tr><td class="l" rowspan="{len(proveedores) + 1}">Proveedores del proceso e insumos que brinda cada uno</td><td class="n">Proveedor</td><td class="n">Insumo</td></tr>'
    h += ''.join(f'<tr><td class="m ln">{a}</td><td class="m ln">{b}</td></tr>' for a, b in proveedores)
    h += f'<tr><td class="l">Recursos del proceso</td><td class="m" colspan="2">{recursos}</td></tr>'
    n = max(len(formularios), len(registros))
    h += f'<tr><td class="l" rowspan="{n + 1}">Formularios, registros e información del proceso</td><td class="n">Formularios</td><td class="n">Registros e información</td></tr>'
    for i in range(n):
        h += f'<tr><td class="m ln">{formularios[i] if i < len(formularios) else ""}</td><td class="m ln">{registros[i] if i < len(registros) else ""}</td></tr>'
    h += f'<tr><td class="l">Reglas de Negocio</td><td class="m" colspan="2">' + '<br>'.join(reglas) + '</td></tr>'
    h += f'<tr><td class="l">Restricciones</td><td class="m" colspan="2">' + '<br>'.join(restricciones) + '</td></tr>'
    exc = ''.join(f'<br><span style="font-family:Carlito,Calibri,sans-serif;color:#111;font-size:10.8pt"><b>Nombre de la excepción</b></span> {nn}<br>'
                  f'<span style="font-family:Carlito,Calibri,sans-serif;color:#111;font-size:10.8pt"><b>Descripción:</b></span> {d}' for nn, d in excepciones)
    h += (f'<tr><td class="l">Listado de actividades del proceso</td><td class="m" colspan="2">' + '<br>'.join(actividades)
          + '<br><br><span style="font-family:Carlito,Calibri,sans-serif;color:#111;font-size:10.8pt"><b>[Excepciones]</b></span>' + exc + '</td></tr>')
    h += f'<tr><td class="l">Observaciones</td><td class="m" colspan="2">{obs}</td></tr></table>'
    return h


def fo_plantilla():
    return plantilla_proceso(
        'Prestar servicio de alquiler de fotocopiadoras',
        'Alquilar a las organizaciones fotocopiadoras puestas a punto e instaladas, y facturar y cobrar cada mes el servicio según las copias realizadas.',
        'Organizaciones que alquilan las fotocopiadoras: oficinas, colegios, centros de salud, entre otras.',
        'Fotocopiadora instalada y funcionando en la organización (servicio de alquiler prestado).',
        [('Cliente (organización interesada)', 'Pedido de visita, datos de la organización y del responsable de uso, volumen de trabajo, día y forma de pago; cada mes, la cantidad de copias y el pago.'),
         ('Proceso Definir servicios y precios de alquiler', 'Tipos de fotocopiadora, precio base, tope de copias y porcentaje por copia excedente.'),
         ('Proceso Comprar fotocopiadoras, repuestos e insumos', 'Fotocopiadoras, repuestos e insumos para la puesta a punto.'),
         ('Proceso Administrar personal', 'Vendedores, técnicos y operarios de mantenimiento disponibles.'),
         ('Entidades bancarias y de tarjetas', 'Postnet y acreditación de los cobros con tarjeta y transferencias.')],
        'RRHH: Vendedor, Responsable de Ventas, Operario de mantenimiento, Técnico de distribución e instalación, Responsable de Cobranzas. '
        'Tecnológicos: sistema de software de la empresa, aplicación móvil de facturación electrónica, postnet.',
        ['Solicitud de Servicio de Alquiler', 'Orden de Mantenimiento de equipo', 'Contrato de Alquiler', 'Factura electrónica'],
        ['Solicitudes de servicio de alquiler', 'Máquinas y su disponibilidad', 'Órdenes de mantenimiento y su estado', 'Cronograma de distribución e instalación',
         'Contratos y cuentas de clientes', 'Facturas y cancelaciones de cada mes'],
        ['ID 1 · Precio mensual: precio base por un tope de copias, más un porcentaje sobre las copias que exceden el tope.',
         'ID 2 · Tipo de máquina: el volumen de trabajo declarado define el tipo de fotocopiadora a instalar y su precio.',
         'ID 3 · Puesta a punto: toda máquina asignada pasa por una orden de mantenimiento (revisión, limpieza y puesta a punto) antes de instalarse.',
         'ID 4 · Contratos: no tienen fecha de finalización ni renovación; terminan cuando una de las partes lo solicita.',
         'ID 5 · Pago: con tarjeta de crédito o débito por postnet, o por transferencia bancaria dentro de las 48 horas.'],
        ['La factura electrónica debe cumplir la reglamentación vigente de la AFIP.',
         'Los cobros con tarjeta se rigen por los convenios con las entidades bancarias y de tarjetas.',
         'La instalación debe cumplir las normas de seguridad eléctrica y de ventilación del lugar.'],
        ['1. Recibir el pedido de visita del interesado.', '2. Visitar el lugar y revisar las instalaciones.', '3. Completar la Solicitud de Servicio de Alquiler.',
         '4. Registrar la solicitud en el sistema.', '5. Evaluar la solicitud (Responsable de Ventas).', '6. Verificar la disponibilidad de equipamiento.',
         '7. Asignar la máquina y generar la Orden de Mantenimiento.', '8. Informar al cliente la confirmación del servicio.',
         '9. Realizar la revisión general, limpieza y puesta a punto.', '10. Firmar la orden como finalizada y enviarla a Ventas.',
         '11. Registrar la orden como finalizada y generar el Contrato de Alquiler.', '12. Consultar el cronograma de distribución e instalación y asignar al técnico.',
         '13. Acordar por teléfono con el cliente la fecha y hora de instalación.', '14. Entregar e instalar la máquina y solicitar la firma del contrato.',
         '15. Entregar el contrato a Cobranzas y abrir la cuenta del cliente.', '16. Cada mes, tomar la cantidad de copias y calcular el costo del mes.',
         '17. Generar la factura electrónica (aplicación móvil) y enviarla por mail.', '18. Cobrar con postnet o recibir la transferencia.',
         '19. Registrar en la cuenta del cliente la cancelación del servicio mensual.'],
        [('Instalaciones no aptas', 'en la visita, las condiciones del lugar no son las esperadas: no se completa la solicitud.'),
         ('Solicitud no válida', 'el Responsable de Ventas no la aprueba: se informa al cliente y se archiva.'),
         ('Sin disponibilidad de equipo', 'se informa por teléfono al cliente y se archiva definitivamente la solicitud.'),
         ('Finalización del contrato', 'una de las partes solicita terminar el acuerdo: se retira la máquina y se cierra la cuenta.')],
        'El mantenimiento de la máquina asignada y el cobro mensual forman parte del mismo proceso, desde la solicitud hasta la cancelación de cada mes.')


def fo_paginas():
    t = '1º parcial práctico · 2K10 · 03/05/2022 · Alquiler de fotocopiadoras'
    lista = tabla_mano(['Proceso', 'Tipo', 'Objetivo'], FO_PROC, ['170pt', '62pt', 'auto'])
    return [('largo', fo_hoja()),
            ('largo', desarrollo(t, [('1', '30', lista + f'<div class="fig">{fo_mapa()}</div>')])),
            ('largo', f'<div class="hj" style="margin-top:4pt">{fo_plantilla()}</div>')]


# ═════════════════════════ armado ═════════════════════════
def largo(cuerpo, destino, chromium, ancho_mm=210):
    """una sola página del alto justo (como ssl_papel.a_pdf_largo, pero con el ancho que se pida)"""
    import pymupdf
    crudo = destino + '.crudo.pdf'
    css = CSS + (f"@page {{ size: {ancho_mm}mm 4000mm; margin: 12mm 13mm 0 13mm; }}")
    SP.a_pdf(cuerpo, crudo, chromium, css)
    d = pymupdf.open(crudo)
    assert len(d) == 1, f'no entra en una hoja de 4 m ({len(d)} páginas)'
    pag = d[0]; W, H = pag.rect.width, pag.rect.height
    cajas = [pymupdf.Rect(r) for _, r in pag.get_bboxlog()]
    fondo = max(r.y1 for r in cajas if not r.is_empty and r.height < H * .9)
    alto = min(H, fondo + 34)
    pag.set_mediabox(pymupdf.Rect(0, H - alto, W, H))
    d.save(destino); d.close(); os.remove(crudo)


def guardar(paginas, destino, titulo, chromium, tmp):
    import pymupdf
    final = pymupdf.open()
    for i, (tipo, cuerpo) in enumerate(paginas):
        crudo = os.path.join(tmp, f'p{i}.pdf')
        if tipo == 'a4':
            SP.a_pdf(cuerpo, crudo, chromium, CSS)
        else:
            largo(cuerpo, crudo, chromium, 210 if tipo == 'largo' else int(tipo.split(':')[1]))
        final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')


EXAMENES = (
    ('p1', 'parcial-2024-estetic-center-resuelto', 'Análisis de Sistemas · 1º parcial 2024 (2K10): Estetic Center (resuelto)', ec_paginas),
    ('p1', 'parcial-conceptual-2022-resuelto', 'Análisis de Sistemas · 1º parcial conceptual 2022 (2K10) (resuelto)', c22_paginas),
    ('p1', 'parcial-practico-2022-fotocopiadoras-resuelto', 'Análisis de Sistemas · 1º parcial práctico 2022 (2K10): alquiler de fotocopiadoras (resuelto)', fo_paginas),
    ('p2', 'parcial-2024-venta-de-bicicletas-resuelto', 'Análisis de Sistemas · 2º parcial 2024 (2K7): venta de bicicletas (resuelto)', bi_paginas),
)


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = AN.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fn in EXAMENES:
            if filtro and filtro not in nombre: continue
            guardar(fn(), os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
