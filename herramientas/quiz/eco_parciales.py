#!/usr/bin/env python3
"""Economía: los parciales en papel, resueltos a mano encima.

  · 1º parcial (microeconomía): el «1° Parcial» 2021 se rindió en el aula virtual. Se rehace la página como se ve ahí (cada
    pregunta en su recuadro, el cuadro de «Respuesta:» y las opciones con su círculo), sin los datos del intento, con la
    respuesta escrita a mano.
  · 2º parcial (economía de la empresa): la hoja de la cátedra de 2010 («Tercer Parcial»: proyecto de inversión, costeo
    por absorción y directo, capital de la empresa) pasada en limpio, con las respuestas a mano y, en otra hoja, el desarrollo
    (tabla del VAN, la TIR, los cuadros de resultados y los dos gráficos).
  · 3º parcial (macroeconomía): tres hojas de la cátedra (02/06/2023, 06/11/2023 y 2016), cada una en una sola página del
    alto que haga falta: arriba la hoja con la grilla completada a mano y las justificaciones, y abajo, después de una línea
    punteada, el desarrollo (las etapas del multiplicador del dinero y el tipo de cambio).

Todas las cuentas se hacen acá (no se escriben a mano en el código): si se cambia un dato, cambia el resultado en la hoja.
Salida: material/economia/p1|p2|p3/parciales/<nombre>.pdf
Desde la raíz: python3 herramientas/quiz/eco_parciales.py [parte del nombre]   (necesita Chromium y pymupdf)
"""
import os, sys, tempfile
from decimal import Decimal, ROUND_HALF_UP

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import asi_parciales as A           # noqa: E402  (CSS del desarrollo, mano, guardar)
import anotar as AN                 # noqa: E402  (chromium)

RAIZ = A.RAIZ
MAT = os.path.join(RAIZ, 'material', 'economia')
mano, mk, ATRAS, desarrollo, tabla_mano = A.mano, A.mk, A.ATRAS, A.desarrollo, A.tabla_mano
AZUL = A.AZUL


def num(x, d=2):
    """número con punto de miles y coma decimal, como en la hoja"""
    s = f'{x:,.{d}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
    return s


def entero(x): return num(x, 0)


A.CSS += """
.ec { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 11pt; line-height: 1.3; color: #111; }
.ec .cab1 { font-weight: 700; font-size: 11.6pt; line-height: 1.35; margin-bottom: 10pt; }
.ec .cab1 .cf { display: flex; gap: 14pt; } .ec .cab1 .mi { font-size: 13pt; } .ec .cab1 .cf span { white-space: nowrap; }
.ec .q { margin: 11pt 0 2pt; text-align: justify; } .ec .q > b:first-child { margin-right: 2pt; }
.ec .pts { float: right; font-weight: 700; font-style: italic; margin-left: 8pt; }
.ec .in { margin: 3pt 0 2pt 26pt; text-align: justify; } .ec .in2 { margin: 3pt 0 2pt 40pt; }
.ec .ops { display: flex; flex-wrap: wrap; column-gap: 18pt; row-gap: 1pt; margin: 2pt 0 2pt 26pt; }
.ec .ops > span { white-space: nowrap; } .ec .ops.col { display: block; } .ec .ops.col > span { display: block; margin: 1pt 0; }
.ec .ops.sb { justify-content: space-between; column-gap: 9pt; }
.ec .mano { font-family: Mano; color: #1d4ed8; font-size: 14.5pt; line-height: 1.08; font-weight: 500; margin: 3pt 0 6pt 34pt; }
.ec .mano.in3 { margin-left: 46pt; }
.ec .mano u { text-decoration-thickness: 1pt; }
.ec .mi { font-family: Mano; color: #1d4ed8; font-size: 15pt; line-height: .9; font-weight: 500; }
.ec .circ, .av .circ { display: inline-block; border: 1.3pt solid #1d4ed8; border-radius: 50%; padding: 0 2pt; margin: -1pt 1pt -1pt -3pt; transform: rotate(-8deg); }
.ec table.grilla { width: 100%; border-collapse: collapse; margin: 4pt 0 2pt; font-weight: 700; }
.ec table.grilla td { border: 1pt solid #000; padding: 0 5pt; height: 17pt; width: 16.66%; white-space: nowrap; }
.ec table.grilla td .mi { margin-left: 8pt; font-weight: 500; }
.ec .aviso { text-align: center; font-weight: 700; font-size: 11.4pt; line-height: 1.25; margin: 2pt 0 8pt; }
.ec .imp { font-weight: 700; font-size: 11.4pt; text-align: center; margin: 8pt 0 6pt; line-height: 1.3; }
.ec table.dat { border-collapse: collapse; border: 2.2pt double #000; margin: 4pt 0 4pt 26pt; font-size: 10.8pt; }
.ec table.dat td, .ec table.dat th { border: .8pt solid #000; padding: 0 6pt; height: 14pt; }
.ec table.dat th { font-weight: 700; text-align: center; } .ec table.dat td.c { text-align: center; width: 88pt; } .ec table.dat td.r { text-align: right; width: 88pt; }
.ec table.dat td:first-child { font-weight: 700; width: 186pt; }
.ec .dat-v { display: flex; gap: 20pt; margin: 4pt 0 2pt 34pt; } .ec .dat-v span { white-space: nowrap; }
.hj.ec + .dev, .ec + .dev { margin-top: 10mm; border-top: 1.2pt dashed #94a3b8; padding-top: 7mm; }
.dev .formula { font-family: Mano; color: #1d4ed8; font-size: 14pt; margin: 2pt 0; }
.dev table.tm td.n, .dev table.tm th.n { text-align: right; }
.dev .graf { display: flex; gap: 6pt; justify-content: center; }
"""


def manol(*ls, cls=''): return f'<div class="mano {cls}">' + '<br>'.join(ls) + '</div>'
def circ(t): return f'<span class="circ">{t}</span>'
def mi(t): return f'<span class="mi">{t}</span>'
def pts(t): return f'<span class="pts">{t}</span>'


def opciones(items, correcta=None, cls=''):
    """items: [(letra, texto)]; la correcta va con la letra encerrada"""
    h = ''.join(f'<span>{circ(f"<b>{l})</b>") if l == correcta else f"<b>{l})</b>"} {t}</span>' for l, t in items)
    return f'<div class="ops {cls}">{h}</div>'


def grilla(filas):
    """filas: [[(rotulo, respuesta)]] → la grilla de la cátedra, con la respuesta escrita a mano"""
    h = '<table class="grilla">'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{r}{mi(v) if v else ""}</td>' for r, v in f) + '</tr>'
    return h + '</table>'


# ═════════════════════════ 2º parcial: economía de la empresa («Tercer Parcial», 2010) ═════════════════════════
INV, AHORRO, VIDA, K = 5370, 3000, 3, .20
MP_A, MOD_A, MOD_B, GG, PT_A, QV_A, PV_A = 20000, 10000, 10000, 200000, 10000, 9000, 15
K_CAP, PV_C, N_MESES, GE, PT_C = 137500, 6, 3.75, 625000, 125000


def van(tasa): return -INV + sum(AHORRO / (1 + tasa) ** t for t in range(1, VIDA + 1))


def tir():
    lo, hi = .0001, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if van(m) > 0 else (lo, m)
    return lo


def costos():
    coef = GG / (MOD_A + MOD_B)                 # coeficiente $MOD: $ de gastos generales por cada $ de MOD
    gg_a = coef * MOD_A
    ggf, ggv = gg_a * .40, gg_a * .60
    ct_abs = MP_A + MOD_A + gg_a
    cv, cf = MP_A + ggv, MOD_A + ggf
    return dict(coef=coef, gg_a=gg_a, ggf=ggf, ggv=ggv, ct=ct_abs, cu=ct_abs / PT_A, cv=cv, cvu=cv / PT_A, cf=cf, cfu=cf / PT_A)


def capital():
    cfu = GE / PT_C
    n = 12 / N_MESES
    g = GE / n
    b = PV_C - cfu
    B = b * PT_C
    r = B / (K_CAP + g)
    u_giro = B / n
    return dict(cfu=cfu, N=n, G=g, b=b, B=B, R=r, u_giro=u_giro, ret_giro=g + u_giro, ret_anual=(g + u_giro) * n)


def emp_hoja():
    trc = (AHORRO - INV / VIDA) / INV
    c, k = costos(), capital()
    ventas = QV_A * PV_A
    res_abs, res_dir = ventas - QV_A * c['cu'], ventas - QV_A * c['cvu'] - c['cf']
    pe = c['cf'] / (PV_A - c['cvu'])
    h = ('<div class="hj ec"><div class="cab1"><div>UNIVERSIDAD TECNOLÓGICA NACIONAL &nbsp; - &nbsp; FACULTAD CÓRDOBA &nbsp; - &nbsp; <u>ECONOMÍA</u></div>'
         '<div class="cf"><span>Fecha: ...../...../10</span><span style="margin-left:96pt">Tercer Parcial</span></div>'
         '<div class="cf"><span>Curso: ........</span><span>Apellido y Nombre: .......................................................</span><span>Legajo: ...........</span></div></div>')
    # 1
    h += (f'<div class="q"><b>1) a)</b> Un gerente está considerando comprar una máquina nueva especializada la cual espera que tenga una vida útil de 3 años, '
          f'un valor de salvamento de cero y que ahorre $ 3.000 anuales en gastos de operaciones. &nbsp;La máquina cuesta $ 5.370.{pts("2,50")}</div>'
          f'<div class="in">{mk("Determine si recomendaría o no la compra")} de ese bien de capital utilizando los siguientes métodos de evaluación. (Suponga <b>k = 20%</b>):</div>'
          '<div class="in2"><b>a.1) Tasa de Rendimiento Contable</b></div>'
          + manol(f'TRC = (ahorro anual − depreciación) / inversión = (3.000 − 5.370/3) / 5.370 = {entero(AHORRO - INV / VIDA)} / 5.370 = <b>{num(trc * 100)} %</b>',
                  f'{num(trc * 100)} % &gt; k = 20 % → <u>se recomienda</u>: cada $ invertido deja {num(trc * 100)} centavos por año.', cls='in3')
          + '<div class="in2"><b>a.2) Valor Actual Neto</b></div>'
          + manol(f'VAN = −5.370 + 3.000/1,2 + 3.000/1,2² + 3.000/1,2³ = <b>{num(van(K))}</b> &gt; 0 → <u>se recomienda</u>:',
                  f'recupera la inversión, gana el 20 % y además deja ${num(van(K))} de hoy.', cls='in3')
          + '<div class="in2"><b>a.3)</b> Verifique si la <b>Tasa Interna de Retorno</b> es del 25%</div>'
          + manol(f'VAN al 25 % = {num(van(.25))} ≠ 0 → la TIR <u>no</u> es 25 %: es mayor, ≈ <b>{num(tir() * 100, 1)} %</b> (la tasa que hace VAN = 0).',
                  f'TIR ≈ {num(tir() * 100, 1)} % &gt; k = 20 % → <u>se recomienda</u>.' + ATRAS, cls='in3')
          + f'<div class="in" style="margin-left:30pt">{mk("<b>Aclare</b> el significado")} del resultado obtenido en cada caso y <b>justifique su respuesta</b></div>'
          + manol('Los tres métodos dicen lo mismo: la máquina rinde más que el 20 % que se le exige → conviene comprarla.')
          + f'<div class="q" style="margin-left:16pt"><b>b) Factibilidad Comercial</b> y <b>Viabilidad Técnica</b>: {mk("defina")} cada una y '
          f'{mk("especifique en qué sub-etapa")} del Proyecto Definitivo se determinan las mismas.</div>'
          + manol('<u>Factibilidad comercial</u>: que hay mercado: alguien compra el producto, en la cantidad y al precio previstos → '
                  '<b>sub-etapa I, Estudio de Mercado</b> (consumidores, competidores, proveedores).',
                  '<u>Viabilidad técnica</u>: que se puede producir con la tecnología, los insumos y los procesos disponibles, a un costo razonable → '
                  '<b>sub-etapa IV, Ingeniería del Proyecto</b> (el capital fijo: máquinas, instalaciones, proceso).'))
    # 2
    h += (f'<div class="q"><b>2)</b> Con el siguiente esquema de producción de los bienes “<b>A</b>” y “<b>B</b>”:{pts("4,50")}</div>'
          '<table class="dat"><tr><th>Concepto</th><th>Bien “A”</th><th>Bien “B”</th><th>Totales</th></tr>'
          '<tr><td>Materia Prima</td><td class="c"><b>$ 20.000</b></td><td class="c"><b>$ 80.000</b></td><td></td></tr>'
          '<tr><td>Mano de Obra Directa</td><td class="c"><b>$ 10.000</b></td><td class="c"><b>$ 10.000</b></td><td></td></tr>'
          '<tr><td>Gastos Generales (Costos Ind.)</td><td></td><td></td><td class="c"><b>$ 200.000</b></td></tr>'
          '<tr><td>Cantidad Producida (PT)</td><td class="c"><b>10.000 u</b></td><td class="c"><b>60.750 u</b></td><td></td></tr>'
          '<tr><td>Cantidad Vendida</td><td class="c"><b>9.000 u</b></td><td class="c"><b>60.000 u</b></td><td></td></tr>'
          '<tr><td>Precio de Venta</td><td class="r"><b>$ 15</b></td><td class="r"><b>$ 4</b></td><td></td></tr></table>'
          f'<div class="in" style="margin-left:16pt"><b>a)</b> {mk("Calcular los <b>Costos Totales (CT)</b> y <b>Costos Unitarios (cu)</b>")} para el bien “A” por los dos sistemas. '
          'Considerar que <b>Materia Prima son costos variables</b>; <b>Mano de Obra Directa costos fijos</b> y que de los <b>Gastos Generales el 40% son fijos y el 60% son variables</b>.<br>'
          'Para el Costeo por Absorción utilizar el <b>coeficiente $MOD</b>.</div>'
          + manol(f'Coef. $MOD = GG / MOD total = 200.000 / 20.000 = {entero(c["coef"])} → GG de A = {entero(c["coef"])} × 10.000 = <b>{entero(c["gg_a"])}</b> '
                  f'({entero(c["ggf"])} fijos + {entero(c["ggv"])} variables)',
                  f'<u>Absorción</u>: CT = 20.000 + 10.000 + {entero(c["gg_a"])} = <b>{entero(c["ct"])}</b> → cu = {entero(c["ct"])} / 10.000 = <b>$ {entero(c["cu"])}</b>',
                  f'<u>Directo</u>: CV = 20.000 + {entero(c["ggv"])} = {entero(c["cv"])} → CVu = <b>$ {entero(c["cvu"])}</b>; CF = 10.000 + {entero(c["ggf"])} = <b>{entero(c["cf"])}</b>',
                  f'CT = {entero(c["cv"])} + {entero(c["cf"])} = <b>{entero(c["cv"] + c["cf"])}</b>; al producto solo va el variable: cu = $ {entero(c["cvu"])}')
          + f'<div class="in" style="margin-left:16pt"><b>b)</b> {mk("Determinar el resultado del ejercicio")} (<b>Cuadro de Resultados</b>) y el valor del <b>Stock Final</b> para el bien “A” por ambos sistemas.</div>'
          + manol(f'Ventas = 9.000 × 15 = {entero(ventas)}',
                  f'<u>Absorción</u>: resultado = {entero(ventas)} − 9.000 × {entero(c["cu"])} = <b>$ {entero(res_abs)}</b>; stock = 1.000 u × {entero(c["cu"])} = <b>$ {entero((PT_A - QV_A) * c["cu"])}</b>',
                  f'<u>Directo</u>: resultado = {entero(ventas)} − 9.000 × {entero(c["cvu"])} − {entero(c["cf"])} = <b>$ {entero(res_dir)}</b>; stock = 1.000 u × {entero(c["cvu"])} = <b>$ {entero((PT_A - QV_A) * c["cvu"])}</b>' + ATRAS)
          + f'<div class="in" style="margin-left:16pt"><b>c)</b> {mk("Establecer el <b>Punto de Equilibrio</b>")} para el bien “<b>A</b>” según el Costeo Directo, <b>aclarando el significado del mismo.</b></div>'
          + manol(f'PE = CF / (Pv − CVu) = {entero(c["cf"])} / (15 − {entero(c["cvu"])}) = <b>{num(pe)} u ≈ {entero(pe + .5)} u</b> &nbsp;(= $ {num(pe * PV_A)} de ventas)',
                  'Vendiendo esa cantidad los ingresos igualan a los costos totales: no gana ni pierde. Con cada unidad más, gana $ 7 (la contribución marginal).')
          + f'<div class="in" style="margin-left:16pt"><b>d)</b> {mk("Grafique")} (sin utilizar numeración) los <b>Costos</b> y los <b>Ingresos Totales</b> por los dos métodos de costeo utilizados.</div>'
          + manol('Directo: CF horizontal, CT = CF + CV, IT desde el origen; se cortan en el PE. Absorción: CT e IT salen del origen.' + ATRAS)
          + f'<div class="in" style="margin-left:16pt"><b>e)</b> {mk("Explique por lo menos cuatro diferencias")} existentes entre los métodos utilizados.</div>'
          + manol('1. Absorción: los costos fijos van al producto (y quedan en el stock); directo: son gasto del período.',
                  f'2. Costo unitario: absorción = CT/PT ($ {entero(c["cu"])}); directo = CV/PT ($ {entero(c["cvu"])}).',
                  '3. Resultado: por absorción depende de lo que se produce; por directo, solo de lo que se vende.',
                  f'4. Si se produce más de lo que se vende, el stock y el resultado son mayores por absorción (diferencia $ {entero(res_abs - res_dir)} = 1.000 u × CFu $ {entero(c["cfu"])}).',
                  '5. El directo muestra la contribución marginal y sirve para decidir (uso interno); absorción es el que pide la ley para los balances (uso externo).'))
    # 3
    h += (f'<div class="q"><b>3) a)</b> CAPITAL DE LA EMPRESA: Con los siguientes datos ({mk("explique el significado del resultado obtenido")}){pts("3,00")}</div>'
          '<div style="clear:both"></div><div class="dat-v" style="margin-left:26pt"><span><b>K =</b> $ 137.500</span><span><b>Precio de Venta =</b> $ 6,00</span><span><b>n =</b> 3,75 meses</span>'
          '<span><b>GE =</b> $ 625.000</span><span><b>PT =</b> 125.000 unid.</span></div>'
          f'<div class="in">{mk("Calcular")}: <b>a.1)</b> CFu &nbsp; <b>a.2)</b> N &nbsp; <b>a.3)</b> G &nbsp; <b>a.4)</b> B &nbsp;y b &nbsp; <b>a.5)</b> Rentabilidad &nbsp; <b>a.6)</b> Retorno del Capital</div>'
          + manol(f'a.1) CFu = GE / PT = 625.000 / 125.000 = <b>$ {entero(k["cfu"])}</b>: lo que cuesta fabricar cada unidad.',
                  f'a.2) N = T / n = 12 / 3,75 = <b>{num(k["N"], 1)}</b> giros por año: el circulante se usa y vuelve {num(k["N"], 1)} veces.',
                  f'a.3) G = GE / N = 625.000 / {num(k["N"], 1)} = <b>$ {num(k["G"])}</b>: el capital circulante que hay que tener invertido en cada giro.',
                  f'a.4) b = Pv − CFu = 6 − {entero(k["cfu"])} = <b>$ {entero(k["b"])}</b> por unidad; B = b × PT = <b>$ {entero(k["B"])}</b> al año.',
                  f'a.5) R = B / (K + G) = {entero(k["B"])} / {num(K_CAP + k["G"])} = <b>{num(k["R"] * 100)} %</b>: cada $ 100 invertidos (fijo + circulante) dejan $ {num(k["R"] * 100)} por año.',
                  f'a.6) Retorno = G\' + U + R = {num(k["G"])} + {num(k["u_giro"])} + 0 = <b>$ {num(k["ret_giro"])}</b> por giro '
                  f'(× {num(k["N"], 1)} = $ {entero(k["ret_anual"])} al año = las ventas).')
          + f'<div class="in" style="margin-left:16pt"><b>b)</b> ¿A qué denominamos <b>G\'</b>? ({mk("Justifique su elección")}):</div>'
          + opciones([('b.1', 'Es la parte del G que no se cobra.'), ('b.2', 'Es la parte del G que retorna a la empresa.'), ('b.3', 'Es el capital fijo.'),
                      ('b.4', 'Es la parte del G que representa las ventas de la empresa.'), ('b.5', 'Ninguna de las anteriores.')], 'b.2', 'col')
          + manol('G\' es el circulante gastado en el acto de producción que vuelve a la empresa cuando se cobran las ventas. '
                  'La parte que queda inmovilizada (stock o ventas sin cobrar) es G\'\'.')
          + f'<div class="in" style="margin-left:12pt"><b>c)</b> ¿Qué se busca obtener con el Capital de la Empresa? &nbsp; &nbsp; &nbsp; (<b>{mk("Justifique su respuesta")}</b>)</div>'
          + opciones([('c.1', 'Mayor utilidad.'), ('c.2', 'Mayor producción.'), ('c.3', 'Mayor trabajo.')], None, 'sb')
          + opciones([('c.4', 'Mayores ventas.'), ('c.5', 'Mayor rentabilidad.')], 'c.5', 'sb')
          + manol('Lo que importa es la utilidad por cada $ invertido (R = U / (K + G)), no la utilidad sola: más utilidad con mucho más capital puede ser peor negocio.'))
    return h + '<div style="height:16pt"></div></div>'


def graf_costeo(tipo):
    """los dos gráficos del punto 2 d, sin números"""
    w, hgt, x0, y0 = 268, 226, 30, 198
    x1 = w - 34
    ln = lambda x1, y1, x2, y2, an=1.8, das='': f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{AZUL}" stroke-width="{an}" stroke-linecap="round" {das}/>'
    tx = lambda x, y, t, tam=17, anc='start': f'<text x="{x:.1f}" y="{y:.1f}" font-family="Mano" font-size="{tam}" fill="{AZUL}" text-anchor="{anc}">{t}</text>'
    s = [ln(x0, y0, w - 8, y0), ln(x0, y0, x0, 10), tx(w - 10, y0 + 18, 'Q', anc='end'), tx(x0 - 6, 20, '$', anc='end')]
    if tipo == 'directo':
        cf, pe_x = 150, x0 + 104
        it_m = (y0 - 50) / (x1 - x0)                    # pendiente del IT
        y_pe = y0 - it_m * (pe_x - x0)
        ct_m = (cf - y_pe) / (pe_x - x0)                # el CT pasa por (x0, CF) y por el PE
        it = lambda x: y0 - it_m * (x - x0)
        ct = lambda x: cf - ct_m * (x - x0)
        xg, xv = pe_x + 66, x1 - 14
        s += [ln(x0, cf, x1, cf, 1.6), tx(x1 + 4, cf + 5, 'CF'),
              ln(x0, cf, x1, ct(x1)), tx(x1 + 4, ct(x1) + 5, 'CT'),
              ln(x0, y0, x1, it(x1)), tx(x1 + 4, it(x1) + 2, 'IT'),
              ln(pe_x, y_pe, pe_x, y0, 1, 'stroke-dasharray="4 4"'), f'<circle cx="{pe_x}" cy="{y_pe:.1f}" r="3.5" fill="{AZUL}"/>',
              tx(pe_x - 8, y_pe - 8, 'PE', anc='end'), tx(pe_x, y0 + 18, 'Q<tspan font-size="12">e</tspan>', anc='middle'),
              tx(xg, (it(xg) + ct(xg)) / 2 + 4, 'ganancia', 12, 'middle').replace('<text ', f'<text transform="rotate(-24 {xg:.1f} {(it(xg) + ct(xg)) / 2:.1f})" '),
              ln(xv, cf - 2, xv, ct(xv) + 3, 1, 'stroke-dasharray="2 3"'), tx(xv - 4, (cf + ct(xv)) / 2 + 5, 'CV', 13, 'end')]
        tit = 'Costeo directo'
    else:
        it_y, ct_y = 36, 92
        it = lambda x: y0 - (y0 - it_y) * (x - x0) / (x1 - x0)
        ct = lambda x: y0 - (y0 - ct_y) * (x - x0) / (x1 - x0)
        xg = x0 + 150
        s += [ln(x0, y0, x1, it_y), tx(x1 + 4, it_y + 4, 'IT'),
              ln(x0, y0, x1, ct_y), tx(x1 + 4, ct_y + 5, 'CT'),
              tx(xg, (it(xg) + ct(xg)) / 2 + 5, 'ganancia', 13, 'middle'),
              tx(x0 + 104, y0 - 16, 'CT = cu · Q &#160; IT = Pv · Q', 13, 'middle')]
        tit = 'Costeo por absorción'
    return (f'<div class="fig"><svg width="{w}" height="{hgt}" viewBox="0 0 {w} {hgt}">' + ''.join(s) + '</svg>'
            f'<div class="formula" style="text-align:center">{tit}</div></div>')


def emp_desarrollo():
    c, k = costos(), capital()
    ventas = QV_A * PV_A
    filas_van = [('0', '−5.370', '1', '−5.370,00')]
    for t in range(1, VIDA + 1):
        f = 1 / (1 + K) ** t
        filas_van.append((str(t), '3.000', num(f, 4), num(AHORRO * f)))
    filas_van.append(('', '', '<b>VAN</b>', f'<b>{num(van(K))}</b>'))
    tasas = [(.20, ''), (.25, ''), (.30, ''), (.31, '')]
    filas_tir = [(f'{int(t * 100)} %', num(van(t)), 'acepta' if van(t) > 0 else 'rechaza') for t, _ in tasas]
    pe = c['cf'] / (PV_A - c['cvu'])
    return [('largo', desarrollo('Tercer parcial (2010) · Economía de la empresa', [
        ('1 a', '2,50', '<div class="formula">a.2) flujos descontados al 20 %</div>'
         + tabla_mano(['Año', 'Flujo', '1 / 1,2<sup>t</sup>', 'Valor actual'], filas_van)
         + '<div class="formula">a.3) VAN con otras tasas</div>' + tabla_mano(['Tasa', 'VAN', ''], filas_tir)
         + mano(f'El VAN baja cuando sube la tasa y pasa por cero entre 31 % y 32 %: TIR ≈ {num(tir() * 100, 1)} %.',
                'Al 25 % el VAN todavía es positivo → la TIR es mayor que 25 %. Como la TIR supera a k (20 %), se acepta.',
                'Depreciación lineal (salvamento 0) = 5.370 / 3 = 1.790 por año → la TRC usa el ahorro menos la depreciación.')),
        ('2 a', '', tabla_mano(['Bien A', 'Absorción', 'Directo'], [
            ('Materia prima (V)', '20.000', '20.000 → variable'),
            ('MOD (F)', '10.000', '10.000 → fijo'),
            (f'GG (coef. {entero(c["coef"])} × MOD)', entero(c['gg_a']), f'{entero(c["ggf"])} fijo + {entero(c["ggv"])} variable'),
            ('<b>CT</b>', f'<b>{entero(c["ct"])}</b>', f'CV {entero(c["cv"])} + CF {entero(c["cf"])} = <b>{entero(c["cv"] + c["cf"])}</b>'),
            ('<b>cu</b> (÷ 10.000 u)', f'<b>$ {entero(c["cu"])}</b>', f'CVu <b>$ {entero(c["cvu"])}</b> · CFu $ {entero(c["cfu"])}'),
        ])),
        ('2 b', '', tabla_mano(['Cuadro de resultados', 'Absorción', 'Directo'], [
            ('Ventas (9.000 × $ 15)', entero(ventas), entero(ventas)),
            ('− Costo de lo vendido', f'9.000 × {entero(c["cu"])} = {entero(QV_A * c["cu"])}', f'9.000 × {entero(c["cvu"])} = {entero(QV_A * c["cvu"])}'),
            ('= Contribución marginal', '—', entero(ventas - QV_A * c['cvu'])),
            ('− Costos fijos del período', '(ya están en el cu)', entero(c['cf'])),
            ('<b>= Resultado</b>', f'<b>{entero(ventas - QV_A * c["cu"])}</b>', f'<b>{entero(ventas - QV_A * c["cvu"] - c["cf"])}</b>'),
            ('Stock final (1.000 u)', f'1.000 × {entero(c["cu"])} = {entero(1000 * c["cu"])}', f'1.000 × {entero(c["cvu"])} = {entero(1000 * c["cvu"])}'),
        ]) + mano(f'La diferencia de resultados ({entero(ventas - QV_A * c["cu"] - (ventas - QV_A * c["cvu"] - c["cf"]))}) es la misma que la del stock: '
                  f'son los $ {entero(c["cfu"])} de costo fijo de cada una de las 1.000 unidades sin vender, que por absorción quedan en el stock.')),
        ('2 c', '', mano(f'Comprobación: IT = {num(pe)} × 15 = {num(pe * PV_A)}; CT = {entero(c["cf"])} + {num(pe)} × {entero(c["cvu"])} = {num(c["cf"] + pe * c["cvu"])} → IT = CT.',
                         'Contribución marginal unitaria = Pv − CVu = 15 − 8 = $ 7: cada unidad aporta $ 7 para pagar los fijos; hacen falta 50.000 / 7 unidades.')),
        ('2 d', '', f'<div class="graf">{graf_costeo("directo")}{graf_costeo("absorcion")}</div>'
         + mano('Directo: hasta el PE el CT está arriba del IT (pérdida); después, abajo (ganancia).',
                'Absorción: el costo fijo se reparte en cada unidad, así que el CT arranca en cero y crece con el cu; el IT crece más rápido (Pv &gt; cu).')),
        ('3 a', '3,00', tabla_mano(['', 'Por giro', 'Por año'], [
            ('G\' (lo invertido que vuelve)', num(k['G']), entero(GE)),
            ('U (utilidad cobrada)', num(k['u_giro']), entero(k['B'])),
            ('R (reservas)', '0', '0'),
            ('<b>Retorno</b>', f'<b>{num(k["ret_giro"])}</b>', f'<b>{entero(k["ret_anual"])}</b> = 125.000 u × $ 6'),
        ]) + mano('No hay datos de reservas (fondo de reposición, reserva legal): R = 0.')),
    ]))]


def emp_paginas(): return [('largo', emp_hoja())] + emp_desarrollo()


# ═════════════════════════ 3º parcial: macroeconomía ═════════════════════════
def r2(x):
    """2 cifras decimales con redondeo (como pide la hoja: 0,675 → 0,68)"""
    return float(Decimal(repr(x)).quantize(Decimal('0.01'), ROUND_HALF_UP))


def multiplicador(bm, depositos, encaje, etapas=6):
    """las etapas de la creación secundaria de dinero (como en la guía de la cátedra) y el multiplicador"""
    c = r2(1 - depositos)                           # parte que el público se queda en efectivo
    m = r2(1 / (c + encaje * depositos))
    filas, ing, tot_e, tot_d = [], bm, 0, 0
    for i in range(1, etapas + 1):
        ef = r2(ing * c); dep = r2(ing - ef); enc = r2(dep * encaje); pre = r2(dep - enc)
        filas.append((str(i), num(ing), num(ef), num(dep), num(enc), num(pre)))
        tot_e += ef; tot_d += dep; ing = pre
    return dict(c=c, m=m, om=r2(bm * m), filas=filas, tot_e=tot_e, tot_d=tot_d)


def dev_multiplicador(bm, depositos, encaje, txt_dep):
    r = multiplicador(bm, depositos, encaje)
    return ('<div class="formula">OM = BM × m &nbsp; con &nbsp; m = 1 / (c + e · d)</div>'
            + mano(f'Depósitos: {txt_dep} = {entero(depositos * 100)} % (d = {num(depositos)}) → efectivo c = 1 − {num(depositos)} = <b>{num(r["c"])}</b>; encaje e = {num(encaje)}',
                   f'm = 1 / ({num(r["c"])} + {num(encaje)} × {num(depositos)}) = 1 / {num(r["c"] + encaje * depositos, 3)} = <b>{num(r["m"])}</b>',
                   f'OM = {entero(bm)} × {num(r["m"])} = <b>{num(r["om"])}</b>')
            + '<div class="formula">Las primeras etapas</div>'
            + tabla_mano(['Etapa', 'Ingresa', 'Efectivo', 'Depósitos', 'Encaje', 'Préstamo'], r['filas'])
            + mano(f'En 6 etapas ya hay {num(r["tot_e"] + r["tot_d"])} (efectivo + depósitos); sigue sumando hasta la OM. '
                   'El banco presta lo que no encaja, y ese préstamo vuelve a entrar al circuito.'))


def cab_2023(fecha, curso):
    return ('<div class="cab1" style="margin-bottom:4pt"><div class="cf" style="justify-content:space-between"><span>U.T.N. – FAC. CORDOBA / ECONOMÍA</span><span>2do Parcial</span>'
            f'<span>CURSO: {mi(curso)}</span><span>FECHA: {mi(fecha)}</span></div>'
            '<div class="cf" style="justify-content:space-between"><span>APELLIDO Y NOMBRE: ...............................................................</span>'
            '<span>LEGAJO Nº: ............</span><span>ESP: ........</span></div></div>')


AVISO_2023 = '<div class="aviso">LAS PREGUNTAS CON OPCIONES <u><i>DEBEN</i></u> SER RESPONDIDAS EN LA GRILLA PRECEDENTE,<br>SIN EXCEPCIONES</div>'


def m23_hoja():
    r6 = multiplicador(75000, .60, .15)
    h = '<div class="hj ec">' + cab_2023('02 / 06 / 2023', '3K6')
    h += grilla([[('1', 'd'), ('2', 'c'), ('3', 'b'), ('4', 'e'), ('5a', 'V'), ('5b', 'F')],
                 [('7a', '2'), ('7b', '3'), ('7c', '1'), ('7d', '3'), ('7e', '1'), ('8', 'e')]]) + AVISO_2023
    h += (f'<div class="q"><b>1.-</b> ¿Cuál es la {mk("principal obligación financiera")} que debe afrontar el Estado cuando obtiene un Superávit Fiscal?</div>'
          + opciones([('a', 'Aumentar los salarios del sector público.'), ('b', 'La inversión pública.'), ('c', 'Constituirlo en reservas.'),
                      ('d', 'Pagar la deuda pública e intereses.'), ('e', 'Subsidiar al sector exportador.')], 'd', 'sb')
          + f'<div class="in" style="margin-left:26pt"><b>JUSTIFIQUE SU RESPUESTA</b>{pts("0,50<br>1,00")}</div>'
          + manol('Lo que pide es una <u>obligación financiera</u>: la deuda pública y sus intereses ya están comprometidos y, si no se pagan, '
                  'la deuda crece. Con superávit (recursos genuinos &gt; gasto) el Estado puede cancelarla sin pedir prestado ni emitir. '
                  'La inversión pública es un buen destino, pero no es una obligación.'))
    h += (f'<div class="q"><b>2.-</b> ¿Cuál de las siguientes circunstancias puede provocar un {mk("aumento de la oferta monetaria")}?:{pts("0,50")}</div>'
          + opciones([('a', 'Venta de títulos públicos por parte del Banco Central.'), ('b', 'Aumento del coeficiente de encajes.')], None, 'sb')
          + opciones([('c', 'Un desplazamiento de las preferencias del público en contra del efectivo y a favor de los depósitos.')], 'c', 'col')
          + opciones([('d', 'Todas las respuestas son correctas.'), ('e', 'Ninguna es correcta.')], None, 'sb')
          + manol('Más depósitos → los bancos prestan más → sube el multiplicador. a) y b) la bajan (el BC retira pesos; los bancos prestan menos).'))
    h += (f'<div class="q"><b>3.-</b> Si hay un saldo de remesas externas negativo, el PNN pm será:{pts("0,50")}</div>'
          + opciones([('a', 'Mayor al PNI cf &nbsp;mas las depreciaciones.'), ('b', 'Menor al PBI pm &nbsp;menos las depreciaciones.'),
                      ('c', 'Mayor al PBN cf más los impuestos indirectos netos.'), ('d', 'Mayor al PNI pm.'), ('e', 'Ninguno anterior.')], 'b', 'sb')
          + manol('PNN pm = PBI pm − depreciaciones + remesas; con remesas &lt; 0 queda por debajo de PBI pm − deprec. (= PNI pm).'))
    h += (f'<div class="q"><b>4.-</b> Los impuestos reciben como contraprestación:{pts("0,50")}</div>'
          + opciones([('a', 'Un servicio.'), ('b', 'Un salario.'), ('c', 'Un bien.'), ('d', 'Una renta.'), ('e', 'Ninguna anterior.')], 'e', 'sb')
          + manol('El impuesto no tiene contraprestación directa (se paga sin recibir nada a cambio); la que tiene un servicio es la tasa.'))
    h += (f'<div class="q"><b>5.-</b> Indique si son Verdaderas ( <b>V</b> ) o Falsas ( <b>F</b> ) las siguientes afirmaciones.{pts("0,50 c/u")}</div>'
          '<div class="in"><b>a)</b> El déficit fiscal resulta de la diferencia entre recursos genuinos y el gasto público de un país.</div>'
          + manol('<b>V</b>: recursos genuinos (impuestos, tasas, contribuciones) − gasto público = saldo fiscal; si es negativo, hay déficit.')
          + '<div class="in"><b>b)</b> El tipo de cambio de paridad técnica, es el determinado por la relación entre la base monetaria y las reservas existentes en el Banco Central.</div>'
          + manol('<b>F</b>: BM / reservas mide cuántos pesos hay por cada dólar de reserva (el respaldo de la moneda), no es un tipo de cambio de mercado. '
                  'La paridad se refiere a los precios: lo que se compra con cada moneda en cada país (poder adquisitivo).')
          + f'<div class="in"><b>JUSTIFIQUE SUS RESPUESTAS</b>{pts("1,00 c/u")}</div>')
    h += (f'<div class="q"><b>6.-</b> Suponiendo una base monetaria original de 75.000, y por costumbres de uso del dinero se deposita el 25 % en cuentas a la vista, '
          'el 12 % en cajas de ahorro y el 23 % en plazos fijos; siendo el promedio de reservas bancarias del 15 %. &nbsp;<b>(Para los cálculos, en todas las etapas, '
          f'emplee 2 cifras decimales con redondeo).</b> Con éstas variables, ¿cuál es el {mk("multiplicador del dinero")}? ¿A cuánto ascendería la {mk("oferta monetaria")}?{pts("1,25")}</div>'
          + manol(f'efectivo c = 1 − 0,60 = {num(r6["c"])} → m = 1 / ({num(r6["c"])} + 0,15 × 0,60) = <b>{num(r6["m"])}</b>',
                  f'OM = 75.000 × {num(r6["m"])} = <b>{num(r6["om"])}</b>' + ATRAS))
    h += (f'<div class="q"><b>7.-</b> Indicar con un número del <b>1</b> al <b>3</b>, según corresponda, a qué Cuenta de la Balanza de Pagos pertenecen cada una de las transacciones que se citan a continuación:</div>'
          f'<div class="ops sb"><b>1- Cuenta Corriente</b><b>2- Cuenta Capital</b><b>3- Cuenta Financiera</b><span>{pts("0,25 c/u")}</span></div>'
          + '<div class="ops sb"><span><b>a)</b> <i>Pago de patentes de invención</i></span><span><b>b)</b> <i>Crédito puente del F.M.I.</i></span><span><b>c)</b> <i>Seguros cobrados en divisas</i></span></div>'
          + '<div class="ops sb"><span><b>d)</b> <i>Inversiones privadas en títulos de EE.UU.</i></span><span><b>e)</b> <i>Fletes pagados en dólares</i></span></div>'
          + manol('a) 2: compra de un activo no producido (patente) · b) 3: préstamo · c) y e) 1: servicios · d) 3: inversión en cartera.'))
    h += (f'<div class="q"><b>8.-</b> El primer agregado monetario está compuesto por:{pts("0,50")}</div>'
          + opciones([('a', 'Efectivo en poder del público más las reservas bancarias.'), ('b', 'El volumen total de dinero en efectivo.')], None, 'sb')
          + opciones([('c', 'El M1 más los depósitos en cuentas de ahorro.'), ('d', 'El M1 más los encajes legales.'), ('e', 'Ninguna anterior.')], 'e', 'sb')
          + manol('M1 = efectivo en poder del público + depósitos a la vista (cuenta corriente). a) es la base monetaria y c) es M2.'))
    h += (f'<div class="q"><b>9.-</b> Si el renminbi ( <b>¥</b> ) representa el 13,15 % del precio del euro ( <b>€</b> ) en el mercado alemán de divisas, con retenciones del 10 %; '
          f'¿cuál es el {mk("tipo de cambio del ¥ con respecto al €")}?<br>{mk("Indique a qué tipo de cambio se refiere")}. &nbsp; <b>(Emplee 2 cifras decimales con redondeo)</b>{pts("1,00")}</div>'
          + manol('Nominal: 1 ¥ = 0,1315 € ≈ 0,13 € &nbsp;(1 € = 7,60 ¥)',
                  'Con retenciones: 0,1315 × (1 − 0,10) = 0,1184 → <b>1 ¥ = 0,12 €</b>: es el <u>tipo de cambio efectivo</u> (de bolsillo), '
                  'lo que cobra de verdad el exportador.' + ATRAS))
    return h + '<div style="height:8pt"></div></div>'


def m23_dev():
    return desarrollo('2do parcial · 02/06/2023 · Macroeconomía', [
        ('6', '1,25', dev_multiplicador(75000, .60, .15, '25 + 12 + 23')),
        ('9', '1,00', mano('El ¥ vale el 13,15 % de un €: 1 ¥ = 13,15 / 100 € = 0,1315 € (nominal, el del mercado de divisas).',
                           'Al revés: 1 € = 1 / 0,1315 = 7,60 ¥.',
                           'La retención es un impuesto a la exportación: el exportador cobra el nominal menos la retención → 0,1315 × 0,90 = 0,11835 ≈ 0,12 €.',
                           'Nominal: precio de una moneda en otra. Efectivo: el nominal con aranceles (importador) o retenciones (exportador). '
                           'Real: compara lo que se compra con cada moneda.')),
    ])


def n23_hoja():
    r2 = multiplicador(45000, .70, .09)
    h = '<div class="hj ec">' + cab_2023('6 / 11 / 2023', '3K4')
    h += grilla([[('1a', 'F'), ('1b', 'V'), ('3', 'b'), ('4', 'c'), ('5', 'a'), ('7', 'a')],
                 [('8a', '3'), ('8b', '1'), ('8c', '1'), ('8d', '1'), ('8e', '3'), ('9', 'b')]]) + AVISO_2023
    h += (f'<div class="q"><b>1.-</b> Indique si son Verdaderas ( <b>V</b> ) o Falsas ( <b>F</b> ) las siguientes afirmaciones.{pts("0,50 c/u")}</div>'
          '<div class="in"><b>a)</b> En el mercado de divisas si la moneda local está sobrevaluada, se favorece el sector exportador.</div>'
          + manol('<b>F</b>: con la moneda local sobrevaluada (dólar barato) el exportador recibe menos pesos por cada dólar y sus productos son caros afuera; '
                  'se favorece el importador.')
          + '<div class="in"><b>b)</b> El PBI cf es la diferencia entre la producción bruta del país y los insumos necesarios para lograrla.</div>'
          + manol('<b>V</b>: producción bruta − insumos (consumo intermedio) = valor agregado, que es lo que cobran los factores (salarios, rentas, intereses, beneficios).')
          + f'<div class="in"><b>JUSTIFIQUE SUS RESPUESTAS</b>{pts("1,00 c/u")}</div>')
    h += (f'<div class="q"><b>2.-</b> Suponiendo una base monetaria original de 45.000, y por costumbres de uso del dinero se deposita el 30 % en cuentas a la vista, '
          'el 24 % en cajas de ahorro y el 16 % en plazos fijos; siendo el promedio de reservas bancarias del 9 %. &nbsp;<b>(Para los cálculos, en todas las etapas, '
          f'emplee 2 cifras decimales con redondeo).</b> Con éstas variables, ¿cuál es el {mk("multiplicador del dinero")}? ¿A cuánto ascendería la {mk("oferta monetaria")}?{pts("1,25")}</div>'
          + manol(f'efectivo c = 1 − 0,70 = {num(r2["c"])} → m = 1 / ({num(r2["c"])} + 0,09 × 0,70) = <b>{num(r2["m"])}</b>',
                  f'OM = 45.000 × {num(r2["m"])} = <b>{num(r2["om"])}</b>' + ATRAS))
    h += (f'<div class="q"><b>3.-</b> Los impuestos directos:{pts("0,50")}</div>'
          + opciones([('a', 'Son regresivos en función de la redistribución del ingreso.'), ('b', 'Gravan bases imponibles.')], 'b', 'sb')
          + opciones([('c', 'Generan la contraprestación de un servicio público.'), ('d', 'b) y c) son correctas.'), ('e', 'Ninguna anterior.')], None, 'sb')
          + manol('Gravan una manifestación directa de capacidad (ganancias, patrimonio). Son progresivos, no regresivos; la contraprestación es de la tasa.'))
    h += (f'<div class="q"><b>4.-</b> La Base Monetaria está compuesta por:{pts("0,50")}</div>'
          + opciones([('a', 'El volumen total de dinero en efectivo que se encuentra en circulación en el mercado.')], None, 'col')
          + opciones([('b', 'El M1 más los encajes legales.'), ('c', 'Efectivo en poder del público más las reservas bancarias.')], 'c', 'sb')
          + opciones([('d', 'Efectivo en poder del público más los depósitos bancarios.'), ('e', 'Ninguna de las anteriores.')], None, 'sb')
          + manol('BM = efectivo + reservas (lo que emitió el BCRA). Efectivo + depósitos es la oferta monetaria.'))
    h += (f'<div class="q"><b>5.-</b> El responsable de la regulación y control de la moneda argentina es:{pts("0,50")}</div>'
          + opciones([('a', 'El Banco Central.'), ('b', 'El Gobierno.'), ('c', 'El F.M.I.'), ('d', 'El Ministerio de Economía.'), ('e', 'Ninguno anterior.')], 'a', 'sb'))
    h += (f'<div class="q"><b>6.-</b> Si el franco suizo ( <b>Fr</b> ) representa el 88,20 % del precio de la libra esterlina ( <b>£</b> ) en el mercado inglés de divisas; '
          f'¿cuál es el {mk("tipo de cambio del Fr con respecto a la £")}?<br>{mk("Indique a qué tipo de cambio se refiere")}. &nbsp; <b>(Emplee 2 cifras decimales con redondeo)</b>{pts("1,00")}</div>'
          + manol('1 Fr = 0,8820 £ → <b>0,88 £ por cada Fr</b> &nbsp;(1 £ = 1 / 0,882 = 1,13 Fr)',
                  'Es el <u>tipo de cambio nominal</u>: el precio de una moneda en otra en el mercado de divisas, sin aranceles ni retenciones.'))
    h += (f'<div class="q"><b>7.-</b> Los saldos positivos de nuestra Balanza Comercial se pueden asignar como mejor destino a:{pts("0,50")}</div>'
          + opciones([('a', 'Pago de intereses y deuda externa.'), ('b', 'Inversión en bienes de capital.'), ('c', 'Financiar el déficit fiscal.')], 'a', 'sb')
          + opciones([('d', 'Aumentar los salarios de los empleados públicos.'), ('e', 'Otorgar subsidios al sector exportador.')], None, 'sb')
          + f'<div class="in"><b>JUSTIFIQUE SU RESPUESTA</b>{pts("1,00")}</div>'
          + manol('Superávit comercial = exportaciones &gt; importaciones: entran divisas. La deuda externa y sus intereses se pagan en divisas, '
                  'y si no se pagan crecen hasta superar ese saldo y cerrar toda posibilidad de pago. Los pesos (salarios, déficit fiscal) no se pagan con divisas.'))
    h += (f'<div class="q"><b>8.-</b> Indicar con un número del <b>1</b> al <b>3</b>, según corresponda, a qué Cuenta de la Balanza de Pagos pertenecen cada una de las transacciones que se citan a continuación:</div>'
          f'<div class="ops sb"><b>1- Cuenta Corriente</b><b>2- Cuenta Capital</b><b>3- Cuenta Financiera</b><span>{pts("0,25 c/u")}</span></div>'
          + '<div class="ops sb"><span><b>a)</b> <i>Créditos del B.I.D.</i></span><span><b>b)</b> <i>Remesas de inmigrantes</i></span><span><b>c)</b> <i>Gastos diplomáticos</i></span></div>'
          + '<div class="ops sb"><span><b>d)</b> <i>Exportación de maquinarias agrícolas</i></span><span><b>e)</b> <i>Amortización de créditos de Bancos Privados</i></span></div>'
          + manol('b) 1: las remesas son transferencias corrientes (ingreso secundario), no capital · a) y e) 3: préstamos · c) 1: servicios · d) 1: bienes.'))
    h += (f'<div class="q"><b>9.-</b> Si hay un saldo de impuestos indirectos netos positivo, el PBI pm será:{pts("0,50")}</div>'
          + opciones([('a', 'Igual al PBN cf menos el saldo de remesas externas.'), ('b', 'Mayor al PNI cf más las depreciaciones.')], 'b', 'sb')
          + opciones([('c', 'Menor al PBI cf.'), ('d', 'Menor al PBI cf más los impuestos indirectos netos.'), ('e', 'Ninguna anterior.')], None, 'sb')
          + manol('PNI cf + depreciaciones = PBI cf, y PBI pm = PBI cf + IIN; con IIN &gt; 0, PBI pm &gt; PBI cf. d) da igual, no menor.'))
    return h + '<div style="height:8pt"></div></div>'


def n23_dev():
    return desarrollo('2do parcial · 06/11/2023 · Macroeconomía', [
        ('2', '1,25', dev_multiplicador(45000, .70, .09, '30 + 24 + 16')),
        ('9', '0,50', tabla_mano(['Agregado', 'Cómo se arma'], [
            ('PBI cf', 'valor agregado interno (salarios + rentas + intereses + beneficios)'),
            ('PBI pm', 'PBI cf + impuestos indirectos netos (IIN)'),
            ('PBN', 'PBI + saldo de remesas externas'),
            ('PNI / PNN', 'PBI / PBN − depreciaciones'),
        ]) + mano('Con IIN &gt; 0: PBI pm = PBI cf + IIN &gt; PBI cf = PNI cf + depreciaciones → b).')),
    ])


def s16_hoja():
    r2 = multiplicador(80000, .80, .18)
    h = ('<div class="hj ec"><div class="cab1" style="margin-bottom:4pt"><div class="cf" style="justify-content:space-between">'
         '<span>U.T.N. – FAC. CORDOBA / CATEDRA DE ECONOMIA</span><span>SEGUNDO PARCIAL</span><span>CURSO ........</span><span>FECHA: ......./......./ 2016</span></div>'
         '<div class="cf" style="justify-content:space-between"><span>APELLIDO Y NOMBRE: ...........................................................................</span>'
         '<span>LEGAJO Nº ...............</span></div></div>')
    h += grilla([[('1a', '1'), ('1b', '3'), ('1c', '1'), ('1d', '3'), ('1e', '3'), ('3', 'e')],
                 [('4', 'a'), ('5', 'e'), ('6', 'e'), ('7', 'c'), ('9a', 'V'), ('9b', 'F')]])
    h += ('<div class="imp"><u>IMPORTANTE</u>: Las preguntas con opciones indicadas <u><i>deben</i></u> ser respondidas en el cuadro anterior,<br>'
          '<u><i>no</i></u> se computarán las respuestas en otro lugar. &nbsp;Respete consignas.</div>')
    h += ('<div class="q"><b>1.-</b> Indicar con un número del <b>1</b> al <b>3</b>, según corresponda, a qué Cuenta de la Balanza de Pagos pertenecen cada una de las actividades y partidas que se citan a continuación:</div>'
          f'<div class="ops sb"><b>1- Cuenta Corriente</b><b>2- Cuenta Capital</b><b>3- Cuenta Financiera</b><span>{pts("0,25 c/u")}</span></div>'
          '<div class="ops sb"><span><b>a)</b> FLETES PAGADOS EN DIVISAS</span><span><b>b)</b> AMORTIZACIONES DE CREDITOS DEL F.M.I.</span><span><b>c)</b> COBRO DE ROYALTIES</span></div>'
          '<div class="ops sb"><span><b>d)</b> DOLARES VENDIDOS POR EL BANCO CENTRAL</span><span><b>e)</b> COMPRA DE &nbsp;ACCIONES DE APPLE</span></div>'
          + manol('a) y c) 1: servicios (el royalty es el pago por usar una patente o marca; comprar la patente sería 2) · '
                  'b) 3: devolución de un préstamo · d) 3: baja de reservas · e) 3: inversión en cartera.'))
    h += (f'<div class="q"><b>2.-</b> Suponiendo una base monetaria original de 80.000, y por costumbres de uso del dinero se deposita el 40 % en cuentas a la vista, '
          'el 15 % en cajas de ahorro y el 25 % en plazos fijos; siendo el promedio de reservas bancarias del 18 % <b>(para cálculos, en todas las etapas, emplee 2 cifras decimales con redondeo)</b>. '
          f'Con éstas variables, ¿cuál es el {mk("multiplicador del dinero")}? ¿A cuánto ascendería la {mk("oferta monetaria")}?{pts("1,25")}</div>'
          + manol(f'efectivo c = 1 − 0,80 = {num(r2["c"])} → m = 1 / ({num(r2["c"])} + 0,18 × 0,80) = <b>{num(r2["m"])}</b>',
                  f'OM = 80.000 × {num(r2["m"])} = <b>{num(r2["om"])}</b>' + ATRAS))
    h += (f'<div class="q"><b>3.-</b> De las siguientes remuneraciones, ¿cuál pertenece al Factor Trabajo?:{pts("0,50")}</div>'
          + opciones([('a', 'Impuestos.'), ('b', 'Interés.'), ('c', 'Renta.'), ('d', 'Beneficio.'), ('e', 'Ninguna de las anteriores.')], 'e', 'sb')
          + manol('Al trabajo le corresponde el salario. Interés → capital; renta → tierra; beneficio → empresario; el impuesto no es remuneración de un factor.'))
    h += (f'<div class="q"><b>4.-</b> Las impuestos directos:{pts("0,50")}</div>'
          + opciones([('a', 'Son progresivos en función de la redistribución del ingreso.'), ('b', 'Son tributos trasladables a precios.')], 'a', 'sb')
          + opciones([('c', 'Generan una contraprestación de un servicio público .'), ('d', 'a) y c) son correctas.'), ('e', 'Ninguna anterior.')], None, 'sb')
          + manol('El que gana o tiene más paga una proporción mayor (escalas de Ganancias, Bienes Personales). Los trasladables a precios son los indirectos (IVA).'))
    h += (f'<div class="q"><b>5.-</b> El superávit fiscal &nbsp;de un país se puede asignar como mejor destino a:{pts("0,50")}</div>'
          + opciones([('a', 'Otorgar subsidios al sector exportador.'), ('b', 'Aumentar los salarios de los empleados públicos.')], None, 'sb')
          + opciones([('c', 'Constituirlo en reservas.'), ('d', 'Pago de intereses y deuda externa privada.'), ('e', 'Inversión en infraestructura.')], 'e', 'sb')
          + f'<div class="in"><b>JUSTIFIQUE SU RESPUESTA</b>{pts("1,00")}</div>'
          + manol('El Estado no tiene fines de lucro: el superávit vuelve a la sociedad como inversión pública (infraestructura, salud, educación), que además genera empleo y crecimiento. '
                  'La deuda externa <u>privada</u> la pagan las empresas, no el Estado; los subsidios y salarios son gasto corriente.'))
    h += (f'<div class="q"><b>6.-</b> La Oferta Monetaria está compuesta por:{pts("0,50")}</div>'
          + opciones([('a', 'El volumen total de dinero en efectivo que se encuentra en circulación en el mercado.')], None, 'col')
          + opciones([('b', 'Efectivo en poder del público más los agregados monetarios.'), ('c', 'El M2 más los encajes legales.')], None, 'sb')
          + opciones([('d', 'Efectivo en poder del público más las reservas bancarias.'), ('e', 'Ninguna de las anteriores.')], 'e', 'sb')
          + manol('OM = efectivo en poder del público + depósitos en los bancos. d) es la base monetaria; b) cuenta dos veces el efectivo (ya está en los agregados).'))
    h += (f'<div class="q"><b>7.-</b> &nbsp;Si hay un saldo de remesas externas positivo, con impuestos indirectos netos negativos el PBI pm será:{pts("0,50")}</div>'
          + opciones([('a', 'Mayor al PNI pm más las depreciaciones.'), ('b', 'Menor al PNI cf más los impuestos indirectos netos.')], None, 'sb')
          + opciones([('c', 'Menor al PBI pm menos los impuestos indirectos netos.'), ('d', 'Mayor al PBN pm.'), ('e', 'Ninguna anterior.')], 'c', 'sb')
          + manol('Con IIN &lt; 0, restar los IIN es sumar: PBI pm − IIN &gt; PBI pm. a) da igual; b) PNI cf + IIN = PNI pm, que es menor; d) PBN pm es mayor (remesas &gt; 0).'))
    h += (f'<div class="q"><b>8.-</b> Si el peso uruguayo ( <b>$u</b> ) representa el 3,52 % del poder adquisitivo del dólar estadounidense ( <b>us$</b> ), ¿cuál &nbsp;es el {mk("tipo de cambio del $u con respecto al us$")}?<br>'
          f'<i>{mk("Indique a qué tipo de cambio se refiere")}.</i> &nbsp; <b><i>(Emplee 2 cifras decimales con redondeo)</i></b>{pts("1,00")}</div>'
          + manol('1 $u compra lo mismo que 0,0352 us$ → <b>0,04 us$ por cada $u</b> &nbsp;(1 us$ = 1 / 0,0352 = <b>28,41 $u</b>)',
                  'Es el <u>tipo de cambio real</u>: compara el poder adquisitivo (lo que se compra con cada moneda), no el precio en el mercado de divisas.'))
    h += (f'<div class="q"><b>9.-</b> Indique si son Verdaderas ( <b>V</b> ) o Falsas ( <b>F</b> ) las siguientes afirmaciones.{pts("0,50 c/u")}</div>'
          '<div class="in"><b>a)</b> El YNNcf &nbsp;resulta de la sumatoria de las remuneraciones a los factores productivos nacionales en un período.</div>'
          + manol('<b>V</b>: el ingreso nacional neto a costo de factores es lo que cobran los factores nacionales: salarios + rentas + intereses + beneficios.')
          + '<div class="in"><b>b)</b> Si el PBI a precios nominales &nbsp;de un país es de &nbsp;$ 10.000 &nbsp;en el año 1 &nbsp;y de &nbsp;$ 12.000 en el &nbsp;año 2, &nbsp;podemos afirmar que hubo crecimiento económico .</div>'
          + manol('<b>F</b>: el nominal sube también por inflación. El crecimiento se ve en el PBI real (a precios constantes): si los precios subieron 20 % o más, no creció.')
          + f'<div class="in"><b>JUSTIFIQUE SUS RESPUESTAS</b>{pts("1,00 c/u")}</div>')
    return h + '<div style="height:8pt"></div></div>'


def s16_dev():
    return desarrollo('Segundo parcial · 2016 · Macroeconomía', [
        ('2', '1,25', dev_multiplicador(80000, .80, .18, '40 + 15 + 25')),
        ('8', '1,00', mano('3,52 % del poder adquisitivo del us$: con 1 $u se compra lo que con 0,0352 us$.',
                           '1 / 0,0352 = 28,409 → 28,41 $u por us$; 0,0352 → 0,04 us$ por $u (con 2 decimales).',
                           'Habla de poder adquisitivo (precios de los bienes en cada país) → tipo de cambio real. Si dijera «del precio del us$ en el mercado de divisas», sería el nominal.')),
    ])


def macro_paginas():
    return [('largo', m23_hoja() + m23_dev()), ('largo', n23_hoja() + n23_dev()), ('largo', s16_hoja() + s16_dev())]


# ═════════════════════════ 1º parcial: microeconomía, aula virtual 2021 ═════════════════════════
A.CSS += """
.av { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.45; color: #1d2125; }
.av .miga { font-size: 8.6pt; color: #0f6cbf; margin: 0 0 6pt; } .av .miga span { color: #1d2125; }
.av h1 { font-size: 15pt; font-weight: 600; margin: 0 0 10pt; }
.av .que { display: grid; grid-template-columns: 74pt 1fr; gap: 8pt; margin: 0 0 10pt; break-inside: avoid; }
.av .info { border: .8pt solid #dee2e6; border-radius: 3pt; padding: 4pt 6pt; font-size: 7.2pt; background: #f8f9fa; align-self: start; }
.av .info b { font-size: 11pt; } .av .info div { margin-top: 3pt; }
.av .cont { background: #e7f3f5; border-radius: 3pt; padding: 7pt 10pt; }
.av .cont p { margin: 0 0 5pt; }
.av .resp { display: flex; align-items: center; gap: 8pt; margin-top: 4pt; }
.av .caja { flex: 1; min-height: 22pt; border: .8pt solid #8f959e; border-radius: 3pt; background: #fff; padding: 2pt 8pt; }
.av .caja .mano { margin: 0; font-family: Mano; color: #1d4ed8; font-size: 14pt; line-height: 1.08; font-weight: 500; }
.av .opc div { display: grid; grid-template-columns: 16pt 16pt 1fr; align-items: start; margin: 2pt 0; }
.av .radio { width: 9pt; height: 9pt; border: .8pt solid #6a737b; border-radius: 50%; margin-top: 2.5pt; position: relative; background: #fff; }
.av .radio.si::after { content: ''; position: absolute; left: 1.6pt; top: 1.6pt; width: 5.8pt; height: 5.8pt; border-radius: 50%; background: #1d4ed8; }
.av .selec { font-size: 8.8pt; margin-bottom: 3pt; }
.av .por { font-family: Mano; color: #1d4ed8; font-size: 13pt; line-height: 1.08; margin: 4pt 0 0 2pt; }
"""

P21_ESCRIBIR = {
    1: ('Defina utilidad marginal &nbsp;¿con qué ley económica se relaciona?',
        'Es la satisfacción extra que da consumir una unidad más de un bien. Se relaciona con la ley de la utilidad marginal decreciente: '
        'cada unidad adicional satisface menos que la anterior (la utilidad total crece cada vez menos, llega a un máximo y después baja).'),
    2: ('En una economía en la que solo se producen dos bienes, ¿cómo definiría el COSTO DE OPORTUNIDAD?',
        'Es lo que se deja de producir de un bien para producir una unidad más del otro, porque los recursos son escasos. '
        'En la frontera de posibilidades de producción se ve como la pendiente: moverse sobre la curva obliga a resignar unidades del otro bien.'),
    3: ('¿Qué es un mercado?, ¿cuántas diferentes cantidades conoce?',
        'Es el lugar, físico o no, donde se encuentran compradores (demanda) y vendedores (oferta) de un bien, y de ese encuentro sale un precio y una cantidad de equilibrio. '
        'Hay tantos mercados como bienes; se estudian dos: el de bienes y servicios (las familias compran, las empresas venden) y el de factores (al revés).'),
    4: ('Defina DEMANDA de un bien o servicio',
        'Es la cantidad de un bien que los consumidores quieren y pueden comprar a cada precio, en un lugar y un período dados (todo lo demás constante). '
        'A mayor precio, menor cantidad demandada.'),
    24: ('Defina necesidad', 'Es la sensación de carencia de algo, unida al deseo de satisfacerla. Son ilimitadas, se sienten distinto según la persona, '
                             'cambian con el tiempo y la misma necesidad se puede satisfacer de varias maneras.'),
    25: ('Defina productividad', 'Es la relación entre lo que se produce y los recursos que se usan: producto / factor (por ej., unidades por hora de trabajo). '
                                 'Más productividad = más producción con los mismos recursos.'),
    26: ('¿De cuántos sectores se compone la estructura económica de un país y que representa cada uno?',
         'De tres: <u>primario</u>, obtiene recursos de la naturaleza (agro, minería, pesca); <u>secundario</u>, transforma la materia prima en productos (industria, construcción); '
         '<u>terciario</u>, presta servicios (comercio, transporte, educación, salud).'),
}

P21_OPCIONES = {
    5: ('Todo sistema económico debe tratar de dar respuesta, entre otras, a una de las siguientes cuestiones:',
        ['Quiénes deben producir los bienes y servicios', 'Cómo deben producirse estos', 'Cuándo deben producirse', 'En qué lugar deben producirse', 'Ninguna de las anteriores'], 1,
        'las tres preguntas: qué y cuánto, cómo, para quién'),
    6: ('La Constitución de un MONOPSOMIO, actúa sobre la demanda de los productos como:',
        ['Una limitación de hecho', 'No actúa como limitación', 'Una limitación de derecho', 'Ninguna de las anteriores'], 0,
        'monopolio, monopsonio, oligopolio: de hecho. De derecho = las que impone el Estado (precios máximos, aranceles)'),
    7: ('La definición de Economía, se refiere a:',
        ['Recursos ilimitados, para satisfacer necesidades ilimitadas', 'Recursos limitados para satisfacer necesidades limitadas',
         'Recursos limitados para satisfacer necesidades ilimitadas', 'Ninguna de las anteriores'], 2, 'la escasez: recursos escasos, necesidades infinitas'),
    8: ('Un ejemplo de problema macroeconómico es el análisis de:',
        ['Las preferencias de los consumidores', 'La fijación de los precios de los servicios públicos', 'Los determinantes del consumo global',
         'Los determinantes del desempleo en la industria automotriz'], 2, 'macro = agregados de todo el país; lo demás es un mercado o un sector (micro)'),
    9: ('Las familias cumplen su función económica:',
        ['Exclusivamente como demandantes de bienes y servicios', 'Exclusivamente como oferentes de factores de la producción',
         'Por una parte como oferentes de factores productivos y por otra como demandantes de bienes y servicios',
         'Por una parte como demandantes de factores productivos y por otra como oferentes de bienes y servicios'], 2, 'flujo circular: venden factores, compran bienes'),
    10: ('¿Cuál de las siguientes remuneraciones NO pertenece a un factor de la producción?', ['Salario', 'Impuestos', 'Intereses', 'Renta'], 1,
         'salario → trabajo, interés → capital, renta → tierra'),
    11: ('Siendo que la elasticidad-ingreso de la demanda de un bien da por resultado un valor NEGATIVO, nos indica que estamos en presencia de:',
         ['Un bien inferior', 'Un bien normal', 'Un bien complementario', 'Un bien sustituto', 'Ninguna de las anteriores'], 0, 'sube el ingreso y se compra menos'),
    12: ('¿Cuál de las siguientes opciones nos determina la condición de maximización del beneficio en una Empresa multiproducto?',
         ['Costo marginal = Costo medio', 'Ingreso marginal = Costo medio', 'Ingreso marginal = Costo marginal', 'Ingreso marginal = Costo Total', 'Ninguna de las anteriores'], 2,
         'produce hasta que la última unidad deja lo mismo que cuesta'),
    13: ('¿Cuál de las siguientes NO es una característica de las necesidades?',
         ['Se satisfacen con un número determinado de bienes', 'Se sienten al mismo tiempo', 'Siempre aparecen nuevas', 'La existencia de unas origina otras',
          'Pasado un tiempo, vuelven', 'Ninguna de las anteriores'], 0, 'la misma necesidad se satisface de muchas maneras'),
    14: ('En la curva isocuanta, cuando la recta isocosto corta a la curva isocuanta que necesitamos, nos indica que:',
         ['Podemos utilizar cualquiera de los dos puntos de corte, ya que con cualquiera de los dos produzco lo que necesito',
          'Tenemos que invertir más, ya que con esa inversión no nos alcanza para esa producción',
          'Tenemos que invertir menos, ya que con esa plata nos pasamos de la cantidad de producción necesaria',
          'Esa recta no es la que corresponde, por lo tanto no podemos producir esa cantidad', 'Ninguna de las anteriores'], 2,
         'el óptimo es donde la isocosto es tangente; si corta, hay una más baja que también llega'),
    15: ('Cuando hablamos de RECURSOS, nos referimos a',
         ['Conjunto de bienes y servicios que se utilizan para producir y se dividen en 3: Primarios, Humanos e Instrumentales',
          'Conjunto de elementos heterogéneos que se utilizan para producir bienes y servicios y se dividen en cuatro: Capital, Tierra, Trabajo y Empresario',
          'Conjunto de elementos heterogéneos que se utilizan para producir bienes y servicios y se dividen en tres: Primarios, Humanos e instrumentales',
          'Conjunto de elementos heterogéneos que se utilizan para producir bienes y servicios y se dividen en tres: Primarios, Secundario y terciario'], 2,
         'los cuatro de b) son los factores (recursos ya en uso)'),
    16: ('Un exceso de demanda se produce cuando:',
         ['Un integrante del mercado decide bajar el precio del producto por debajo del precio de equilibrio y los demandantes pagan por encima del precio de equilibrio, volviendo el precio solo al punto de equilibrio',
          'Un integrante del mercado decide subir el precio del producto por encima del precio de equilibrio y los demandantes pagan por encima del precio de equilibrio, volviendo el precio solo al punto de equilibrio',
          'Un integrante del mercado decide bajar el precio del producto por debajo del precio de equilibrio y los oferentes bajan el precio por debajo del precio de equilibrio, volviendo el precio solo al punto de equilibrio',
          'La 1 y la 2 son correctas', 'Ninguna de las anteriores'], 0, 'precio bajo el equilibrio → falta producto → los compradores ofrecen más'),
    17: ('En la curva de posibilidad de producción:',
         ['Los únicos puntos posibles de producción son los que están por encima de la curva, mientras que los de abajo de la misma son ineficientes que no convienen',
          'Los únicos puntos posibles son los que están por debajo de la curva, mientras que los que están sobre la curva y por encima son inalcanzables',
          'Los únicos puntos posibles de producción son los que están por debajo de la curva mientras que los que están sobre la curva son eficientes y los que están por encima son inalcanzables',
          'Los únicos puntos posibles de la producción son los están sobre la curva, ya que son eficientes mientras que los que están por debajo no convienen por ser ineficientes y los de encima son inalcanzables'], 3,
         'sobre la curva: eficiente; abajo: recursos ociosos; arriba: inalcanzable'),
    18: ('La relación entre COSTO MARGINAL y COSTO MEDIO es:',
         ['Cuando el COSTO MEDIO está por encima del COSTO MARGINAL éste asciende y cuando está por debajo, éste desciende, donde se cortan tenemos costo medio mínimo',
          'Cuando el COSTO MARGINAL está por debajo del COSTO MEDIO, éste desciende y cuando está por encima éste asciende, donde se cortan tenemos costo medio mínimo',
          'Cuando el COSTO MARGINAL está por encima del COSTO MEDIO éste desciende y cuando está por debajo, éste asciende, donde se cortan tenemos costo medio mínimo',
          'No existe relación entre ambos'], 1, 'el CMg corta al CMe en su mínimo'),
    19: ('El concepto de EMPRESA se refiere a:',
         ['Todas aquellas que se dedican a producir el mismo bien o servicio', 'Lugar físico donde se lleva a cabo la producción', 'Organización sujeta a la misma administración',
          'Donde tenemos todos los factores de la producción trabajando', 'Espacio físico donde se encuentra el capital de la empresa'], 2, 'a) industria · b) planta'),
    20: ('La curva de LORENZ, me determina:',
         ['Como se distribuye el ingreso en un país', 'La cantidad de gente que cobra un salario', 'El porcentaje del ingreso que nos saca el Estado', 'La población en el país que genera ingresos'], 0,
         'responde «¿para quién?»'),
    21: ('En el caso que la curva de demanda de mi producto sea inelástica, me conviene',
         ['Disminuir el precio, ya que aumentará mi ingreso', 'Aumentar el precio, ya que aumentará mi ingreso',
          'Da lo mismo subir que bajar el precio, ya que no modificará mi ingreso', 'Disminuir el ingreso'], 1, 'la cantidad cae menos que lo que sube el precio'),
    22: ('El equilibrio de mercado de un artículo se determina por:',
         ['La demanda de ese artículo en el mercado', 'La oferta de ese artículo en el mercado', 'El equilibrio de las fuerzas de oferta y demanda para el artículo',
          'Todas las anteriores', 'Ninguna de las anteriores'], 2, ''),
    23: ('Explique qué pasaría en el mercado de la carne de pollo ante un aumento de la carne vacuna',
         ['Aumenta la oferta, por lo que el precio aumenta y la cantidad disminuye', 'Aumenta la demanda, por lo que el precio baja y la cantidad disminuye',
          'Disminuye la demanda, por lo que el precio disminuye y la cantidad disminuye', 'Disminuye la oferta, por lo que el precio aumenta y la cantidad disminuye',
          'Aumenta la demanda, por lo que el precio aumenta y la cantidad aumenta'], 4, 'son sustitutos: la demanda de pollo se corre a la derecha'),
}


def p21_paginas():
    def info(n, pts='0,50'):
        return f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>'
    bloques = []
    for n in range(1, 27):
        if n in P21_ESCRIBIR:
            q, r = P21_ESCRIBIR[n]
            bloques.append(f'<div class="que">{info(n)}<div class="cont"><p>{q}</p>'
                           f'<div class="resp">Respuesta: <div class="caja"><div class="mano">{r}</div></div></div></div></div>')
        else:
            q, ops, ok, por = P21_OPCIONES[n]
            lista = ''.join(f'<div><span class="radio{" si" if i == ok else ""}"></span>'
                            f'<span>{circ(chr(97 + i) + ".") if i == ok else chr(97 + i) + "."}</span><span>{o}</span></div>' for i, o in enumerate(ops))
            bloques.append(f'<div class="que">{info(n)}<div class="cont"><p>{q}</p><div class="selec">Seleccione una:</div><div class="opc">{lista}</div>'
                           + (f'<div class="por">{por}</div>' if por else '') + '</div></div>')
    pagina = ('<div class="av"><div class="miga">Página Principal / Mis cursos / Economía (2021) / Parciales / <span>1° Parcial</span></div>'
              '<h1>1° Parcial</h1>' + ''.join(bloques) + '</div>')
    return [('largo', pagina)]


EXAMENES = (
    ('p1', 'parcial-2021-aula-virtual-resuelto', 'Economía · 1º parcial 2021, aula virtual: microeconomía (resuelto)', p21_paginas),
    ('p2', 'parcial-2010-economia-de-la-empresa-resuelto', 'Economía · parcial de economía de la empresa (2010): proyecto de inversión, costos y capital (resuelto)', emp_paginas),
    ('p3', 'parciales-macroeconomia-resueltos', 'Economía · parciales de macroeconomía: 02/06/2023, 06/11/2023 y 2016 (resueltos)', macro_paginas),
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
