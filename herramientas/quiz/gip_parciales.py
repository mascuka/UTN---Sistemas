#!/usr/bin/env python3
"""Gestión Industrial de la Producción (GIP): los parciales en papel, resueltos a mano encima.

  · 1º parcial: el «Caso de análisis como ejemplo» que dio la cátedra (la librería Bookland: método de control de inventario,
    stock de protección, punto de pedido, un indicador de productividad y el horizonte de planeamiento) pasado en limpio y
    resuelto, y las preguntas que se tomaron en otros años (temas 1 y 2), una página por tema.
  · 2º parcial: la hoja de la cátedra de 2025 (opción múltiple de PyCP y fabricación, y cinco preguntas a desarrollar) con
    la opción correcta encerrada y las respuestas a mano; abajo, después de la línea punteada, el desarrollo (el Kanban).
    Aparte, las preguntas que se tomaron en otros años (dos versiones), una página por versión.
  · 3º parcial: las preguntas que se tomaron en otros años (tema 1, tema 2 y otro parcial), una página cada uno, con la
    pirámide de automatización y una carta de control en el desarrollo.

Las preguntas «de otros años» son las que pasaron quienes las rindieron (de memoria): van numeradas como las recordaron,
sin hoja de la cátedra, porque no se tiene la hoja.
Las cuentas (stock de protección, cantidad a pedir, crecimiento anual) se hacen acá: si cambia un dato, cambia la hoja.
Salida: material/gestion-industrial/p1|p2|p3/parciales/<nombre>.pdf
Desde la raíz: python3 herramientas/quiz/gip_parciales.py [parte del nombre]   (necesita Chromium y pymupdf)
"""
import os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import asi_parciales as A           # noqa: E402  (CSS del desarrollo, guardar)
import anotar as AN                 # noqa: E402  (chromium)
import ssl_papel as SP              # noqa: E402  (escudo)

RAIZ = A.RAIZ
MAT = os.path.join(RAIZ, 'material', 'gestion-industrial')
ATRAS, desarrollo = A.ATRAS, A.desarrollo
AZ = '#1d4ed8'

A.CSS += """
.gp { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10.6pt; line-height: 1.34; color: #111; }
.gp .cab { display: grid; grid-template-columns: 34% 33% 33%; align-items: center; margin-bottom: 8pt; border-bottom: 0; padding-bottom: 0; }
.gp .logo { display: flex; align-items: center; gap: 4pt; }
.gp .logo img { width: 22pt; } .gp .logo .utn { font-family: 'Liberation Sans'; font-weight: 900; font-size: 22pt; letter-spacing: -1pt; color: #1f2a44; }
.gp .logo .fr { border-left: 1.4pt solid #1f2a44; padding-left: 4pt; font-size: 6.4pt; line-height: 1.15; font-weight: 700; color: #1f2a44; }
.gp .logo .fr small { display: block; font-size: 4.6pt; font-weight: 400; margin-top: 2pt; }
.gp .cab .t { text-align: center; } .gp .cab .t1 { font-weight: 700; font-size: 13.5pt; } .gp .cab .t2 { font-size: 10pt; margin-top: 2pt; }
.gp .cab .d { font-size: 9.4pt; line-height: 1.55; } .gp .cab .d .u { display: inline-block; border-bottom: .7pt solid #000; min-width: 70pt; }
.gp .alu { display: flex; justify-content: space-between; border-top: .9pt solid #000; padding-top: 9pt; margin-bottom: 8pt; font-size: 10.6pt; }
.gp .alu .u { display: inline-block; border-bottom: .7pt solid #000; min-width: 230pt; } .gp .alu .u2 { display: inline-block; border-bottom: .7pt solid #000; min-width: 90pt; }
.gp p.int { margin: 0 0 7pt; text-align: justify; }
.gp .q { margin: 8pt 0 1pt; text-align: justify; }
.gp .mano { font-family: Mano; color: #1d4ed8; font-size: 14pt; line-height: 1.1; font-weight: 500; margin: 2pt 0 6pt 22pt; }
.gp .mano b { font-weight: 700; } .gp .mano .atras { color: #475569; font-size: 12pt; }
.gp .circ { display: inline-block; border: 1.3pt solid #1d4ed8; border-radius: 50%; padding: 0 2.5pt; margin: -2pt 0 -2pt -3pt; transform: rotate(-8deg); }
.gp .pie { display: flex; justify-content: space-between; border-top: .9pt solid #000; margin-top: 14pt; padding-top: 3pt; font-size: 9pt; }
.gp .pie small { display: block; font-size: 6pt; color: #444; }
.gp.caso { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11.4pt; }
.gp.caso h2 { text-align: center; font-size: 12.5pt; margin: 0 0 8pt; }
.gp.caso .dat { margin: 0 0 0 0; } .gp.caso .dat div { margin: 0; }
.gp.mem .tit { border-bottom: .9pt solid #000; padding-bottom: 4pt; margin-bottom: 8pt; }
.gp.mem .tit b { font-size: 12.5pt; display: block; } .gp.mem .tit span { font-size: 9.6pt; color: #333; }
.gp.mem .q { font-weight: 700; margin-top: 9pt; }
.gp + .dev { margin-top: 10mm; border-top: 1.2pt dashed #94a3b8; padding-top: 7mm; }
.dev .fig svg text { font-family: Mano; }
.dev .mano ol { margin: 2pt 0 2pt 16pt; padding: 0; }
"""


def mano(*ls): return '<div class="mano">' + '<br>'.join(ls) + '</div>'
def circ(t): return f'<span class="circ">{t}</span>'
def num(x, d=0): return f'{x:,.{d}f}'.replace(',', '#').replace('.', ',').replace('#', '.')


def mc(n, enunciado, ops, correcta):
    """pregunta de opción múltiple como en la hoja: el enunciado en negrita y las opciones a continuación, en el mismo párrafo"""
    h = ''.join(f'{circ(l + ")") if l == correcta else l + ")"}{t}{"; " if i < len(ops) - 1 else "."} ' for i, (l, t) in enumerate(ops))
    return f'<div class="q"><b>{n}) {enunciado}:</b> {h}</div>'


def memoria(titulo, sub, preguntas):
    """las preguntas que recordaron quienes rindieron: numeradas como las pasaron, con la respuesta a mano debajo de cada una"""
    h = f'<div class="hj gp mem"><div class="tit"><b>{titulo}</b><span>{sub}</span></div>'
    for n, q, r in preguntas:
        h += f'<div class="q">{n}) {q}</div>' + r
    return h + '</div>'


# ═════════════════════════ figuras del desarrollo (a mano, en azul) ═════════════════════════
def svg(w, h, cuerpo):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="font-family:Mano;font-size:13px" fill="none" stroke="{AZ}" stroke-width="1.4" '
            f'stroke-linecap="round"><defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{AZ}" stroke="none"/></marker><marker id="fl0" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{AZ}" stroke="none"/></marker></defs>{cuerpo}</svg>')


def caja(x, y, w, h, t, tam=13):
    ls = t.split('|')
    y0 = y + h / 2 - (len(ls) - 1) * tam * .55
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
            + ''.join(f'<text x="{x + w / 2}" y="{y0 + i * tam * 1.1 + 4}" text-anchor="middle" fill="{AZ}" stroke="none" font-size="{tam}">{l}</text>' for i, l in enumerate(ls)))


def flecha(x1, y1, x2, y2, t='', dx=0, dy=-5):
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#fl)"/>'
    if t: s += f'<text x="{(x1 + x2) / 2 + dx}" y="{(y1 + y2) / 2 + dy}" text-anchor="middle" fill="{AZ}" stroke="none" font-size="12">{t}</text>'
    return s


def fig_kanban():
    def et(x, y, *ls):
        return ''.join(f'<text x="{x}" y="{y + i * 13}" text-anchor="middle" fill="{AZ}" stroke="none" font-size="11.5">{l}</text>' for i, l in enumerate(ls))
    c = (caja(0, 44, 120, 50, 'Proceso anterior|(produce)') + caja(220, 44, 120, 50, 'Punto de|almacenaje') + caja(440, 44, 120, 50, 'Proceso siguiente|(consume)')
         + flecha(440, 60, 340, 60) + flecha(340, 80, 440, 80) + flecha(220, 60, 120, 60) + flecha(120, 80, 220, 80)
         + et(390, 22, '② va con el Kanban', 'de transporte') + et(390, 108, '③ vuelve con', 'el contenedor')
         + et(170, 22, '④ el Kanban de producción', 'queda como orden') + et(170, 108, '⑤ repone', 'la pieza')
         + et(500, 112, '① empieza a usar', 'un contenedor'))
    return svg(560, 134, c)


def fig_pycp():
    def doble(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-start="url(#fl0)" marker-end="url(#fl0)"/>'
    c = (caja(250, 6, 160, 38, 'PMP: qué, cuánto, cuándo') + caja(20, 84, 170, 46, 'PRMat (MRP I)|materiales → OP') + caja(245, 84, 170, 46, 'POM|carga de máquina → CAL')
         + caja(470, 84, 170, 46, 'PRMan (MRP II)|capacidad (TR)') + caja(245, 168, 170, 38, 'LOFyDT: lanza órdenes') + caja(470, 168, 170, 38, 'Fabricación')
         + caja(470, 238, 170, 38, 'CTP: control') + caja(245, 238, 170, 38, 'Calidad')
         + doble(275, 44, 120, 84) + doble(385, 44, 550, 84) + doble(330, 44, 330, 84)
         + flecha(330, 130, 330, 168) + flecha(415, 187, 470, 187) + flecha(555, 206, 555, 238)
         + flecha(470, 257, 415, 257) + '<polyline points="640,257 670,257 670,25 410,25" marker-end="url(#fl)"/>'
         + f'<text x="20" y="160" fill="{AZ}" stroke="none" font-size="11.5">ida y vuelta: lo que calculan</text>'
         + f'<text x="20" y="174" fill="{AZ}" stroke="none" font-size="11.5">PRMat, POM y PRMan vuelve al PMP</text>'
         + f'<text x="684" y="80" fill="{AZ}" stroke="none" font-size="11.5" transform="rotate(90 684 80)">lo que pasó en planta → PMP</text>')
    return svg(700, 284, c)


def fig_piramide():
    niveles = [('ERP', 'información: gestión de toda la empresa'), ('MES', 'ejecución de la producción en tiempo real'),
               ('SCADA', 'supervisión y adquisición de datos'), ('PLC', 'control de máquinas y procesos'),
               ('Sensores · actuadores · IIoT', 'nivel de campo: tiempo real, baja latencia')]
    c, H, W0, x0 = '', 40, 330, 20
    for i, (n, d) in enumerate(niveles):
        y = 8 + i * H
        a = (i + 1) / len(niveles) * W0; b = (i + 2) / len(niveles) * W0 if i < len(niveles) - 1 else W0 + 40
        a = 60 + i * 66; b = a + 66
        xm = x0 + W0 / 2 + 20
        c += (f'<polygon points="{xm - a / 2},{y + H} {xm + a / 2},{y + H} {xm + max(a - 66, 20) / 2},{y} {xm - max(a - 66, 20) / 2},{y}"/>'
              f'<text x="{xm}" y="{y + H / 2 + 5}" text-anchor="middle" fill="{AZ}" stroke="none" font-size="13">{n}</text>'
              f'<text x="{xm + 200}" y="{y + H / 2 + 5}" fill="{AZ}" stroke="none" font-size="12">← {d}</text>')
    return svg(640, 8 + len(niveles) * H + 6, c)


def fig_carta():
    W, H, x0, y0 = 560, 200, 46, 14
    lsc, lc, lic = 40, 100, 160
    pts = [100, 88, 112, 96, 82, 118, 104, 92, 30, 98, 84, 80, 78, 76, 74, 110, 92, 106]
    xs = [x0 + 14 + i * 27 for i in range(len(pts))]
    c = (f'<line x1="{x0}" y1="{lsc}" x2="{W - 10}" y2="{lsc}" stroke-dasharray="6 4"/><line x1="{x0}" y1="{lc}" x2="{W - 10}" y2="{lc}"/>'
         f'<line x1="{x0}" y1="{lic}" x2="{W - 10}" y2="{lic}" stroke-dasharray="6 4"/>'
         f'<text x="{x0 - 6}" y="{lsc + 4}" text-anchor="end" fill="{AZ}" stroke="none" font-size="12">LSC</text>'
         f'<text x="{x0 - 6}" y="{lc + 4}" text-anchor="end" fill="{AZ}" stroke="none" font-size="12">LC</text>'
         f'<text x="{x0 - 6}" y="{lic + 4}" text-anchor="end" fill="{AZ}" stroke="none" font-size="12">LIC</text>'
         f'<polyline points="{" ".join(f"{x},{y}" for x, y in zip(xs, pts))}"/>'
         + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{AZ}"/>' for x, y in zip(xs, pts))
         + f'<circle cx="{xs[8]}" cy="{pts[8]}" r="9"/><text x="{xs[8] + 12}" y="{pts[8] - 6}" fill="{AZ}" stroke="none" font-size="12">① punto fuera de los límites: causa asignable</text>'
         + f'<rect x="{xs[10] - 8}" y="{pts[14] - 10}" width="{xs[14] - xs[10] + 16}" height="{pts[10] - pts[14] + 20}" rx="6" stroke-dasharray="3 3"/>'
         + f'<text x="{xs[10] - 4}" y="{H - 10}" fill="{AZ}" stroke="none" font-size="12">② 5 puntos seguidos en un mismo sentido: tendencia</text>')
    return svg(W, H, c)


# ═════════════════════════ 1º parcial · caso de análisis (Bookland) ═════════════════════════
VENTAS, CADA, PLAZO, ATRASO, ESTANTE, ALMACEN, DIAS = 5, 15, 12, 2, 30, 200, 25
CRECE, ANIOS = .20, 5


def bookland():
    h_ = ATRASO * VENTAS                       # H: factor de riesgo = días de atraso × consumo diario
    sp = h_ + VENTAS * PLAZO                    # sp = H + c × d
    tope = VENTAS * (ATRASO + PLAZO + CADA)     # q = c (Sp + d + p) − (S remanente + S pendiente)
    hay = ESTANTE + ALMACEN
    anual = (1 + CRECE) ** (1 / ANIOS) - 1
    datos = ''.join(f'<div>{t}</div>' for t in (
        f'Ventas diarias: {VENTAS} libros.', f'Pedidos al proveedor: cada {CADA} días.', f'Stock en las estanterías dentro de la tienda: {ESTANTE} unidades.',
        f'Stock en el almacén: {ALMACEN} unidades.', f'Los proveedores sirven la mercancía en {PLAZO} días, y si viene con retraso, {ATRASO} días más.',
        f'La librería abre {DIAS} días hábiles al mes con demanda constante todos los días.'))
    h = ('<div class="hj gp caso"><h2>CASO DE ANÁLISIS COMO EJEMPLO</h2>'
         '<p class="int" style="margin-bottom:2pt">La librería Bookland tiene una tienda en plena ciudad de Córdoba. Su actividad es la venta de libros de deportes. '
         'Los datos que presenta esta empresa son los siguientes:</p>'
         f'<div class="dat">{datos}</div>'
         '<div class="q">a) Indique qué método de control de inventario sería más acorde aplicar en esta empresa y calcule el Stock de protección y el punto de pedido para ese método.</div>'
         + mano(f'<b>Cantidades variables y fechas fijas</b>: se pide cada {CADA} días (fecha fija) con demanda constante y, en cada revisión, se calcula cuánto pedir.',
                f'sp = H + c × d = {ATRASO} × {VENTAS} + {VENTAS} × {PLAZO} = {h_} + {VENTAS * PLAZO} = <b>{sp} libros</b> &nbsp;(H: los {ATRASO} días de atraso)',
                f'<b>Punto de pedido = {sp} libros</b>: con {sp} alcanza para los {PLAZO} días de entrega más {ATRASO} de atraso.',
                f'En cada revisión: q = c (Sp + d + p) − (S rem. + S pend.) = {VENTAS} ({ATRASO} + {PLAZO} + {CADA}) − (S rem. + S pend.) = {tope} − (S rem. + S pend.)',
                f'Hoy hay {ESTANTE} + {ALMACEN} = {hay} libros &gt; {tope}: en esta revisión no se pide.')
         + '<div class="q">b) Diseñe un indicador de productividad que podrían utilizarse en este caso.</div>'
         + mano('Productividad = lo obtenido / los recursos usados.',
                f'<b>Libros vendidos en el mes / horas de atención de la tienda en el mes</b> (o por empleado): {VENTAS} × {DIAS} = {VENTAS * DIAS} libros por mes sobre las horas trabajadas.',
                'Otro: rotación = libros vendidos en el período / stock medio (cuántas veces se renueva el stock).')
         + '<div class="q">c) Si la librería desea ampliar sus ventas un 20% más en los próximos 5 años; ¿cómo debería ser su horizonte de planeamiento? Explique cómo realizaría la planificación para ello..</div>'
         + mano(f'<b>Mediano plazo</b> (unos 5 años; el largo plazo es de 10 a 20 años y el corto, hasta un año).',
                f'Meta: aumentar las ventas un {round(CRECE * 100)} % en {ANIOS} años (de {VENTAS} a {num(VENTAS * (1 + CRECE))} libros por día). Se parte en planes anuales '
                f'(≈ {num(anual * 100, 1)} % por año) y el 1º año se programa en detalle: el objetivo en infinitivo («aumentar las ventas»), las estrategias '
                '(más títulos, venta online, promociones), las actividades con sus recursos, tiempos, responsables y fechas, y los indicadores para controlar el avance.')
         + '<div style="text-align:center;margin-top:10pt;font-weight:700">FIN</div></div>')
    return [('largo', h)]


# ═════════════════════════ 1º parcial · preguntas de otros años ═════════════════════════
ABC_CORTA = ('Ordenar los ítems por su valor de consumo anual (consumo × precio) y dividirlos en A (≈ 20 % de los ítems, ≈ 80 % del valor), '
             'B (≈ 30 %, ≈ 15 %) y C (≈ 50 %, ≈ 5 %). Sirve para decidir cuánto control lleva cada ítem; se usa cuando hay muchos ítems en el almacén.')


def dev_abc(n):
    return desarrollo(f'{n}) Clasificación ABC', [(f'{n})', '', mano(
        '<b>Pasos</b><ol><li>Listar los ítems con su consumo anual y su precio.</li><li>Valor de consumo = consumo × precio.</li>'
        '<li>Ordenar de mayor a menor valor.</li><li>% de cada uno sobre el total y % acumulado (del valor y de los ítems).</li>'
        '<li>Cortes (≈ 80 % y 95 % del valor) → A, B, C.</li><li>Graficar: % acumulado de ítems (X) contra % acumulado del valor (Y).</li></ol>'
        '<b>Control</b>: A estricto (inventario permanente, revisión frecuente, fechas fijas); B intermedio; C simple (lotes grandes, punto de pedido).')
        + '<div class="fig">' + svg(360, 150, '<line x1="40" y1="130" x2="340" y2="130"/><line x1="40" y1="130" x2="40" y2="10"/>'
                                     '<polyline points="40,130 100,34 190,16 340,10" stroke-width="2"/>'
                                     '<line x1="100" y1="130" x2="100" y2="10" stroke-dasharray="4 4"/><line x1="190" y1="130" x2="190" y2="10" stroke-dasharray="4 4"/>'
                                     f'<text x="70" y="120" fill="{AZ}" stroke="none">A</text><text x="145" y="120" fill="{AZ}" stroke="none">B</text>'
                                     f'<text x="265" y="120" fill="{AZ}" stroke="none">C</text><text x="8" y="38" fill="{AZ}" stroke="none" font-size="11">80%</text>'
                                     f'<text x="92" y="146" fill="{AZ}" stroke="none" font-size="11">20%</text><text x="180" y="146" fill="{AZ}" stroke="none" font-size="11">50%</text>'
                                     f'<text x="300" y="146" fill="{AZ}" stroke="none" font-size="11">% ítems</text>') + '</div>')])


def p1_tema1():
    h = memoria('Gestión Industrial de la Producción · 1º parcial · Tema 1', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Enunciar 3 características del sistema de control de gestión.', mano(
            '• Definición de objetivos claros (metas precisas a alcanzar).', '• Planificación de las acciones para lograrlos.',
            '• Parámetros de control: criterios para evaluar si las acciones son efectivas.', '(Además: evaluación de resultados y toma de decisiones con los datos.)')),
        (2, '¿Qué es la gestión de stock?', mano(
            'Es organizar en forma dinámica el flujo de ítems del almacén (ubicaciones, trazabilidad, orden de reposición FIFO, LIFO o PPP) para tener las materias primas '
            'y los productos en la cantidad justa, en el momento adecuado y al menor costo: el balance entre tener stock para no parar la producción y tener poco para '
            'bajar costos y espacio.')),
        (3, 'Componentes de la gestión de compra.', mano(
            'El costo de la gestión de compra (K, igual en cada compra): sueldos del personal de compras y activadores, gastos de comunicaciones, inspección del material y trámites administrativos (facturación).',
            'Por período: C<sub>adq</sub> = K × D / q (D demanda anual, q cantidad por compra).')),
        (4, '¿Para qué sirven los métodos de control de inventario?', mano(
            'Para decidir <b>cuándo y cuánto pedir</b> sin quedarse sin stock ni acumular de más.',
            '• Cantidades fijas y fechas variables: se pide el lote económico cuando el stock llega al punto de pedido (sp = H + c × d).',
            '• Cantidades variables y fechas fijas: en cada revisión se pide q = c (Sp + d + p) − (S rem. + S pend.).')),
        (5, 'Clasificación de productos ABC: concepto, cuándo se utiliza, para qué sirve y pasos.', mano(ABC_CORTA + ATRAS)),
    ])
    return [('largo', h + dev_abc(5))]


def p1_tema2():
    h = memoria('Gestión Industrial de la Producción · 1º parcial · Tema 2', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, '2 funciones del Ing. de producto.', mano(
            '• Especifica la naturaleza, el funcionamiento y la calidad del producto: planos y dibujos, materiales, relación conjunto-componente y costo estándar.',
            '• Verifica el producto con estándares de calidad, funcionamiento, precisión, fabricación y reparación (y da asistencia técnica para resolver problemas de producción).')),
        (2, 'Costo de almacenamiento.', mano(
            'Los costos indirectos de tener stock: capital inmovilizado (intereses), riesgo de obsolescencia y costos operativos del almacén (mantenimiento, impuestos, alquiler, seguros).',
            'Se toma como un % P del valor (20 a 40 %): C<sub>alm</sub> = P × q × b / 2 (b precio; q/2 el stock medio). Crece con q; el de adquisición baja: el mínimo del total es el lote económico.')),
        (3, '2 métodos de control de inventario.', mano(
            '• <b>Cantidades fijas y fechas variables</b>: siempre el mismo lote (el económico); se pide al llegar al stock de protección (punto de pedido).',
            '• <b>Cantidades variables y fechas fijas</b>: se revisa cada cierto período y se pide lo que falta: q = c (Sp + d + p) − (S rem. + S pend.).')),
        (4, 'Explicar clasificación ABC.', mano(ABC_CORTA + ATRAS)),
        (5, '¿Para qué se utilizan los tableros de control de gestión?', mano(
            'Transforman la misión y la estrategia en indicadores y objetivos operativos claros, y los muestran en una interfaz visual (porcentajes, gráficos, semáforos) '
            'para monitorear el rendimiento, comparar lo real con lo esperado y tomar decisiones a tiempo.')),
    ])
    return [('largo', h + dev_abc(4))]


# ═════════════════════════ 2º parcial · hoja de la cátedra 2025 ═════════════════════════
R10 = mano('• Eliminación de improductividades', '• Calidad en la fuente', '• Carga de máquina uniforme')
R11 = mano('• Fabricación de elementos (producción de partes)', '• Montaje final (unión de partes y submontajes en el producto terminado)')
R12 = mano('Es el tiempo total que tarda un lote en ser procesado en una operación:',
           '<b>TR = TC1 + TPM + Tu × n + TC2 + TT</b>',
           'TC1: cola antes de ser procesado · TPM: preparación de la máquina · Tu × n: tiempo unitario por las n piezas · '
           'TC2: cola esperando ser retirado · TT: transporte al puesto siguiente.')
R13 = mano('<b>Entra</b>: del PMP, qué, cuánto y para cuándo fabricar; y las bases de estructura de producto (despiece), secuencia de fabricación, materias primas, materiales y stock.',
           '<b>Produce</b>: las órdenes de producción planeadas (OP: código, ítems, MP asignada, fecha de inicio prevista, estado y prioridad), la asignación de lo que hay '
           'en stock y los pedidos al sistema de compras de lo que falta.')


def p2_2025():
    cab = (f'<div class="cab"><div class="logo"><img src="{SP.escudo_uri()}" alt=""><span class="utn">UTN</span><span class="fr">FACULTAD<br>REGIONAL<br>CÓRDOBA'
           '<small>INGENIERÍA EN SISTEMAS DE INFORMACIÓN</small></span></div>'
           '<div class="t"><div class="t1">EVALUACIÓN PARCIAL 2</div><div class="t2">[GIP]</div></div>'
           '<div class="d">Nota: <span class="u"></span><br>Curso: 4K1a &nbsp; Fecha: 30/05/2025<br>Docente: <span class="u"></span></div></div>'
           '<div class="alu"><span>Apellido y Nombres: <span class="u"></span></span><span>Legajo: <span class="u2"></span></span></div>')
    h = ('<div class="hj gp">' + cab
         + '<p class="int"><b>Objetivo:</b> evaluar el nivel de comprensión de los contenidos realizados sobre los temas Planeamiento y Control de la Producción, y Fabricación, '
           'de la asignatura; así como el nivel de relación entre los contenidos teóricos.</p>'
         + '<p class="int"><b>Puntaje:</b> 0.5 puntos preguntas 1 a 11; 1 punto pregunta 12; 1.5 puntos pregunta 13 y 2 puntos pregunta 14. El parcial se aprueba con el 60% '
           'completado correctamente (es decir, con nota igual a 6 puntos).</p>'
         + mc(1, 'La estructura de producto define', [('a', 'los materiales que componen un producto'), ('b', 'la secuencia de fabricación'),
              ('c', 'los procesos necesarios para lograr la fabricación y despacho de una unidad de producto terminado'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'd')
         + mc(2, 'El Plan maestro de Producción', [('a', 'es la entrada del sistema de planeamiento de los Requerimientos de materiales'),
              ('b', 'es la entrada del sistema de planeamiento de fabricación'), ('c', 'es el reflejo de la cantidad de ítems a fabricar determinados por la gerencia para una determinada fecha'),
              ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'd')
         + mc(3, 'La división de un lote en proceso de producción para que la operación siguiente sea efectuada por más de una máquina se denomina',
              [('a', 'traslapado'), ('b', 'segmentado'), ('c', 'asignación de prioridades a las operaciones de manufactura'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'b')
         + mc(4, 'El sistema de Planeamiento de los Requerimientos de Fabricación realiza', [('a', 'el planeamiento de capacidad de la planta'), ('b', 'la carga de máquina'),
              ('c', 'el balance de línea'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'a')
         + mc(5, 'Determinar la posibilidad de poseer la materia prima para satisfacer las órdenes planeadas por el Plan Maestro de Producción es una función de',
              [('a', 'stock'), ('b', 'logística'), ('c', 'el sistema de planeamiento de los requerimientos de materiales'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'c')
         + mc(6, 'Las técnicas de planeamiento “hacia adelante” y “hacia atrás”, son técnicas de', [('a', ' cálculo de capacidad finita'), ('b', 'cálculo de capacidad infinita'),
              ('c', 'carga de máquina'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'b')
         + mc(7, 'La calendarización de las operaciones es una salida del subsistema', [('a', 'planeamiento de requerimientos de fabricación'),
              ('b', 'lanzamiento de ordenes de manufactura'), ('c', 'programación de las ordenes de manufactura'), ('d', 'todas correctas'), ('e', 'ninguna correcta')], 'c')
         + mc(8, 'El balance de línea pretende', [('a', ' distribuir el trabajo según la antigüedad de los operarios'), ('b', ' utilizar toda la mano de obra de la empresa'),
              ('c', ' disminuir los tiempos muertos'), ('d', ' todas correctas'), ('e', ' ninguna correcta')], 'c')
         + mc(9, 'En una empresa donde se produce en serie, los encargados realizan el seguimiento de la producción mediante', [('a', ' la hoja de operaciones'),
              ('b', ' la hoja de ruta'), ('c', ' el kanban de producción'), ('d', ' todas correctas'), ('e', ' ninguna correcta')], 'e')
         + mano('(en serie, el supervisor sigue la producción con la sumaria de hojas de operaciones; la hoja de ruta es de la fabricación por lote)')
         + '<div class="q"><b>10) Enuncie 3 (tres) elementos internos de Justo a Tiempo.</b></div>' + R10
         + '<div class="q"><b>11) Enuncie 2 (dos) actividades fundamentales de fabricación.</b></div>' + R11
         + '<div class="q"><b>12) ¿A qué se denomina tiempo de recorrido? Indique sus componentes.</b></div>' + R12
         + '<div class="q"><b>13) Indique de dónde obtiene la información el subsistema MRP I y qué información produce.</b></div>' + R13
         + '<div class="q"><b>14) Explique cómo funciona el sistema de control de producción en Justo a Tiempo.</b></div>'
         + mano('Con <b>Kanban</b> (sistema «pull»): cada proceso le pide al anterior solo lo que consumió, en el momento justo, sin acumular stock. '
                'Usa 2 tarjetas que acompañan al producto: el Kanban de transporte (para pasar de un proceso al siguiente) y el Kanban de producción (la orden de fabricar para reponer).' + ATRAS)
         + '<div class="pie"><span>Ciclo lectivo: 2025 Turno: [Mañana]</span><span>Hoja: ........ de ........</span></div></div>')
    dev = desarrollo('14) Kanban: cómo circulan las tarjetas', [('14)', '2 p', mano(
        '<ol><li>Cuando se empieza a usar un contenedor, se le saca el Kanban de transporte.</li>'
        '<li>Un operario lleva ese Kanban al punto de almacenaje del proceso anterior a buscar la pieza.</li>'
        '<li>Le pone el Kanban de transporte al contenedor con la pieza y lo lleva.</li>'
        '<li>El Kanban de producción que tenía ese contenedor queda como orden de producción para el proceso anterior.</li>'
        '<li>El proceso anterior fabrica lo antes posible la pieza para reponer la que se llevaron.</li></ol>'
        'Así el montaje final queda encadenado con los procesos anteriores y los subcontratistas: se produce solo lo que se consume.')
        + f'<div class="fig">{fig_kanban()}</div>')])
    return [('largo', h + dev)]


# ═════════════════════════ 2º parcial · preguntas de otros años ═════════════════════════
def p2_v1():
    h = memoria('Gestión Industrial de la Producción · 2º parcial · versión 1', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Por qué el JIT no es viable en Argentina.', mano(
            'JIT necesita proveedores confiables que entreguen lo justo y a tiempo (compra JIT a un solo proveedor), demanda estable para nivelar la carga y estabilidad. '
            'Acá hay inflación, trabas a las importaciones, proveedores únicos y problemas de transporte: el abastecimiento es incierto y las empresas prefieren tener stock '
            'como protección (y para cubrirse de las subas de precios).')),
        (2, 'Características y objetivos del PyCP.', mano(
            '<b>Objetivos</b>: satisfacer al cliente en cantidad y plazo al menor costo; asegurar la materia prima en el momento y lugar; establecer las cantidades a fabricar por período; '
            'optimizar el uso de los recursos; mantener cero stocks.',
            '<b>Características</b>: parte de los pronósticos de demanda, los objetivos de la empresa y la estructura de producto; es un sistema de subsistemas relacionados '
            '(EP, PMP, PRMat, PRMan, POM, LOFyDT, CTP) cuyo centro es el PMP (qué, cuánto y cuándo).')),
        (3, 'Explicar el PRM1 y los documentos que emite.', mano(
            'El PRM1 (planeamiento de requerimientos de materiales) calcula, con el despiece de la estructura de producto, la materia prima y los materiales que necesita cada lote '
            'del PMP (demanda dependiente) y si se tienen: lo que hay se asigna a la orden y lo que falta se pide a compras. Arma los lotes con código y fecha de inicio estimada.',
            '<b>Emite</b>: las órdenes de producción planeadas (OP), la reserva o asignación de stock a cada orden y los pedidos de compra de lo faltante.')),
        (5, 'Diferencia entre mantenimiento cíclico y periódico.', mano(
            'Los dos son preventivos. El <b>periódico</b> se hace cada cierto tiempo de calendario (cada mes, cada 6 meses), se use o no la máquina. '
            'El <b>cíclico</b> sigue un programa ligado al uso: cada tantas horas de funcionamiento o unidades producidas (lo que marca el «odómetro» de la máquina).')),
    ])
    return [('largo', h)]


def p2_v2():
    h = memoria('Gestión Industrial de la Producción · 2º parcial · versión 2', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Opción múltiple: referido al planeamiento y control de la producción, cómo se relacionan sus subsistemas.', mano(
            'El PMP dice qué, cuánto y cuándo; con eso el PRMat arma las órdenes y les asigna materiales, el PRMan calcula la capacidad (TR) y el POM hace la carga de máquina y el calendario. '
            'Todo vuelve al PMP; el LOFyDT lanza las órdenes a fabricación con sus documentos y el CTP informa el avance a Calidad y al PMP.' + ATRAS)),
        (2, 'Listar 3 elementos de Just In Time (JIT).', R10),
        (3, '2 funciones fundamentales del área de fabricación.', R11),
        (4, 'Un indicador para un encargado de mantenimiento que quiera evaluar el rendimiento del mantenimiento preventivo que se está haciendo.', mano(
            '<b>Hs de mantenimiento correctivo / Hs de mantenimiento preventivo</b>: si baja con el tiempo, el preventivo está funcionando (hay menos roturas que reparar).',
            'También: Hs paradas por mantenimiento / Hs de producción total.')),
        (5, '¿Cuál es la información que le entra al PRM1 y qué información tiene como salida?', R13),
    ])
    dev = desarrollo('1) Relación entre los subsistemas del PyCP', [('1)', '', f'<div class="fig">{fig_pycp()}</div>')])
    return [('largo', h + dev)]


# ═════════════════════════ 3º parcial · preguntas de otros años ═════════════════════════
LOGIS = mano('Es el conjunto de actividades de planeamiento, implementación y control del flujo eficiente de materiales, productos e información: la '
             '<b>logística de aprovisionamiento</b> (de los proveedores a la fábrica) y la <b>de distribución</b> (de la fábrica a los centros de distribución y clientes).',
             '<b>Objetivos</b>: maximizar el nivel de servicio (satisfacción del cliente interno o externo) y minimizar el costo de gestión.')
COSTOS_CAL = mano('El dinero gastado para obtener la calidad requerida, en 4 categorías:',
                  '• <b>Prevención</b>: evitar defectos (sistema de calidad, capacitación, planes).', '• <b>Evaluación</b>: controles, ensayos, auditorías de productos y materiales.',
                  '• <b>Fallas internas</b>: defectos detectados antes de entregar (reprocesos, desperdicio).', '• <b>Fallas externas</b>: defectos después de entregar (garantías, devoluciones, reclamos).')


def p3_tema1():
    h = memoria('Gestión Industrial de la Producción · 3º parcial · Tema 1', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Explicar para qué es y para qué sirve IOT, PLC, ERP, SCADA, MES.', mano(
            '• <b>IoT</b> (IIoT): sensores y dispositivos conectados que reportan variables en tiempo real (temperatura, vibración, consumo); p. ej. para el mantenimiento predictivo.',
            '• <b>PLC</b>: controlador lógico programable; controla una máquina o proceso con lógica programada, en tiempo real.',
            '• <b>SCADA</b>: supervisión y adquisición de datos: supervisa y maneja los procesos desde una interfaz central (monitoreo remoto, alarmas).',
            '• <b>MES</b>: sistema de ejecución de manufactura: gestiona la producción en tiempo real (tiempos, materiales, calidad); es el puente entre la planta y la gestión.',
            '• <b>ERP</b>: sistema de gestión integral de la empresa (finanzas, compras, ventas, RR. HH., producción) para planificar los recursos.' + ATRAS)),
        (2, 'Eventos detectables por el compresor de amoníaco.', mano(
            'Con sus sensores: presión de succión o de descarga fuera de rango, temperatura de descarga alta, vibraciones anormales (rodamientos, desalineación), '
            'nivel o presión de aceite bajos, fuga de amoníaco (detector de gas), sobrecorriente del motor y las horas de marcha y arranques (para programar el mantenimiento).')),
        (3, 'Tipos de control de calidad.', mano(
            '• Según quién lo hace: <b>autocontrol</b> (el operario capacitado) o <b>inspección</b> (un tercero, contra un patrón).',
            '• Según el método: <b>empíricos</b> (inspección 100 % o parcial) o <b>estadísticos</b> (por atributos o por variables).',
            '• La inspección puede ser por variables o atributos; fija o volante; de recepción, de preparación, de proceso o final.')),
        (4, 'Industria 4.0: concepto y beneficios.', mano(
            'Es digitalizar los procesos productivos con sensores y sistemas de información interconectados (IoT): la fábrica no solo se automatiza sino que toma decisiones '
            'con datos en tiempo real (sistemas ciberfísicos). Concepto del gobierno alemán (2010).',
            '<b>Beneficios</b>: eficiencia operativa, mantenimiento predictivo y gestión remota, flexibilidad, personalización de productos, nuevos productos, servicios y puestos de trabajo.')),
        (5, 'Logística: concepto y objetivos.', LOGIS),
    ])
    dev = desarrollo('1) Pirámide de automatización', [('1)', '', f'<div class="fig">{fig_piramide()}</div>' + mano(
        'De abajo hacia arriba los datos suben y se resumen; de arriba hacia abajo bajan las decisiones (integración vertical ERP – MES – SCADA – PLC).'))])
    return [('largo', h + dev)]


def p3_tema2():
    h = memoria('Gestión Industrial de la Producción · 3º parcial · Tema 2', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Herramientas de la industria 4.0: 5, para qué sirven y dónde se usan.', mano(
            '• <b>IoT industrial</b>: sensores en las máquinas que reportan en tiempo real → mantenimiento predictivo.',
            '• <b>Big data y analítica</b>: detecta patrones y anomalías en los datos de los sensores → ajustar el proceso antes de que salgan piezas defectuosas.',
            '• <b>Simulación y gemelo digital</b>: copia digital de una línea → probar cambios sin parar la planta.',
            '• <b>Robots colaborativos y AGV</b>: trabajan junto a las personas en el armado y mueven materiales dentro de la planta.',
            '• <b>Manufactura aditiva (3D)</b>: repuestos a demanda y productos personalizados sin moldes.')),
        (2, 'Los costos de la calidad: decir cuáles son y explicar brevemente.', COSTOS_CAL),
        (3, 'La calibración (requisito de las normas ISO 9000).', mano(
            'Los equipos con que se hacen las mediciones y los ensayos deben controlarse y <b>calibrarse periódicamente</b>, con procedimientos escritos y registros, '
            'y su incertidumbre tiene que ser compatible con el ensayo: si el instrumento mide mal, todo el control de calidad pierde valor.')),
        (4, 'Concepto de calidad en la industria.', mano(
            'Calidad es la <b>aptitud para el uso</b>: las características de un producto o servicio que lo hacen apto para satisfacer las necesidades del cliente. '
            'Se construye con características de calidad (tecnológicas, psicológicas, de tiempo, contractuales, éticas) traducidas en parámetros: calidad de diseño, de especificaciones y de conformidad.')),
        (5, 'ISO 9000, 9001 y 9004: para qué sirven.', mano(
            '• <b>ISO 9000</b>: da los lineamientos para elegir con criterio cuál de las normas usar.',
            '• <b>ISO 9001</b>: para asegurar a un cliente, por contrato, la calidad de lo que se le provee; abarca diseño, producción, instalación y servicio posventa (se certifica).',
            '• <b>ISO 9004</b>: para que la dirección tenga la garantía de que la empresa produce con calidad; da los requisitos del sistema de calidad (es el primer paso lógico).')),
    ])
    return [('largo', h)]


def p3_otro():
    h = memoria('Gestión Industrial de la Producción · 3º parcial · otro parcial', 'preguntas que se tomaron en otros años (de memoria)', [
        (1, 'Un gráfico de análisis de control: mirarlo y decir qué se interpreta.', mano(
            'Si todos los puntos caen entre los límites de control sin formar patrones, el proceso está <b>bajo control estadístico</b> (solo causas aleatorias). '
            'Hay una causa asignable que investigar si hay un punto fuera de los límites, 5 puntos seguidos de un mismo lado de la línea central o 5 seguidos en un mismo sentido (tendencia).' + ATRAS)),
        (2, 'Se dan un CAP y un CPK: qué significan esos valores.', mano(
            '<b>CAP (Cp) = (LTS − LTI) / 6σ</b>: la precisión; compara la tolerancia con la dispersión del proceso. &gt; 1: todas las piezas buenas; &lt; 1: hay defectuosas.',
            '<b>CPK</b> = el menor de (LTS − x̄) / 3σ y (x̄ − LTI) / 3σ: la exactitud, qué tan centrado está. &gt; 1 bien; &lt; 1 sale producto fuera de tolerancia.',
            'Si CAP &gt; 1 y CPK &lt; 1, el proceso es capaz pero está descentrado: hay que centrarlo.')),
        (3, 'Una empresa de testing quiere implementar una ISO 9000: ¿cuál le recomendaría?', mano(
            'Primero armar su sistema de calidad según la <b>ISO 9004</b> y después certificar la <b>ISO 9003</b>: es la que abarca solo la inspección y los ensayos finales, '
            'que es lo que hace una empresa de testing (la 9001 suma diseño, producción, instalación y posventa; la 9002, producción e instalación).')),
        (4, 'Indique un indicador de logística. Justifique.', mano(
            '<b>Nivel de servicio = pedidos entregados completos y a tiempo / pedidos totales × 100.</b> Mide el primer objetivo de la logística, la satisfacción del cliente; '
            'se mira junto con el costo logístico / ventas (el otro objetivo: minimizar el costo).')),
        (5, '¿Qué es nivel de campo?', mano(
            'El nivel más bajo de la pirámide de comunicación industrial: los sensores y actuadores que están en contacto con el proceso. Trabaja en tiempo real y con baja latencia, '
            'y le pasa los datos al nivel de control (PLC, SCADA).')),
        (6, '¿Qué es dark analytics?', mano(
            'Es analizar los «datos oscuros»: los que la empresa genera y guarda pero no usa (no estructurados: imágenes, video, audio, registros de máquinas, textos), '
            'con IA y big data, para sacarles información útil. Es una de las tecnologías de la Industria 5.0.')),
        (7, 'Enuncie 3 tecnologías de Industria 4.0.', mano('• Internet de las cosas industrial (IIoT)', '• Big data y analítica de datos', '• Robots colaborativos (cobots)')),
        (8, 'Dé 2 ejemplos de costos de calidad internos.', mano('Costos de fallas internas (antes de entregar):', '• reprocesar o retrabajar las piezas defectuosas', '• el desperdicio (scrap) de las que no se pueden recuperar')),
    ])
    dev = desarrollo('1) Cómo se lee una carta de control', [('1)', '', f'<div class="fig">{fig_carta()}</div>' + mano(
        'Para que la carta tenga sentido hacen falta al menos 4 puntos; un punto fuera se investiga, se elimina y se recalculan los límites sin él.'))])
    return [('largo', h + dev)]


EXAMENES = (
    ('p1', 'caso-de-analisis-bookland-resuelto', 'GIP · 1º parcial: caso de análisis como ejemplo (librería Bookland, resuelto)', bookland),
    ('p1', 'preguntas-1er-parcial-resueltas', 'GIP · 1º parcial: preguntas que se tomaron en otros años (temas 1 y 2, resueltas)', lambda: p1_tema1() + p1_tema2()),
    ('p2', 'parcial-2025-resuelto', 'GIP · 2º parcial 2025 (4K1): PyCP y fabricación (resuelto)', p2_2025),
    ('p2', 'preguntas-2do-parcial-resueltas', 'GIP · 2º parcial: preguntas que se tomaron en otros años (resueltas)', lambda: p2_v1() + p2_v2()),
    ('p3', 'preguntas-3er-parcial-resueltas', 'GIP · 3º parcial: preguntas que se tomaron en otros años (resueltas)', lambda: p3_tema1() + p3_tema2() + p3_otro()),
)


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = AN.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fn in EXAMENES:
            if filtro and filtro not in f'{parte}/{nombre}': continue
            A.guardar(fn(), os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
