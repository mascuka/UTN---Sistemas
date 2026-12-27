#!/usr/bin/env python3
"""Probabilidad y Estadística: los parciales en papel, resueltos a mano encima.

Cada examen es una página del alto que haga falta: arriba la hoja pasada en limpio (el encabezado, las consignas y las tablas como
las entregó la cátedra), con lo que entra resuelto a mano en azul debajo de cada ítem, las tablas de frecuencias completadas a mano,
las casillas marcadas con la cruz y el resaltador en lo que pide la consigna; abajo, después de la línea punteada, el desarrollo:
las cuentas, las tablas de probabilidades y los gráficos. Los enunciados salen de fotos con el nombre del alumno: no se publican, acá
van transcriptos. Las probabilidades se calculan con scipy (la normal, con z redondeado a dos decimales, como en las tablas) y se
comprueban al correr el script.

Salida:
  material/probabilidad-y-estadistica/p1/parciales/parcial-2022-resuelto.pdf             1º parcial 2022
  material/probabilidad-y-estadistica/p1/parciales/parcial-2023-resuelto.pdf             1º parcial 2023
  material/probabilidad-y-estadistica/p1/parciales/recuperatorio-resuelto.pdf            recuperatorio del 1º parcial (datos de 2022)
  material/probabilidad-y-estadistica/p1/parciales/modelos-de-parcial-resueltos.pdf      4 modelos más de la cátedra (una página cada uno)
  material/probabilidad-y-estadistica/p1/parciales/parcial-por-filas-resuelto.pdf        1º parcial de otra comisión: Fila 1, Fila 2 y los problemas de otras tres filas
  material/probabilidad-y-estadistica/p2/parciales/parcial-2022-resuelto.pdf             2º parcial 2022
  material/probabilidad-y-estadistica/p2/parciales/modelos-de-parcial-resueltos.pdf      3 modelos del 2º parcial
Desde la raíz: python3 herramientas/quiz/est_parciales.py [parte del nombre, para armar solo ese]   (necesita Chromium, pymupdf y scipy)
"""
import math, os, sys, tempfile
from scipy import stats

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import am2_parciales as P2          # noqa: E402  (fracciones, desarrollo, mano)
import fisica2_parciales as F2      # noqa: E402  (consignas, ítems, encabezado UTN)
import ssl_papel as SP              # noqa: E402
import anotar as A                  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'probabilidad-y-estadistica')
F, desarrollo, dev_mano, ATRAS, AZUL = P2.F, P2.desarrollo, P2.dev_mano, P2.ATRAS, P2.AZUL
mano, c, it = F2.mano, F2.c, F2.it

CSS = F2.CSS + """
.hj.dof { font-family: Carlito, Calibri, sans-serif; font-size: 11.3pt; line-height: 1.32; }
.hj.ver { font-family: 'DejaVu Sans', Verdana, sans-serif; font-size: 9.8pt; line-height: 1.38; }
.hj .tdof { font-weight: 700; margin: 0 0 8pt; font-size: 11.6pt; }
.hj .ejt { font-weight: 700; text-decoration: underline; margin: 8pt 0 3pt; }
.hj .ejt.ital { font-style: italic; }
.hj .txt { margin: 0 0 4pt; }
.hj .lst { margin: 2pt 0 2pt 26pt; padding-left: 16pt; text-indent: -16pt; }
.hj .mi { font-family: Mano; color: #1d4ed8; font-size: 14pt; line-height: 1; margin-left: 4pt; }
.hj table.fq { border-collapse: collapse; margin: 4pt 0 6pt; text-indent: 0; }
.hj table.fq td, .hj table.fq th { border: .7pt solid #000; padding: 0 9pt; text-align: center; font-weight: 400; }
.hj table.fq th { font-weight: 400; }
.hj table.fq.b th { font-weight: 700; }
.hj table.fq td.izq, .hj table.fq th.izq { text-align: left; }
.hj table.fq td.hm, .hj table.fq th.hm { border: none; border-left: .6pt solid #93c5fd; border-bottom: .6pt solid #bfdbfe; font-family: Mano; color: #1d4ed8; font-size: 13.5pt; line-height: 1.05; padding: 0 7pt; }
.hj table.fq td.sin { border: none; }
.hj .cbx { margin: 2pt 0 2pt 20pt; padding-left: 15pt; text-indent: -15pt; }
.hj .cbx2 { display: grid; grid-template-columns: 1fr 1fr; column-gap: 18pt; margin: 2pt 0 2pt 20pt; }
.hj .cbx2 > div { padding-left: 15pt; text-indent: -15pt; margin: 1pt 0; }
.cb { display: inline-block; width: 8.5pt; height: 8.5pt; border: .8pt solid #222; vertical-align: -1pt; margin-right: 5pt; position: relative; text-indent: 0; }
.cb svg { position: absolute; left: -3pt; top: -4pt; width: 15pt; height: 15pt; overflow: visible; }
.hj .figs3 { display: flex; gap: 14pt; align-items: flex-end; flex-wrap: wrap; margin: 4pt 0 6pt 20pt; }
.hj .figs3 > div { display: flex; align-items: flex-end; gap: 4pt; }
.hj .linea { display: inline-block; min-width: 150pt; border-bottom: .7pt solid #000; text-align: center; margin-top: 4pt; }
.hj .formulas { margin-top: 12pt; }
.hj .formulas .ft { font-weight: 700; margin-bottom: 6pt; }
.hj .formulas .fl { display: flex; gap: 26pt; flex-wrap: wrap; align-items: center; margin: 5pt 0 5pt 30pt; font-family: 'Liberation Serif', serif; font-style: italic; font-size: 11.5pt; }
.hj .pie { text-align: center; font-size: 9.6pt; margin-top: 14pt; }
.hj .utnlogo { display: flex; align-items: center; gap: 6pt; margin-bottom: 4pt; }
.hj .utnlogo img { width: 22pt; } .hj .utnlogo b { font-size: 22pt; letter-spacing: 1pt; font-family: 'Liberation Sans', sans-serif; }
.hj .utnlogo span { font-size: 6pt; line-height: 1.05; font-family: 'Liberation Sans', sans-serif; }
.hj .cabver { display: grid; grid-template-columns: auto 1fr auto; gap: 4pt 12pt; align-items: end; font-size: 8.6pt; margin: 0 0 6pt; }
.hj .cabver .l { border-bottom: .6pt solid #000; min-height: 11pt; }
.hj .titver { text-align: center; font-weight: 700; font-size: 12pt; margin: 6pt 0 8pt; line-height: 1.2; }
.dev table.t { border-collapse: collapse; margin: 3pt 0 5pt; }
.dev table.t td, .dev table.t th { border: .6pt solid #1d4ed8; padding: 1pt 7pt; text-align: center; font-family: Mano; color: #1d4ed8; font-size: 13pt; font-weight: 400; }
.dev table.t th { font-weight: 700; }
"""

# ───────────────────────── números y tablas estadísticas ─────────────────────────
def n(x, d=4):
    """número con coma decimal"""
    s = f'{x:.{d}f}'.replace('.', ',')
    return s


def pc(x, d=2): return n(100 * x, d) + ' %'


def fi(z):
    """Φ(z) como en la tabla: z con dos decimales, Φ con cuatro"""
    return round(stats.norm.cdf(round(z, 2)), 4)


def z_de(p):
    """el z de la tabla (dos decimales) cuya Φ está más cerca de p"""
    z0 = stats.norm.ppf(p)
    return min((round(z0 + k / 100, 2) for k in range(-3, 4)), key=lambda z: abs(stats.norm.cdf(z) - p))


def t_(gl, cola): return round(stats.t.ppf(1 - cola, gl), 3)
def chi(gl, p): return round(stats.chi2.ppf(p, gl), 3)


B, PO, H = stats.binom, stats.poisson, stats.hypergeom


def agrupados(li, ls, f):
    n_ = sum(f); mc = [(a + b) / 2 for a, b in zip(li, ls)]
    Fa = [sum(f[:i + 1]) for i in range(len(f))]
    media = sum(m * x for m, x in zip(mc, f)) / n_
    k = next(i for i in range(len(f)) if Fa[i] >= n_ / 2); Fp = Fa[k - 1] if k else 0
    me = li[k] + (n_ / 2 - Fp) / f[k] * (ls[k] - li[k])
    j = max(range(len(f)), key=lambda i: f[i])
    d1 = f[j] - (f[j - 1] if j else 0); d2 = f[j] - (f[j + 1] if j + 1 < len(f) else 0)
    mo = li[j] + (ls[j] - li[j]) * d1 / (d1 + d2)
    sc = sum((m - media) ** 2 * x for m, x in zip(mc, f))
    v = sc / (n_ - 1); s = math.sqrt(v)
    return dict(n=n_, mc=mc, F=Fa, f=f, li=li, ls=ls, media=media, me=me, mo=mo, k=k, Fp=Fp, j=j, d1=d1, d2=d2, sc=sc, v=v, s=s,
                cv=s / media, As=(media - mo) / s, smf=sum(m * x for m, x in zip(mc, f)))


def num(x):
    """5 → «5», 5.5 → «5,5»"""
    return (f'{x:g}').replace('.', ',')


# ───────────────────────── piezas de la hoja ─────────────────────────
_ids = [0]


def nid():
    _ids[0] += 1
    return f'v{_ids[0]}'


CRUZ = f'<svg viewBox="0 0 15 15"><path d="M2.5 3.2 L12.6 12.4 M12.2 2.6 L3.1 12.8" stroke="{AZUL}" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>'


def cb(x=False): return f'<span class="cb">{CRUZ if x else ""}</span>'


def opciones(lista, cols=1):
    """lista de (texto, marcada)"""
    if cols == 1:
        return ''.join(f'<div class="cbx">{cb(x)}{t}</div>' for t, x in lista)
    return '<div class="cbx2">' + ''.join(f'<div>{cb(x)}{t}</div>' for t, x in lista) + '</div>'


def mi(t): return f'<span class="mi">{t}</span>'


def tabla_fq(cab, li, ls, f, mano_cols=(), total=None, negrita=False, fmt=num):
    """tabla de la hoja (LI, LS, frecuencia) con las columnas que se completan a mano a la derecha"""
    h = f'<table class="fq{" b" if negrita else ""}"><tr><th colspan="2">{cab[0]}</th><th>{cab[1]}</th>'
    h += ''.join(f'<th class="hm">{t}</th>' for t, _ in mano_cols) + '</tr>'
    for i in range(len(f)):
        h += f'<tr><td>{fmt(li[i])}</td><td>{fmt(ls[i])}</td><td>{f[i]}</td>' + ''.join(f'<td class="hm">{vals[i]}</td>' for _, vals in mano_cols) + '</tr>'
    if total is not None:
        h += f'<tr><td class="sin"></td><td class="sin"></td><td class="hm" style="border:none;text-align:center">{total}</td></tr>'
    return h + '</table>'


def venn(tipo, w=132, h=74, rot=('P(A)', 'P(B)')):
    """diagramas de Venn de las hojas: el sombreado gris es el de la hoja"""
    i = nid(); g = '#b8b8b8'
    s = f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="#fff" stroke="#111" stroke-width=".9"/>'
    ax, bx, cy, r = w / 2 - 13, w / 2 + 13, h / 2, 21
    if tipo == 'sep':
        s += f'<circle cx="{w * .32}" cy="{cy - 4}" r="17" fill="none" stroke="#111"/><circle cx="{w * .68}" cy="{cy + 8}" r="15" fill="none" stroke="#111"/>'
        s += f'<text x="{w * .32}" y="{cy - 1}" font-size="8" text-anchor="middle">{rot[0]}</text><text x="{w * .68}" y="{cy + 11}" font-size="8" text-anchor="middle">{rot[1]}</text>'
    elif tipo in ('dentro', 'dentro_b'):
        s += f'<circle cx="{w / 2}" cy="{cy}" r="31" fill="none" stroke="#111"/><circle cx="{w / 2}" cy="{cy + 11}" r="16" fill="{g if tipo == "dentro_b" else "none"}" stroke="#111"/>'
        s += f'<text x="{w / 2}" y="{cy - 17}" font-size="8" text-anchor="middle">{rot[0]}</text><text x="{w / 2}" y="{cy + 14}" font-size="8" text-anchor="middle">{rot[1]}</text>'
    else:
        s += f'<defs><clipPath id="{i}a"><circle cx="{ax}" cy="{cy}" r="{r}"/></clipPath></defs>'
        if tipo in ('union', 'difsim', 'a_menos_b'):
            s += f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="{g}"/>'
        if tipo in ('union', 'difsim'):
            s += f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="{g}"/>'
        if tipo in ('difsim', 'a_menos_b'):
            s += f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="#fff" clip-path="url(#{i}a)"/>'
        if tipo == 'lente':
            s += f'<circle cx="{bx}" cy="{cy}" r="{r}" fill="{g}" clip-path="url(#{i}a)"/>'
        s += f'<circle cx="{ax}" cy="{cy}" r="{r}" fill="none" stroke="#111"/><circle cx="{bx}" cy="{cy}" r="{r}" fill="none" stroke="#111"/>'
        s += f'<text x="{ax - 8}" y="{cy + 3}" font-size="8" text-anchor="middle">{rot[0]}</text><text x="{bx + 8}" y="{cy + 3}" font-size="8" text-anchor="middle">{rot[1]}</text>'
    return s + '</svg>'


def curva_asim(signo, mano_rot=None, w=280, h=160, azul=False):
    """curva asimétrica: signo −1 cola a la izquierda (negativa), +1 cola a la derecha (positiva). mano_rot: textos en los recuadros"""
    col = AZUL if azul else '#111'
    x0, y0 = 22, h - 34
    pts = []
    for k in range(121):
        t = k / 120
        u_ = t if signo > 0 else 1 - t
        y = (u_ ** 1.6) * math.exp(-5.2 * u_) if u_ > 0 else 0
        pts.append((t, y))
    ym = max(p[1] for p in pts)
    X = lambda t: x0 + 10 + t * (w - 60)
    Y = lambda y: y0 - y / ym * (h - 58)
    d = 'M' + ' L'.join(f'{X(t):.1f},{Y(y):.1f}' for t, y in pts)
    tm = max(pts, key=lambda p: p[1])[0]                  # la moda, en el pico
    tme = tm + signo * .11; tx = tm + signo * .24         # mediana y media, hacia la cola
    s = f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<line x1="{x0}" y1="{y0}" x2="{w - 10}" y2="{y0}" stroke="{col}" stroke-width="1.1"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="8" stroke="{col}" stroke-width="1.1"/>'
    s += f'<path d="M{w - 16},{y0 - 3} L{w - 10},{y0} L{w - 16},{y0 + 3}" fill="none" stroke="{col}"/><path d="M{x0 - 3},14 L{x0},8 L{x0 + 3},14" fill="none" stroke="{col}"/>'
    s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.3"/>'
    alt = lambda t: Y(next(y for tt, y in pts if tt >= t))
    for t, dash in ((tx, '2,2'), (tme, '1,2'), (tm, '3,2')):
        s += f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{alt(t):.1f}" stroke="{col}" stroke-dasharray="{dash}" stroke-width=".9"/>'
    if mano_rot:
        cajas = ((tx, y0 + 6, mano_rot[0], -50), (tme, y0 + 20, mano_rot[1], -25), (tm, y0 + 6, mano_rot[2], 4))
        for t, yy, txt, dx in cajas:
            xx = X(t) + (dx if signo < 0 else -dx - 50 if dx != -25 else dx)
            s += f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{yy + 6}" stroke="#111" stroke-width=".6"/>'
            s += f'<rect x="{xx:.1f}" y="{yy}" width="50" height="13" fill="#fff" stroke="#111" stroke-width=".7"/>'
            s += f'<text x="{xx + 25:.1f}" y="{yy + 10.5}" font-size="12" text-anchor="middle" {F2.MANO_SVG}>{txt}</text>'
    else:
        for t, yy, txt in ((tm, y0 + 12, 'Mo'), (tme, y0 + 24, 'Me'), (tx, y0 + 12, 'x̄')):
            s += f'<text x="{X(t):.1f}" y="{yy}" font-size="12" text-anchor="middle" {F2.MANO_SVG}>{txt}</text>'
    return s + '</svg>'


def formulas(con_esperanza=False):
    fl = [f'C<sub>x</sub><sup>n</sup> = {F("n!", "x! (n − x)!")}', f'Cr<sub>x</sub><sup>n</sup> = {F("(n + x − 1)!", "x! (n − 1)!")}',
          f'P<sub>x</sub><sup>n</sup> = {F("n!", "(n − x)!")}', 'Pr<sub>x</sub><sup>n</sup> = n<sup>x</sup>']
    f2 = ['f(x) = C<sub>x</sub><sup>n</sup> · p<sup>x</sup> · q<sup>n−x</sup>']
    if con_esperanza: f2 += ['E(x) = n . p', 'V(x) = n . p . q']
    f3 = [f'h(x; n; a; N) = {F("C<sub>x</sub><sup>a</sup> · C<sub>n−x</sub><sup>N−a</sup>", "C<sub>n</sub><sup>N</sup>")}', f'f(x) = {F("(e<sup>−λ</sup> λ<sup>x</sup>)", "x!")}']
    return ('<div class="formulas"><div class="ft">Formulas</div>' + ''.join('<div class="fl">' + ''.join(f'<span>{x}</span>' for x in fila) + '</div>' for fila in (fl, f2, f3)) + '</div>')


def cab_ver(curso=False):
    """encabezado de las hojas del 1º parcial por filas"""
    logo = f'<div class="utnlogo"><img src="{SP.escudo_uri()}"><b>UTN</b><span>Facultad Regional<br>Córdoba</span></div>'
    if curso:
        return (logo + '<div class="cabver"><div>Apellido y Nombre:</div><div class="l"></div><div>Legajo: ____________</div>'
                '<div>Curso:</div><div class="l"></div><div>Carrera: ______________ &nbsp; Fecha: ________</div></div>')
    return logo + '<div class="cabver"><div>Apellido y Nombre:</div><div class="l"></div><div>Legajo: ____________</div></div>'


PIE = '<div class="pie">PRIMER PARCIAL PROBABILIDAD Y ESTADISTICA</div>'


# ───────────────────────── cuentas ─────────────────────────
def cuentas():
    r = {}
    # 1º parcial 2022 (tornillos)
    r['torn'] = agrupados([25, 30, 35, 40, 45], [30, 35, 40, 45, 50], [22, 48, 51, 36, 27])
    r['mu22'] = 35 - z_de(.67) * 2; r['p22'] = 1 - fi((29.2 - r['mu22']) / 2)
    # 1º parcial 2023 (materias aprobadas)
    r['mat'] = agrupados([1, 3, 6, 9, 12, 15], [3, 6, 9, 12, 15, 18], [3, 29, 35, 26, 6, 1])
    ha, hm = .65 * .19, .35 * .65
    r['aut'] = ha + hm; r['m_aut'] = hm / r['aut']; r['h_aut'] = ha / r['aut']; r['h_o_aut'] = .65 + r['aut'] - ha
    r['b23'] = 1 - B.cdf(7, 15, .25)
    r['q23'] = [1 - PO.cdf(1, .2), 1 - PO.cdf(3, .8), PO.cdf(6, 1.6) - PO.cdf(2, 1.6)]
    r['mu23'] = 29.5 - z_de(.9911) * 2
    r['z23'] = ((22.88 - r['mu23']) / 2, (30.98 - r['mu23']) / 2); r['p23'] = fi(r['z23'][1]) - fi(r['z23'][0])
    # recuperatorio (multas)
    r['mul'] = agrupados([5, 5.5, 6, 6.5, 7, 7.5, 8], [5.5, 6, 6.5, 7, 7.5, 8, 8.5], [1, 2, 3, 4, 8, 1, 5])
    r['rec2'] = dict(SE=.4 * .7, SN=.4 * .3, AE=.6 * .3, AN=.6 * .7)
    r['rec3'] = (1 - B.cdf(2, 8, .45), B.cdf(2, 8, .45)); r['rec4'] = PO.pmf(5, 4)
    # modelo de las edades
    r['eda'] = agrupados([20, 25, 30, 35, 40, 45], [25, 30, 35, 40, 45, 50], [8, 10, 20, 24, 12, 6])
    vd, md = .53 * .76, .47 * .72
    r['eda2'] = dict(VD=vd, VZ=.53 * .24, MD=md, MZ=.47 * .28, D=vd + md)
    r['eda3'] = 1 - B.cdf(5, 10, .24); r['eda4'] = 1 - PO.cdf(7, 6)
    r['eda5'] = fi((110 - 100) / 15) - fi((95 - 100) / 15)
    # modelo de las horas de estudio
    r['hor'] = agrupados([0, 3, 6, 9, 12, 15, 18], [3, 6, 9, 12, 15, 18, 21], [2, 6, 5, 7, 4, 5, 1])
    r['vot'] = dict(HA=.48 * .62, HB=.48 * .38, MB=.52 * .49, MA=.52 * .51)
    r['vot']['A'] = r['vot']['HA'] + r['vot']['MA']
    r['hor3'] = 1 - B.cdf(4, 10, .5)
    r['hor4'] = [PO.pmf(2, .9), 1 - PO.cdf(7, 2.7), 1 - PO.pmf(0, 1.8)]
    r['mu_h'] = 53.5 - z_de(.8554) * 3
    r['z_h'] = ((47.5 - r['mu_h']) / 3, (51.5 - r['mu_h']) / 3); r['p_h'] = fi(r['z_h'][1]) - fi(r['z_h'][0])
    # modelo Fila 1 (pesos y estaturas)
    pes = [61, 63, 61, 65, 67, 61, 63, 65, 66, 63]; est = [1.75, 1.70, 1.70, 1.80, 1.70, 1.80, 1.75, 1.70, 1.80, 1.75]
    for k, xs in (('pes', pes), ('est', est)):
        m_ = sum(xs) / len(xs); s_ = math.sqrt(sum((x - m_) ** 2 for x in xs) / (len(xs) - 1))
        r[k] = dict(m=m_, s=s_, cv=s_ / m_, sc=sum((x - m_) ** 2 for x in xs))
    r['mu_v'] = 72.5 - z_de(.9429) * 5
    r['z_v'] = ((56.13 - r['mu_v']) / 5, (65.80 - r['mu_v']) / 5); r['p_v'] = fi(r['z_v'][1]) - fi(r['z_v'][0])
    r['bol'] = (10 / 27 * 5 / 26, 5 / 27 * 10 / 27 * 12 / 27)
    r['tv'] = (1 - B.cdf(8, 10, .3), 1 - B.pmf(0, 10, .3))
    r['sue'] = (PO.pmf(3, 2), 1 - PO.cdf(2, 2))
    za, zb = z_de(.25), round(stats.norm.ppf(.95), 3)
    r['fil_z'] = (za, zb); r['fil_s'] = 3 / (zb - za); r['fil_mu'] = 3 - za * r['fil_s']
    # modelo del consumo de energía
    r['kw'] = agrupados([150, 200, 250, 300, 350, 400], [200, 250, 300, 350, 400, 450], [2, 3, 7, 14, 30, 44])
    r['kw_cba'] = math.sqrt(3624.75) / r['kw']['media']; r['kw_ros'] = 20.4 / 340.75
    r['cas'] = dict(VC=.47 * .21, VN=.47 * .79, MC=.53 * .34, MN=.53 * .66); r['cas']['C'] = r['cas']['VC'] + r['cas']['MC']
    r['kw3'] = (B.cdf(2, 15, .25), B.cdf(6, 15, .25))
    r['kw_z'] = z_de(.86); r['kw_mu'] = 21 - r['kw_z'] * 5
    # por filas (otra comisión)
    r['pozo'] = (.2 * .09, .8 * .91, 1 - .8 * .91)
    r['tu'] = (fi(1.2) - fi(-1.2), fi(1.2), fi(-1.2))
    r['carn'] = (1 - H.cdf(2, 20, 15, 4), H.cdf(1, 20, 15, 4))
    pe = .6 * .02 + .4 * .04
    r['bay'] = (pe, .6 * .02 / pe, .4 * .04 / pe)
    r['chip'] = B.cdf(3, 20, .1)
    r['hoj'] = (PO.pmf(1, .6), 1 - PO.cdf(1, 1))
    r['tem'] = (1 - fi((21 - 18.7) / 5), fi((20 - 18.7) / 5) - fi((15 - 18.7) / 5))
    r['asig'] = math.factorial(15) // (math.factorial(6) * math.factorial(5) * math.factorial(4))
    r['lote'] = (1 - H.pmf(0, 1000, 300, 3), H.pmf(2, 1000, 300, 3))
    r['ale'] = (1 - fi(3 / 1.4), fi(-1 / 1.4) - fi(-3 / 1.4))
    pt = .75 * .30 + .25 * .85
    r['auto'] = (pt, .25 * .15 / (1 - pt), .75 * .30 / pt)
    r['votos'] = H.cdf(7, 10000, 6000, 15)
    r['farm'] = (PO.pmf(0, 5), 1 - PO.cdf(5, 5))
    r['col'] = (fi(2.4), fi(-2.4) - fi(-4.8), 1 - fi(2.4), fi(-2.4) - fi(-4))
    r['emp'] = (H.pmf(0, 20, 3, 5), H.pmf(2, 20, 3, 5))
    # 2º parcial 2022
    Nh, sh = [450, 1050, 750], [3.15, 2.10, 4.95]
    ns = [a * b for a, b in zip(Nh, sh)]
    r['neyman'] = [150 * x / sum(ns) for x in ns]; r['ns'] = ns; r['prop'] = [150 * a / sum(Nh) for a in Nh]
    r['e22'] = t_(15, .025) * math.sqrt(3.3489) / 4
    r['iv22'] = (28 * 9 / chi(28, .95), 28 * 9 / chi(28, .05))
    r['zn'] = (2.6 - 1.96 * .05, 2.6 + 1.96 * .05, 2.6 - 2.575 * .05, 2.6 + 2.575 * .05)
    pq = .06 * .94 / 300
    r['nue_z'] = (.07 - .06) / math.sqrt(pq); r['nue_n'] = 1.96 ** 2 * .07 * .93 / .01 ** 2
    # modelo 01
    r['m1_z'] = (17.2 - 13.5) / (15.3 / math.sqrt(45))
    r['m1_e2'] = t_(19, .025) * 2.3 / math.sqrt(20)
    hue = [62, 57, 70, 58, 59, 67, 65, 69, 55, 57, 60, 54, 72, 66, 77]
    mh = sum(hue) / 15; r['hue'] = (mh, sum((x - mh) ** 2 for x in hue) / 14)
    r['m1_iv'] = (14 * r['hue'][1] / chi(14, .975), 14 * r['hue'][1] / chi(14, .025))
    r['m1_e4'] = t_(8, .025) * 3.04 / 3; r['m1_e5'] = t_(15, .01) * math.sqrt(3.3489) / 4
    # modelo 02
    r['m2_z'] = (35 - 40) / (5 / math.sqrt(120))
    r['m2_e2'] = t_(3, .05) * math.sqrt(1.4825) / 2
    r['m2_iv'] = (99 * 36 / chi(99, .95), 99 * 36 / chi(99, .05))
    r['m2_e4'] = t_(8, .005) * 3.04 / 3; r['m2_e5'] = t_(15, .005) * math.sqrt(3.3489) / 4
    # modelo 03
    r['m3_e'] = t_(24, .025) * 40 / 5
    r['m3_iv'] = (24 * 1600 / chi(24, .975), 24 * 1600 / chi(24, .025))
    r['m3_chi'] = 24 * 9.1 / 8
    return r


def comprobar(r):
    cerca = lambda a, b, tol=.0006: abs(a - b) <= tol * max(abs(b), 1e-9)
    t = r['torn']; assert t['n'] == 184 and cerca(t['media'], 37.4457) and cerca(t['me'], 37.1569) and cerca(t['mo'], 35.8333)
    assert cerca(r['mu22'], 34.12) and r['p22'] == .9931
    m = r['mat']; assert m['n'] == 100 and cerca(m['media'], 7.695) and cerca(m['me'], 7.5429) and m['mo'] == 7.2
    assert cerca(r['m_aut'], .6481, .001) and cerca(r['h_o_aut'], .8775) and cerca(r['b23'], .0173, .003)
    assert cerca(r['mu23'], 24.76) and cerca(r['p23'], .8255)
    u = r['mul']; assert u['n'] == 24 and cerca(u['media'], 7.0625) and cerca(u['me'], 7.125)
    assert cerca(r['rec3'][0], .7799, .001) and cerca(r['rec4'], .1563, .001)
    e = r['eda']; assert e['media'] == 35 and cerca(e['v'], 46.8354) and cerca(e['s'], 6.8436)
    assert cerca(r['eda2']['D'], .7412) and cerca(r['eda4'], .2560, .001) and cerca(r['eda5'], .3779)
    h = r['hor']   # comparado con la resolución a mano que vino en el ZIP
    assert cerca(h['media'], 9.9) and cerca(h['me'], 9.857) and cerca(h['mo'], 10.2) and cerca(h['s'], 4.945) and round(h['As'], 2) == -.06
    v = r['vot']; assert cerca(v['HB'] / .48, .38) and cerca(v['MA'] / .52, .51) and cerca(v['A'] + .48 - v['HA'], .7452)
    assert cerca(r['hor3'], .6230) and cerca(r['hor4'][0], .164661, .001) and cerca(r['hor4'][1], .006621, .001) and cerca(r['hor4'][2], .834701, .001)
    assert cerca(r['mu_h'], 50.32) and cerca(r['p_h'], .4781)
    assert cerca(r['pes']['cv'], .03422, .002) and cerca(r['est']['cv'], .02509, .002)
    assert cerca(r['mu_v'], 64.6) and cerca(r['p_v'], .5493)
    assert cerca(r['tv'][1], .9718, .001) and cerca(r['sue'][1], .3233, .001)
    k = r['kw']; assert cerca(k['v'] * 99 / 100, 3624.75) and k['me'] == 390 and cerca(r['kw_mu'], 15.6)
    assert cerca(r['tu'][0], .7698) and cerca(r['carn'][0], .7513, .001) and cerca(r['bay'][2], .5714, .001)
    assert cerca(r['chip'], .8670, .001) and r['asig'] == 630630 and cerca(r['auto'][0], .4375)
    assert cerca(r['votos'], .2129, .002) and cerca(r['emp'][0], .3991, .001)
    assert [round(x) for x in r['neyman']] == [29, 45, 76]
    assert cerca(r['e22'], .9749, .002) and cerca(r['iv22'][0], 6.096, .002) and cerca(r['iv22'][1], 14.887, .002)
    assert cerca(r['nue_z'], .7293, .002) and math.ceil(r['nue_n']) == 2501
    assert cerca(r['m1_z'], 1.622, .002) and cerca(r['hue'][1], 47.0286, .0001) and cerca(r['m1_iv'][0], 25.21, .002)
    assert cerca(r['m2_iv'][0], 28.92, .002) and cerca(r['m3_e'], 16.512, .001) and cerca(r['m3_chi'], 27.3)


# ───────────────────────── 1º parcial: modelos de la cátedra ─────────────────────────
def cols_mano(g, extra=('F', 'h', 'H', 'Mc'), d=2):
    """las columnas que se agregan a mano a la tabla de frecuencias"""
    n_ = g['n']; out = []
    for t in extra:
        if t == 'F': out.append(('F<sub>i</sub>', [str(x) for x in g['F']]))
        if t == 'h': out.append(('h<sub>i</sub>', [n(x / n_, d) for x in g['f']]))
        if t == 'H': out.append(('H<sub>i</sub>', [n(x / n_, d) for x in g['F']]))
        if t == 'Mc': out.append(('Mc', [num(x) for x in g['mc']]))
    return out


def dev_agrupados(g, unidad='', dmc=2):
    """media, mediana, moda y varianza de una tabla agrupada, paso por paso"""
    li, ls, f = g['li'], g['ls'], g['f']; k, j = g['k'], g['j']
    c_ = ls[k] - li[k]
    filas = ''.join(f'<tr><td>{num(li[i])}–{num(ls[i])}</td><td>{f[i]}</td><td>{num(g["mc"][i])}</td><td>{n(g["mc"][i] * f[i], 1)}</td><td>{n((g["mc"][i] - g["media"]) ** 2 * f[i], dmc)}</td></tr>' for i in range(len(f)))
    tabla = (f'<table class="t"><tr><th>clase</th><th>f<sub>i</sub></th><th>Mc</th><th>Mc·f<sub>i</sub></th><th>(Mc − x̄)²·f<sub>i</sub></th></tr>{filas}'
             f'<tr><td>Σ</td><td>{g["n"]}</td><td></td><td>{n(g["smf"], 1)}</td><td>{n(g["sc"], dmc)}</td></tr></table>')
    return tabla + dev_mano(
        f'x̄ = Σ Mc·f<sub>i</sub> / n = {n(g["smf"], 1)} / {g["n"]} = <b>{n(g["media"], 2)}{unidad}</b>',
        f'Me: n/2 = {num(g["n"] / 2)} → clase {num(li[k])}–{num(ls[k])} (F<sub>i−1</sub> = {g["Fp"]}, f<sub>i</sub> = {f[k]}): Me = {num(li[k])} + {F(f"{num(g["n"] / 2)} − {g["Fp"]}", f[k])}·{num(c_)} = <b>{n(g["me"], 2)}{unidad}</b>',
        f'Mo: clase de mayor f<sub>i</sub> = {num(li[j])}–{num(ls[j])}: d<sub>1</sub> = {g["d1"]}, d<sub>2</sub> = {g["d2"]} → Mo = {num(li[j])} + {num(ls[j] - li[j])}·{F(g["d1"], g["d1"] + g["d2"])} = <b>{n(g["mo"], 2)}{unidad}</b>',
        f'S² = Σ(Mc − x̄)²·f<sub>i</sub> / (n − 1) = {n(g["sc"], 2)} / {g["n"] - 1} = <b>{n(g["v"], 2)}</b> → S = <b>{n(g["s"], 2)}{unidad}</b> · CV = S/x̄ = {n(g["cv"], 4)} ({pc(g["cv"])})')


def tabla_prob(filas_cab, col_cab, celdas, tot_f, tot_c):
    """tabla de probabilidades conjuntas"""
    h = '<table class="t"><tr><th></th>' + ''.join(f'<th>{x}</th>' for x in col_cab) + '<th>Total</th></tr>'
    for i, fc in enumerate(filas_cab):
        h += f'<tr><th>{fc}</th>' + ''.join(f'<td>{n(x)}</td>' for x in celdas[i]) + f'<td>{n(tot_f[i], 2)}</td></tr>'
    return h + '<tr><th>Total</th>' + ''.join(f'<td>{n(x)}</td>' for x in tot_c) + '<td>1</td></tr></table>'


def p1_2022(r):
    g = r['torn']
    hoja = ('<div class="hj dof"><div class="tdof">Primer parcial de Probabilidad y Estadística año 2022</div>'
            '<div class="ejt">EJERCICIO Nº1</div><div class="txt">En la fábrica AA se hace un análisis del diámetro en mm de los tornillos producidos</div>' +
            tabla_fq(('Diámetro en mm', 'cantidad de tornillos'), g['li'], g['ls'], g['f'], cols_mano(g), total=g['n'], negrita=True) +
            it('a)', '<mark>Identifique la Población, muestra, unidad estadística, variable analizada.</mark>',
               'Población: todos los tornillos que produce la fábrica AA · Muestra: los 184 tornillos medidos',
               'Unidad estadística: cada tornillo · Variable: diámetro en mm (cuantitativa continua)') +
            it('b)', '<mark>Cuál es la cantidad de tornillos menos de 45 mm</mark>', f'F<sub>4</sub> = 22 + 48 + 51 + 36 = <b>{g["F"][3]}</b> tornillos') +
            it('c)', '<mark>Cuál es la proporción de tornillos entre 35 mm y 40 mm</mark>', f'h<sub>3</sub> = 51/184 = <b>{n(51 / 184)}</b> ({pc(51 / 184)})') +
            it('d)', '<mark>Cuál es la proporción de tornillos menos que 35 mm</mark>', f'H<sub>2</sub> = 70/184 = <b>{n(70 / 184)}</b> ({pc(70 / 184)})') +
            it('e)', '<mark>Calcular la media, mediana, moda. Interpretar los resultados.</mark>',
               f'x̄ = {n(g["media"], 2)} mm (diámetro promedio) · Me = {n(g["me"], 2)} mm (la mitad mide menos) · Mo = {n(g["mo"], 2)} mm (el más frecuente)' + ATRAS) +
            it('f)', 'En la fábrica BB, se sabe que la media es de 37.45 mm y una desviación estándar de 20 mm. <mark>Identificar que fábrica produce los diámetros de los tornillos más heterogéneos.</mark> Justificar la respuesta.',
               f'CV<sub>AA</sub> = {n(g["s"], 2)}/{n(g["media"], 2)} = {pc(g["cv"])} · CV<sub>BB</sub> = 20/37,45 = {pc(20 / 37.45)} → <b>BB</b>, tiene mayor dispersión relativa') +
            it('g)', '<mark>El coeficiente de Pearson es igual a 0.08. Qué significa.</mark>',
               'Es mayor que 0 y muy cercano a 0: distribución casi simétrica, con una leve asimetría positiva (a la derecha)') +
            it('h)', '<mark>Analizar la asimetría de la variable.</mark>',
               f'Mo = {n(g["mo"], 2)} &lt; Me = {n(g["me"], 2)} &lt; x̄ = {n(g["media"], 2)} → asimétrica positiva (cola a la derecha)') +
            '<div class="ejt ital">EJERCICIO N.º 2</div><div class="txt"><i>En un congreso de 200 jóvenes profesionales se pasa una encuesta para conocer los estudios en de inglés. Se observa que el 60% son hombres.</i><br>'
            'Que, del total de hombres, el que el 70% saben inglés. Mientras que del total de mujeres no saben inglés es el 30%<br>Eligiendo un congresista al azar calcule la probabilidad:</div>' +
            it('a)', '<mark>No tenga conocimientos de ingles</mark>', 'P(N) = 0,18 + 0,12 = <b>0,30</b>') +
            it('b)', '<mark>Sepa inglés, si es mujer</mark>', 'P(S/M) = 0,28/0,40 = <b>0,70</b>') +
            it('c)', '<mark>Sea hombre, dado que no sabe inglés.</mark>', 'P(H/N) = 0,18/0,30 = <b>0,60</b>') +
            it('d)', '<mark>Sea hombre o no sepa inglés</mark>', 'P(H ∪ N) = 0,60 + 0,30 − 0,18 = <b>0,72</b>') +
            it('e)', '<mark>Sea mujer y no sepa inglés.</mark>', 'P(M ∩ N) = <b>0,12</b>') +
            '<div class="ejt">EJERCICIO N.º 3</div><div class="txt">Los camiones llegan a una empresa de transporte con un tiempo medio entre llegadas de 2 minutos. <mark>Cuál es la probabilidad de que lleguen al menos cuatro camiones en un intervalo de seis minutos.</mark></div>' +
            mano(f'Poisson, λ = 6/2 = 3 camiones en 6 min: P(x ≥ 4) = 1 − P(x ≤ 3) = <b>{n(1 - PO.cdf(3, 3))}</b>') +
            '<div class="ejt">EJERCICIO N.º 4</div><div class="txt">La probabilidad de que un tirador acierte en el blanco es de1/4. Si tira 5 veces calcular la probabilidad de</div>' +
            it('a)', '<mark>Que acierte como máximo 2 veces</mark>', f'Binomial n = 5, p = 0,25: P(x ≤ 2) = <b>{n(B.cdf(2, 5, .25))}</b>') +
            it('b)', '<mark>Que acierte alguna vez</mark>', f'P(x ≥ 1) = 1 − 0,75⁵ = <b>{n(1 - .75 ** 5)}</b>') +
            '<div class="ejt">EJERCICIO N.º 5</div><div class="txt">Una variable aleatoria que sigue una ley normal, tiene una varianza de 4. Si la probabilidad de que tome valor inferior a 35 es de 67% <mark>¿cuál es la probabilidad de que tome un valor mayor a 29,2?</mark></div>' +
            mano(f'μ = {n(r["mu22"], 2)} → P(x &gt; 29,2) = P(z &gt; −2,46) = <b>{n(r["p22"])}</b>') + '</div>')
    f1 = dev_agrupados(g, ' mm') + dev_mano(
        f'Pearson con estos datos: As = (x̄ − Mo)/S = ({n(g["media"], 2)} − {n(g["mo"], 2)})/{n(g["s"], 2)} = <b>{n(g["As"], 2)}</b> &gt; 0 → asimetría positiva')
    t2 = tabla_prob(['Hombre', 'Mujer'], ['Sabe (S)', 'No sabe (N)'], [[.42, .18], [.28, .12]], [.6, .4], [.70, .30])
    f2 = t2 + dev_mano('H = 120 jóvenes: 70 % sabe → 84 (0,42) y 36 no (0,18) · M = 80: 30 % no sabe → 24 (0,12) y 56 sí (0,28)')
    f3 = dev_mano('El tiempo medio entre llegadas es 2 min → llega en promedio 1 camión cada 2 min: λ = 0,5 por minuto → en 6 min λ = 3',
                  f'P(x ≤ 3) = e<sup>−3</sup>(1 + 3 + 3²/2! + 3³/3!) = {n(PO.cdf(3, 3))} → P(x ≥ 4) = <b>{n(1 - PO.cdf(3, 3))}</b>')
    f4 = dev_mano('Cada tiro es independiente, con p = 1/4 constante: binomial n = 5, p = 0,25, q = 0,75',
                  f'a) P(0) + P(1) + P(2) = {n(B.pmf(0, 5, .25))} + {n(B.pmf(1, 5, .25))} + {n(B.pmf(2, 5, .25))} = <b>{n(B.cdf(2, 5, .25))}</b>',
                  f'b) P(x ≥ 1) = 1 − P(0) = 1 − {n(B.pmf(0, 5, .25))} = <b>{n(1 - B.pmf(0, 5, .25))}</b>')
    f5 = dev_mano('σ² = 4 → σ = 2 · P(x &lt; 35) = 0,67 → en la tabla z = 0,44',
                  f'0,44 = (35 − μ)/2 → μ = 35 − 0,88 = <b>{n(r["mu22"], 2)}</b>',
                  f'z = (29,2 − {n(r["mu22"], 2)})/2 = −2,46 → P(x &gt; 29,2) = 1 − Φ(−2,46) = 1 − {n(fi(-2.46))} = <b>{n(r["p22"])}</b>')
    return hoja + desarrollo('1º parcial 2022', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4), ('5', '', f5)])


def p1_2023(r):
    g = r['mat']
    filas = ''.join(f'<tr><td>{g["li"][i]}</td><td>{g["ls"][i]}</td><td style="text-align:right;padding-right:4pt">{g["f"][i]}</td>'
                    f'<td class="hm">{g["F"][i]}</td><td class="hm">{n(g["f"][i] / 100, 2)}</td><td class="hm">{num(g["mc"][i])}</td></tr>' for i in range(6))
    tabla = ('<table class="fq" style="margin-left:10pt"><tr><th colspan="2" style="border:none;font-weight:700">Materias aprobadas</th><th style="border:none;font-weight:700">Estudiantes</th>'
             '<th class="hm">F<sub>i</sub></th><th class="hm">h<sub>i</sub></th><th class="hm">Mc</th></tr>' + filas.replace('<td>', '<td style="border:none">') + '</table>')
    hoja = ('<div class="hj dof"><div class="utnlogo"><img src="' + SP.escudo_uri() + '"><b>UTN</b><span style="font-size:9pt">Facultad Regional Córdoba</span></div>'
            '<div class="txt" style="margin:6pt 0 12pt">PRIMER PARCIAL DE PROBABILIDAD Y ESTADISTICA AÑO 2023</div>' +
            c('1.', 'Se ha realizado un estudio a los estudiantes de Ingenieria Mecánica de cuantas materias aprobadas tienen.', items=[tabla,
              it('a)', '<mark>Determinar cual es la Población, la muestra, la unidad estadistica, variable analizada</mark>',
                 'Población: los estudiantes de Ing. Mecánica · Muestra: los 100 estudiantes encuestados', 'Unidad: cada estudiante · Variable: cantidad de materias aprobadas (cuantitativa)'),
              it('b)', '<mark>Cuál es la cantidad de estudiantes con menos de 9 materias aprobadas.</mark>', '3 + 29 + 35 = <b>67</b> estudiantes'),
              it('c)', '<mark>Cuál es la cantidad de estudiantes con 12 o más materias aprobadas.</mark>', '6 + 1 = <b>7</b> estudiantes'),
              it('d)', '<mark>Cuál es laproporción de estudiantes con menos de 15 materias aprobadas.</mark>', 'H<sub>5</sub> = 99/100 = <b>0,99</b> (99 %)'),
              it('e)', '<mark>Calcular e interpretar los resultados de la media, mediana, moda y varianza.</mark>',
                 f'x̄ = {n(g["media"], 3)} materias · Me = {n(g["me"], 2)} · Mo = {n(g["mo"], 1)} · S² = {n(g["v"], 2)} (S = {n(g["s"], 2)})' + ATRAS),
              it('f)', '<mark>Explicar y graficar la Asimetría.</mark>', f'Mo &lt; Me &lt; x̄ → asimétrica positiva (cola a la derecha): As = {n(g["As"], 2)}' + ATRAS)]) +
            c('2.', 'En una encuesta de mercado para una fábrica de autos se clasificó a 1000 usuarios de automóviles, según la preferencia de caja automática o manual.<br>'
                    'Se sabe que del total de usuarios el 65% son hombres. Del total de hombres el 19% pre4fieren caja automática. Del total de mujeres el 35% prefieren caja manual.<br>Calcular laprobabilidad de:', items=[
              it('a)', '<mark>Sea mujer, sabiendo que prefieren caja automática</mark>', f'P(M/Aut) = 0,2275/{n(r["aut"])} = <b>{n(r["m_aut"])}</b>'),
              it('b)', '<mark>Sea hombre, sabiendo que prefieren caja aotomática</mark>', f'P(H/Aut) = 0,1235/{n(r["aut"])} = <b>{n(r["h_aut"])}</b>'),
              it('c)', '<mark>Sea hombre o prefieran caja automática</mark>', f'P(H ∪ Aut) = 0,65 + {n(r["aut"])} − 0,1235 = <b>{n(r["h_o_aut"])}</b>'),
              it('d)', '<mark>Sea mujer y prefieran caja automática.</mark>', 'P(M ∩ Aut) = 0,35 · 0,65 = <b>0,2275</b>')]) +
            c('3.', 'Una prueba de inteligencia está compuesta de 15 preguntas. Cada una tiene cuatro respuestas. Siendo sola una de elllas correctas. Un estudiante tiene prisa de terminar y decide contestar en forma aleatoria. '
                    '<mark>Cuál es la probabilidad de aertar por lo menos 8 preguntas.</mark> Justifique su respuesta.',
              notas=[mano(f'Binomial: 15 preguntas independientes, p = 1/4 cada una → P(x ≥ 8) = 1 − P(x ≤ 7) = <b>{n(r["b23"])}</b>')]) +
            c('4.', 'Un supervisor de calidad recibe en promedio 0,4 consultas de los operarios por hora. Se pide:', items=[
              it('a)', '<mark>En un intervalo de media hora, haya más de una consulta</mark>', f'Poisson λ = 0,2: P(x &gt; 1) = <b>{n(r["q23"][0])}</b>'),
              it('b)', '<mark>En dos horas, haya al menos 4 consultas</mark>', f'λ = 0,8: P(x ≥ 4) = <b>{n(r["q23"][1])}</b>'),
              it('c)', '<mark>En cuatro horas haya entr 3 y 6 (inclusive) consultas</mark>', f'λ = 1,6: P(3 ≤ x ≤ 6) = <b>{n(r["q23"][2])}</b>')],
              notas=['<div class="txt">Justifique su respuesta</div>', mano('Son consultas que llegan al azar a un ritmo medio constante por unidad de tiempo: Poisson, con λ proporcional al intervalo')]) +
            c('5.', 'Una variable aleatoria sigue la ley normal, con una varianza de 4, que tome un valor inferior a 29,5 es de 0,9911<br><mark>Cuál es la probabilidad de que tome un valor entre 22,88 y 30,98</mark>',
              notas=[mano(f'μ = {n(r["mu23"], 2)} → P(22,88 &lt; x &lt; 30,98) = Φ(3,11) − Φ(−0,94) = <b>{n(r["p23"])}</b>')]) + '</div>')
    f1 = dev_agrupados(g, '', 3) + dev_mano(
        f'La media dice que en promedio tienen {n(g["media"], 1)} materias aprobadas; la mitad tiene menos de {n(g["me"], 2)} y lo más frecuente es {n(g["mo"], 1)}.',
        f'f) As = (x̄ − Mo)/S = ({n(g["media"], 3)} − 7,2)/{n(g["s"], 2)} = {n(g["As"], 2)} &gt; 0: los datos se concentran en los valores bajos y la cola se estira hacia los altos (pocos con muchas materias).') + \
        f'<div class="fig">{curva_asim(+1, azul=True)}</div>'
    hm, hh = .35 * .35, .65 * .81
    t2 = tabla_prob(['Hombre', 'Mujer'], ['Automática', 'Manual'], [[.1235, hh], [.2275, hm]], [.65, .35], [r['aut'], hh + hm])
    f2 = t2 + dev_mano('H ∩ Aut = 0,65 · 0,19 = 0,1235 · M ∩ Man = 0,35 · 0,35 = 0,1225 → M ∩ Aut = 0,35 − 0,1225 = 0,2275',
                       f'P(Aut) = 0,1235 + 0,2275 = {n(r["aut"])}')
    f3 = dev_mano('n = 15, p = 1/4 = 0,25 (una correcta de cuatro), q = 0,75',
                  f'P(x ≤ 7) = Σ C<sub>x</sub><sup>15</sup>·0,25<sup>x</sup>·0,75<sup>15−x</sup> (x = 0 a 7) = {n(B.cdf(7, 15, .25))} → P(x ≥ 8) = <b>{n(r["b23"])}</b>')
    f4 = dev_mano(f'a) λ = 0,4·0,5 = 0,2: P(x &gt; 1) = 1 − e<sup>−0,2</sup>(1 + 0,2) = 1 − {n(PO.cdf(1, .2))} = <b>{n(r["q23"][0])}</b>',
                  f'b) λ = 0,4·2 = 0,8: P(x ≥ 4) = 1 − P(x ≤ 3) = 1 − {n(PO.cdf(3, .8))} = <b>{n(r["q23"][1])}</b>',
                  f'c) λ = 0,4·4 = 1,6: P(x ≤ 6) − P(x ≤ 2) = {n(PO.cdf(6, 1.6))} − {n(PO.cdf(2, 1.6))} = <b>{n(r["q23"][2])}</b>')
    f5 = dev_mano('σ = 2 · P(x &lt; 29,5) = 0,9911 → z = 2,37 → μ = 29,5 − 2,37·2 = <b>' + n(r['mu23'], 2) + '</b>',
                  f'z<sub>1</sub> = (22,88 − {n(r["mu23"], 2)})/2 = −0,94 · z<sub>2</sub> = (30,98 − {n(r["mu23"], 2)})/2 = 3,11',
                  f'P = {n(fi(3.11))} − {n(fi(-.94))} = <b>{n(r["p23"])}</b>')
    return hoja + desarrollo('1º parcial 2023', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4), ('5', '', f5)])


def p1_recuperatorio(r):
    g = r['mul']; s = r['rec2']
    hoja = ('<div class="hj dof"><div class="tdof">Recuperatorio primer parcial</div>' +
            '<div class="lst">1.&nbsp; Se estudian las infracciones de transito durante el mes de octubre de 2022 de la ciudad de Córdoba. Para lo que se extrae una muestra.</div>' +
            tabla_fq(('Horas', 'multas'), g['li'], g['ls'], g['f'], cols_mano(g)) +
            '<div class="txt"><mark>Calcular e interpretar los resultados.</mark></div>' +
            it('a)', '<mark>Media, mediana, moda, varianza. Coeficiente de Pearson</mark>',
               f'x̄ = {n(g["media"], 2)} h · Me = {n(g["me"], 3)} h · Mo = {n(g["mo"], 2)} h · S² = {n(g["v"], 3)} · As = {n(g["As"], 2)}' + ATRAS) +
            it('b)', '<mark>Que cantidad de multas hay entre 7 y 7,5 horas</mark>', '<b>8</b> multas') +
            it('c)', '<mark>Que proporción de multas son mayores a 7,5 horas</mark>', '(1 + 5)/24 = <b>0,25</b> (25 %)') +
            it('d)', '<mark>Que cantidad de multas hay en menos de 6,5 horas</mark>', '1 + 2 + 3 = <b>6</b> multas') +
            it('e)', '<mark>Que proporción de multas hay en menos de 8 horas.</mark>', f'19/24 = <b>{n(19 / 24)}</b> ({pc(19 / 24)})') +
            '<div class="lst" style="margin-top:8pt">2.</div><div class="txt" style="margin-left:26pt">Del total de industrias de una región el 40% son siderúrgicas (S) y el 60% son alimenticias (A)<br>'
            'Del total de industrias siderúrgicas, el 70 % son extranjeras (E))<br>Del total de industrias alimenticias, el 30% son extranjeras (E)</div>' +
            it('a)', '<mark>Construir la Tabla de Probabilidades</mark>', 'S ∩ E = 0,28 · S ∩ N = 0,12 · A ∩ E = 0,18 · A ∩ N = 0,42' + ATRAS) +
            it('b)', 'Es seleccionada una industria aleatoriamente') +
            it('b.1 )', '<mark>Calcular la probabilidad de que sea alimenticia y nacional</mark>', f'P(A ∩ N) = <b>{n(s["AN"], 2)}</b>') +
            it('b.2)', '<mark>Calcular la probabilidad de que sea siderúrgica ó extranjera</mark>', f'P(S ∪ E) = 0,40 + 0,46 − 0,28 = <b>{n(.4 + .46 - .28, 2)}</b>') +
            it('b.3)', '<mark>Calcular la probabilidad de que sea alimentaria, dado que es nacional</mark>', f'P(A/N) = 0,42/0,54 = <b>{n(.42 / .54)}</b>') +
            '<div class="lst" style="margin-top:8pt">3.</div><div class="txt" style="margin-left:26pt">Un jugador acierta el 45 %. Si lanza 8 penales</div>' +
            it('a)', '<mark>Calcular la probabilidad de que acierte por lo menos 3</mark>', f'Binomial n = 8, p = 0,45: P(x ≥ 3) = <b>{n(r["rec3"][0])}</b>') +
            it('b)', '<mark>Calcular la probabilidad de que acierte como máximo 2</mark>', f'P(x ≤ 2) = <b>{n(r["rec3"][1])}</b>') +
            '<div class="lst" style="margin-top:8pt">4.</div><div class="txt" style="margin-left:26pt">En la hora punta de la mañana en un semáforo pasan una media de 2 coches por minuto. <mark>¿Cuál es la probabilidad de que pasen 5 coches en un intervalo de 2 minutos?</mark></div>' +
            mano(f'Poisson, λ = 2·2 = 4: P(x = 5) = e<sup>−4</sup>·4⁵/5! = <b>{n(r["rec4"])}</b>') + '</div>')
    f1 = dev_agrupados(g, ' h', 3) + dev_mano(
        f'As = (x̄ − Mo)/S = ({n(g["media"], 4)} − {n(g["mo"], 4)})/{n(g["s"], 4)} = <b>{n(g["As"], 2)}</b> &lt; 0: leve asimetría negativa (x̄ &lt; Me &lt; Mo)',
        f'Las multas se hacen en promedio a las {n(g["media"], 2)} h; la mitad antes de las {n(g["me"], 3)} h y la hora más frecuente es {n(g["mo"], 2)} h.')
    f2 = tabla_prob(['Siderúrgica (S)', 'Alimenticia (A)'], ['Extranjera (E)', 'Nacional (N)'], [[s['SE'], s['SN']], [s['AE'], s['AN']]], [.4, .6], [.46, .54])
    f3 = dev_mano('Cada penal es independiente con p = 0,45 constante: binomial n = 8, q = 0,55',
                  f'P(x ≤ 2) = {n(B.pmf(0, 8, .45))} + {n(B.pmf(1, 8, .45))} + {n(B.pmf(2, 8, .45))} = <b>{n(r["rec3"][1])}</b> → P(x ≥ 3) = 1 − {n(r["rec3"][1])} = <b>{n(r["rec3"][0])}</b>')
    f4 = dev_mano('2 coches por minuto → en 2 minutos λ = 4', f'P(5) = e<sup>−4</sup>·1024/120 = {n(math.exp(-4), 5)}·8,5333 = <b>{n(r["rec4"])}</b>')
    return hoja + desarrollo('Recuperatorio del 1º parcial', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


def p1_edades(r):
    g = r['eda']; s = r['eda2']
    filas = [
        ('1)', 'Población, muestra, unidad estadística, variable analizada', 'Población: todos los participantes · Muestra: los 80 · Unidad: cada participante · Variable: edad'),
        ('2)', 'La cantidad de participantes entre 30 y 35 años es de', '20'),
        ('3)', 'La cantidad de participantes menos que 40 años es de', '62'),
        ('4)', 'La proporción de participantes entre 40 y 45 años es', '0,15 (15 %)'),
        ('5)', 'La proporción de participantes menos que 45 años es', '0,925 (92,5 %)'),
        ('6)', 'La cantidad de participantes igual o más que 40 años es de', '18'),
        ('7)', 'La edad promedio de los participantes es de', '35 años'),
        ('8)', 'La media es', '35'),
        ('9)', 'El valor de la varianza es de', f'{n(g["v"], 2)} años²'),
        ('10)', 'Los desvíos de la variable analizada respecto a la media son de', f'{n(g["s"], 2)} años'),
    ]
    lst = ''.join(f'<div class="lst"><b>{a}</b> {b} {mi(cc)}</div>' for a, b, cc in filas)
    cv_s = 7.8 / 35
    lst += (f'<div class="lst"><b>11)</b> De un seminario comercial, se obtuvieron los siguientes datos, una media de 35 y una desviación estándar de 7.8</div>' +
            mano(f'CV = 7,8/35 = {pc(cv_s)} &gt; {pc(g["cv"])} → el seminario es menos homogéneo: los participantes de la tabla son más homogéneos'))
    hoja = ('<div class="hj dof">' + tabla_fq(('edades', 'participantes'), g['li'], g['ls'], g['f'], cols_mano(g, ('Mc', 'F')), total=g['n'], negrita=True) +
            lst.replace('<div class="lst">', '<div class="lst" style="font-size:10pt">', 10) +
            '<div class="ejt" style="text-decoration:none;font-weight:400">EJERCICIO 2</div>'
            '<div class="txt" style="margin-left:18pt">En una clase el total de varones es del 53%. Se sabe que, del total de varones, el 76% son diestros. Mientras que, del total de mujeres, el 28% son zurdas. Eligiendo un estudiante al azar calcule la probabilidad</div>' +
            it('a)', '<mark>Ser diestra, dado que es mujer</mark>', 'P(D/M) = 1 − 0,28 = <b>0,72</b>') +
            it('b)', '<mark>Ser zurdo, sabiendo que es varón</mark>', 'P(Z/V) = 1 − 0,76 = <b>0,24</b>') +
            it('c)', '<mark>Ser zurdo y varón</mark>', f'P(Z ∩ V) = 0,53·0,24 = <b>{n(s["VZ"])}</b>') +
            it('d)', '<mark>Ser mujer o diestra</mark>', f'P(M ∪ D) = 0,47 + {n(s["D"])} − 0,3384 = <b>{n(.47 + s["D"] - s["MD"])}</b>') +
            it('e)', '<mark>Ser diestro</mark>', f'P(D) = 0,4028 + 0,3384 = <b>{n(s["D"])}</b>') +
            '<div class="ejt" style="text-decoration:none;font-weight:400">EJERCICIO 3</div>'
            '<div class="txt" style="font-size:12.4pt">El 24% de los turistas que visitan una localidad serrana hacen reservas para realizar una excursión. Son seleccionados 10 turistas aleatoriamente, <mark>la probabilidad de que al menos 6 de ellos hagan la excursión es:</mark></div>' +
            mano(f'Binomial n = 10, p = 0,24: P(x ≥ 6) = <b>{n(r["eda3"])}</b>') +
            '<div class="ejt" style="text-decoration:none;font-weight:400">EJERCICIO 4</div>'
            '<div class="txt" style="font-size:12.4pt">Al aeropuerto de una ciudad arriban en promedio 3 aviones en 5 minutos. <mark>La probabilidad de que arriben más de 7 aviones en 10 minutos es:</mark></div>' +
            mano(f'Poisson λ = 6 en 10 min: P(x &gt; 7) = 1 − P(x ≤ 7) = <b>{n(r["eda4"])}</b>') +
            '<div class="ejt" style="text-decoration:none;font-weight:400">EJERCICIO 5</div>'
            '<div class="txt" style="font-size:12.4pt;font-weight:700">Varios test de inteligencia dieron una puntuación que sigue una ley normal con media 100 y desviación típica 15. a) <mark>Determinar el porcentaje de población que obtendría un coeficiente entre 95 y 110.</mark></div>' +
            mano(f'P(95 &lt; x &lt; 110) = Φ(0,67) − Φ(−0,33) = <b>{n(r["eda5"])} → {pc(r["eda5"])}</b>') + '</div>')
    f1 = dev_agrupados(g, ' años')
    f2 = tabla_prob(['Varón (V)', 'Mujer (M)'], ['Diestro (D)', 'Zurdo (Z)'], [[s['VD'], s['VZ']], [s['MD'], s['MZ']]], [.53, .47], [s['D'], 1 - s['D']])
    f3 = dev_mano('Cada turista reserva o no, independiente, con p = 0,24: binomial n = 10',
                  f'P(x ≥ 6) = P(6) + … + P(10) = 1 − P(x ≤ 5) = 1 − {n(B.cdf(5, 10, .24))} = <b>{n(r["eda3"])}</b>')
    f4 = dev_mano('3 aviones en 5 min → en 10 min λ = 6', f'P(x ≤ 7) = {n(PO.cdf(7, 6))} → P(x &gt; 7) = <b>{n(r["eda4"])}</b>')
    f5 = dev_mano('z<sub>1</sub> = (95 − 100)/15 = −0,33 · z<sub>2</sub> = (110 − 100)/15 = 0,67',
                  f'P = {n(fi(.67))} − {n(fi(-.33))} = <b>{n(r["eda5"])}</b> → el {pc(r["eda5"])} de la población')
    return hoja + desarrollo('Modelo de 1º parcial · edades de los participantes', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4), ('5', '', f5)])


def p1_horas(r):
    g = r['hor']; v = r['vot']
    hoja = ('<div class="hj dof"><div class="tdof" style="text-align:center">Primer parcial de Probabilidad y Estadística</div><div class="txt">Apellido y Nombre:</div>'
            '<div class="ejt" style="text-decoration:none">EJERCICIO Nº: 1</div><div class="txt"><u>En una clase hemos preguntado a los estudiantes las horas por semana que dedican al estudio</u></div>' +
            tabla_fq(('horas', 'estudiantes'), g['li'], g['ls'], g['f'], cols_mano(g, ('F', 'h', 'Mc'))) +
            '<div class="txt"><mark>Indicar la población, muestra, unidad estadística, variable analizada.</mark></div>' +
            mano('Población: los estudiantes de la clase · Muestra: los 30 encuestados · Unidad: cada estudiante · Variable: horas semanales de estudio') +
            it('a)', '<mark>Qué cantidad de alumnos dedican menos de 12 horas semanales para estudiar.</mark>', 'F<sub>4</sub> = <b>20</b> alumnos') +
            it('b)', '<mark>Qué cantidad de alumnos dedican entre 15 y 18 horas semanales para estudiar.</mark>', '<b>5</b> alumnos') +
            it('c)', '<mark>Que proporción de alumnos dedican 12 horas semanales o más para estudiar.</mark>', '10/30 = <b>0,3333</b> (33,33 %)') +
            it('d)', '<mark>Calcular e interpretar la media, mediana y la moda.</mark>', f'x̄ = {n(g["media"], 1)} h · Me = {n(g["me"], 3)} h · Mo = {n(g["mo"], 1)} h' + ATRAS) +
            it('e)', '<mark>Calcular el coeficiente de Pearson e interpretar el resultado.</mark>', f'As = (x̄ − Mo)/S = {n(g["As"], 2)}: casi simétrica, levemente asimétrica a la izquierda') +
            '<div class="ejt" style="text-decoration:none">EJERCICIO Nº: 2</div><div class="txt">Después de una elección reciente entre dos candidatos, una encuesta de salida registró el sexo y el voto de 100 electores seleccionados de manera aleatoria. Se sabe que el total de mujeres es del 52%.<br>'
            '<b>Del total de hombres, prefieren al candidato" A" el 62%.</b><br>Del total de mujeres, prefieren al candidato "B" el 49%<br>Calcular la probabilidad de:</div>' +
            it('a)', '<mark>Del candidato "B", sabiendo que el votante es hombre.</mark>', 'P(B/H) = 1 − 0,62 = <b>0,38</b>') +
            it('b)', '<mark><b>Del candidato "A", sabiendo que el votante es mujer</b></mark>', 'P(A/M) = 1 − 0,49 = <b>0,51</b>') +
            it('c)', '<mark>Del candidato "A" o que el votante sea hombre</mark>', f'P(A ∪ H) = {n(v["A"])} + 0,48 − 0,2976 = <b>{n(v["A"] + .48 - v["HA"])}</b>') +
            it('d)', '<mark>Del candidato "A" y que el votante sea hombre</mark>', f'P(A ∩ H) = 0,48·0,62 = <b>{n(v["HA"])}</b>') +
            it('e)', '<mark>Del candidato "A" y que el votante sea mujer</mark>', f'P(A ∩ M) = 0,52·0,51 = <b>{n(v["MA"])}</b>') +
            '<div class="ejt" style="text-decoration:none">EJERCICIO Nº: 3</div><div class="txt">Un examen consta de 10 preguntas en las que hay que contestar si o no. Suponiendo que a las personas que se les aplica no saben contestar a ninguna de las preguntas y, en consecuencia, contestan al azar. '
            '<mark>Calcular la probabilidad de obtener al menos cinco aciertos.</mark> Justifique su respuesta.</div>' +
            mano(f'Binomial n = 10, p = 0,5 (sí o no al azar): P(x ≥ 5) = <b>{n(r["hor3"])}</b>') +
            '<div class="ejt" style="text-decoration:none">EJERCICIO Nº: 4</div><div class="txt">Supongamos que el número de imperfecciones en un alambre delgado de cobre con una media de 0.9 imperfecciones por milímetro. Justifique su respuesta.</div>' +
            it('(a)', '<mark>Determine la probabilidad de 2 imperfecciones en un milímetro de alambre.</mark>', f'Poisson λ = 0,9: P(2) = <b>{n(r["hor4"][0])}</b>') +
            it('(b)', '<mark>Determine la probabilidad de más de 7 imperfecciones en 3 milímetros de alambre.</mark>', f'λ = 2,7: P(x &gt; 7) = <b>{n(r["hor4"][1])}</b>') +
            it('(c)', '<mark>Determine la probabilidad de al menos una imperfección en 2mm de alambre</mark>', f'λ = 1,8: P(x ≥ 1) = <b>{n(r["hor4"][2])}</b>') +
            '<div class="ejt" style="text-decoration:none">EJERCICIO Nº: 5</div><div class="txt">Una variable aleatoria que sigue la ley normal tiene una varianza de 9. Si la probabilidad de que tome un valor inferior a 53,5 es de 85,54 %. <mark>Cuál es la probabilidad de que un valor se encuentre entre 47.5 y 51.5</mark></div>' +
            mano(f'μ = {n(r["mu_h"], 2)} → P(47,5 &lt; x &lt; 51,5) = Φ(0,39) − Φ(−0,94) = <b>{n(r["p_h"])}</b>') + '</div>')
    f1 = dev_agrupados(g, ' h') + dev_mano(
        f'En promedio estudian {n(g["media"], 1)} h por semana; la mitad estudia menos de {n(g["me"], 2)} h y lo más frecuente es {n(g["mo"], 1)} h.',
        f'e) As = (9,9 − 10,2)/{n(g["s"], 3)} = <b>{n(g["As"], 2)}</b> ≈ 0, algo menor que 0')
    f2 = tabla_prob(['Hombre (H)', 'Mujer (M)'], ['A', 'B'], [[v['HA'], v['HB']], [v['MA'], v['MB']]], [.48, .52], [v['A'], 1 - v['A']])
    f3 = dev_mano('Cada respuesta al azar es un ensayo independiente con dos resultados y p = 0,5 constante: binomial n = 10',
                  f'P(x ≥ 5) = 1 − P(x ≤ 4) = 1 − {n(B.cdf(4, 10, .5))} = <b>{n(r["hor3"])}</b>')
    f4 = dev_mano('Imperfecciones al azar con un promedio constante por milímetro: Poisson, λ proporcional a la longitud',
                  f'a) P(2) = e<sup>−0,9</sup>·0,9²/2! = <b>{n(r["hor4"][0])}</b>',
                  f'b) λ = 3·0,9 = 2,7: P(x ≤ 7) = {n(PO.cdf(7, 2.7))} → P(x &gt; 7) = <b>{n(r["hor4"][1])}</b>',
                  f'c) λ = 2·0,9 = 1,8: P(x ≥ 1) = 1 − e<sup>−1,8</sup> = 1 − {n(math.exp(-1.8))} = <b>{n(r["hor4"][2])}</b>')
    f5 = dev_mano('σ = 3 · P(x &lt; 53,5) = 0,8554 → z = 1,06 → μ = 53,5 − 1,06·3 = <b>' + n(r['mu_h'], 2) + '</b>',
                  f'z<sub>1</sub> = (47,5 − {n(r["mu_h"], 2)})/3 = −0,94 · z<sub>2</sub> = (51,5 − {n(r["mu_h"], 2)})/3 = 0,39',
                  f'P = {n(fi(.39))} − {n(fi(-.94))} = <b>{n(r["p_h"])}</b>')
    return hoja + desarrollo('Modelo de 1º parcial · horas de estudio', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4), ('5', '', f5)])


def p1_fila1(r):
    pe, es = r['pes'], r['est']
    pesos = [61, 63, 61, 65, 67, 61, 63, 65, 66, 63]; alt = ['1,75', '1,70', '1,70', '1,80', '1,70', '1,80', '1,75', '1,70', '1,80', '1,75']
    tabla = ('<table class="fq" style="font-size:9.6pt"><tr><td class="izq">Peso (kg)</td>' + ''.join(f'<td>{x}</td>' for x in pesos) + '</tr>'
             '<tr><td class="izq">Estatura (m)</td>' + ''.join(f'<td>{x}</td>' for x in alt) + '</tr></table>')
    za, zb = r['fil_z']
    hoja = ('<div class="hj dof" style="font-size:10.8pt"><div style="display:grid;grid-template-columns:1fr auto 1fr;margin-bottom:10pt"><div>Nombre y apellido</div><div>1° Parcial de Probabilidad y estadística (Fila 1)</div><div style="text-align:right">Fecha:</div></div>' +
            '<div class="txt"><b>Ejercicio 1 (1 punto):</b> Se han tomado los pesos y alturas de un grupo de personas, obteniéndose los siguientes datos:</div>' + tabla +
            '<div class="txt"><mark>Calcula el coeficiente de variación y comentar cual serie de datos están más dispersos.</mark></div>' +
            mano(f'CV<sub>peso</sub> = {n(pe["s"], 3)}/{n(pe["m"], 1)} = {pc(pe["cv"])} · CV<sub>estatura</sub> = {n(es["s"], 4)}/{n(es["m"], 3)} = {pc(es["cv"])} → los <b>pesos</b> están más dispersos') +
            '<div class="txt"><b>Ejercicio 2 (1 punto):</b> La medición del corte de varillas sigue una ley normal, y se encontró que tiene una varianza de 25 cm<sup>2</sup>. Si la probabilidad de que tome un valor inferior a 72,5 cm es de 0,9429 <mark>¿cuál es la probabilidad de que tome un valor entre 65,80 cm a 56,13 cm?</mark></div>' +
            mano(f'μ = {n(r["mu_v"], 1)} cm → P(56,13 &lt; x &lt; 65,80) = Φ(0,24) − Φ(−1,69) = <b>{n(r["p_v"])}</b>') +
            '<div class="txt"><b>Ejercicio 3 (1 punto):</b> Disponiendo de 10 bolas verdes, 12 azules y 5 bolas rojas, se desea calcular la probabilidad de que:</div>' +
            it('1.', '<mark>Al sacar una bola y luego otra (sin reponer la primera) la primera sea verde y la otra roja</mark>', f'10/27 · 5/26 = 50/702 = <b>{n(r["bol"][0])}</b>') +
            it('2.', '<mark>Al sacar tres bolas, reponiendo cada una, la primera sea roja, la segunda verde y la tercera azul.</mark>', f'5/27 · 10/27 · 12/27 = 600/19683 = <b>{n(r["bol"][1])}</b>') +
            '<div class="txt"><b>Ejercicio 4 (1 punto):</b> El 30% de un determinado pueblo ve un concurso que hay en televisión. Desde el concurso se llama por teléfono a 10 personas del pueblo elegidas al azar. Calcular la probabilidad de que, entre las 10 personas, estuvieran viendo el programa:</div>' +
            it('1.', '<mark>Más de ocho personas</mark>', f'Binomial n = 10, p = 0,3: P(x &gt; 8) = P(9) + P(10) = <b>{n(r["tv"][0], 5)}</b>') +
            it('2.', '<mark>Algunas de las diez personas</mark>', f'P(x ≥ 1) = 1 − 0,7¹⁰ = <b>{n(r["tv"][1])}</b>') +
            '<div class="txt"><b>Ejercicio 5 (1 punto):</b> Si la probabilidad de que un individuo sufra una reacción por una inyección de un determinado suero, es 0.001, determinar la probabilidad de que de un total de 2000 individuos</div>' +
            it('1.', '<mark>exactamente 3</mark>', f'Poisson λ = 2000·0,001 = 2: P(3) = <b>{n(r["sue"][0])}</b>') +
            it('2.', '<mark>más de 2 individuos tengan reacción.</mark>', f'P(x &gt; 2) = 1 − P(x ≤ 2) = <b>{n(r["sue"][1])}</b>') +
            '<div class="txt"><b>Ejercicio 6 (2 puntos):</b> Se estima que el tiempo en horas que se necesita para memorizar un tema de Historia de la Filosofía es una variable aleatoria normal, cuya media y varianza se desconocen. '
            '<mark>Calcular la media y la desviación típica de esta distribución</mark> si se sabe que las tres cuartas partes de las estudiantes necesitan más de 3 horas y que el 5% necesita más de 6 horas para memorizarlo.</div>' +
            mano(f'μ = <b>{n(r["fil_mu"], 2)} h</b> · σ = <b>{n(r["fil_s"], 2)} h</b>' + ATRAS) +
            '<div class="txt"><b>Ejercicio 7 (1 punto):</b> En la distribución hipergeometrica las pruebas se efectúan <b>CON REEMPLAZO</b> cuando la <b>población es finita</b>, (en la distribución Binomial los eventos son independientes puesto que se trabaja <b>CON REEMPLAZO</b> en una <b>población finita</b>). V o F</div>' +
            mano('<b>F</b>: en la hipergeométrica se extrae SIN reemplazo de una población finita (las pruebas no son independientes); la binomial es la que trabaja con reemplazo') +
            '<div class="txt"><b>Ejercicio 8 (1 punto):</b> cuando usamos la desviación estándar, el valor de la variable asociado a la tendencia central, así como el correspondiente a la dispersión, se corresponderán con la unidad de medida original de la variable. V o F</div>' +
            mano('<b>V</b>: la desviación estándar está en la misma unidad que la variable (la varianza, en la unidad al cuadrado)') +
            '<div class="txt"><b>Ejercicio 9 (1 punto):</b> Las distribuciones de probabilidad, acorde a como sean las variables aleatorias, se clasifican en Continuas: Binomial, Hipergeométrica y Poisson o Discretas: Exponencial, Weibull y Normal</div>' +
            mano('<b>F</b>: está al revés. Discretas: binomial, hipergeométrica y Poisson · Continuas: exponencial, Weibull y normal') + '</div>')
    f1 = dev_mano(f'Peso: x̄ = 635/10 = {n(pe["m"], 1)} kg · Σ(x − x̄)² = {n(pe["sc"], 2)} → S = √({n(pe["sc"], 2)}/9) = {n(pe["s"], 3)} kg',
                  f'Estatura: x̄ = 17,45/10 = {n(es["m"], 3)} m · Σ(x − x̄)² = {n(es["sc"], 5)} → S = √({n(es["sc"], 5)}/9) = {n(es["s"], 4)} m',
                  'El CV no tiene unidades: permite comparar series medidas en kg y en m.')
    f2 = dev_mano('σ = 5 · P(x &lt; 72,5) = 0,9429 → z = 1,58 → μ = 72,5 − 1,58·5 = <b>' + n(r['mu_v'], 1) + ' cm</b>',
                  f'z<sub>1</sub> = (56,13 − 64,6)/5 = −1,69 · z<sub>2</sub> = (65,80 − 64,6)/5 = 0,24',
                  f'P = {n(fi(.24))} − {n(fi(-1.69))} = <b>{n(r["p_v"])}</b>')
    f3 = dev_mano('27 bolas · 1) sin reposición: P(V) · P(R/V) = 10/27 · 5/26 · 2) con reposición son independientes: P(R) · P(V) · P(A)')
    f4 = dev_mano(f'P(9) = C<sub>9</sub><sup>10</sup>·0,3⁹·0,7 = {n(B.pmf(9, 10, .3), 6)} · P(10) = 0,3¹⁰ = {n(B.pmf(10, 10, .3), 6)} → P(x &gt; 8) = <b>{n(r["tv"][0], 5)}</b>',
                  f'P(0) = 0,7¹⁰ = {n(B.pmf(0, 10, .3))} → P(x ≥ 1) = <b>{n(r["tv"][1])}</b>')
    f5 = dev_mano('n grande y p chico → Poisson con λ = n·p = 2',
                  f'P(3) = e<sup>−2</sup>·2³/3! = <b>{n(r["sue"][0])}</b> · P(x ≤ 2) = e<sup>−2</sup>(1 + 2 + 2) = {n(PO.cdf(2, 2))} → P(x &gt; 2) = <b>{n(r["sue"][1])}</b>')
    f6 = dev_mano(f'P(x &gt; 3) = 0,75 → P(x &lt; 3) = 0,25 → z = {n(za, 2)} → (3 − μ)/σ = {n(za, 2)}',
                  f'P(x &gt; 6) = 0,05 → P(x &lt; 6) = 0,95 → z = {n(zb, 3)} → (6 − μ)/σ = {n(zb, 3)}',
                  f'restando: 3 = ({n(zb, 3)} + {n(-za, 2)})·σ → σ = 3/{n(zb - za, 3)} = <b>{n(r["fil_s"], 3)} h</b>',
                  f'μ = 3 + {n(-za, 2)}·{n(r["fil_s"], 3)} = <b>{n(r["fil_mu"], 3)} h</b>')
    return hoja + desarrollo('Modelo de 1º parcial · Fila 1', [('1', '1', f1), ('2', '1', f2), ('3', '1', f3), ('4', '1', f4), ('5', '1', f5), ('6', '2', f6)])


def p1_consumo(r):
    g = r['kw']; s = r['cas']
    hoja = ('<div class="hj ari" style="font-size:10pt">' +
            c('1.', 'Se desea estudiar el consumo de energía eléctrica de las familias de la provincia de Córdoba. Para ello fueron seleccionadas 100 familias y se obtuvo la siguiente información:', items=[
              tabla_fq(('consumo en kw', 'cantidad de familias'), g['li'], g['ls'], g['f'], cols_mano(g, ('F', 'h', 'H', 'Mc'))),
              it('a)', '<mark>Identificar: Población, Muestra y Unidad Estadística</mark>', 'Población: las familias de la provincia de Córdoba · Muestra: las 100 familias seleccionadas · Unidad: cada familia'),
              it('b)', '<mark>Indicar tipo, simbología y valor de cada frecuencia:</mark>',
                 'f<sub>i</sub> absoluta (cantidad) · F<sub>i</sub> absoluta acumulada · h<sub>i</sub> = f<sub>i</sub>/n relativa · H<sub>i</sub> relativa acumulada: los valores, en la tabla'),
              it('c)', '<mark>¿Qué cantidad de familias tienen consumos comprendidos entre 250 y 300 KW?</mark>', '<b>7</b> familias'),
              it('d)', '<mark>¿Qué proporción de familias tienen consumos menores que 350 KW?</mark>', 'H<sub>4</sub> = <b>0,26</b>'),
              it('e)', '<mark>¿Qué cantidad de familias tienen consumos mayores ó iguales que 200 KW?</mark>', '100 − 2 = <b>98</b> familias'),
              it('f)', '<mark>¿Qué proporción de familias tienen consumos comprendidos entre 400 y 450 KW?</mark>', 'h<sub>6</sub> = <b>0,44</b>'),
              it('g)', '<mark>Calcular los valores de Media Aritmética, Mediana, Moda.</mark> Interpretar los valores obtenidos en función de la característica analizada.',
                 f'x̄ = {n(g["media"], 1)} kw · Me = {num(g["me"])} kw · Mo = {n(g["mo"], 2)} kw' + ATRAS),
              it('h)', 'Si para el consumo en la provincia de Córdoba se obtuvo una varianza de 3624,75 KW2 y para de la ciudad de Rosario se obtuvo una media de 340,75 KW y una desviación estándar de 20,4 KW. <mark>¿En cuál de las dos ciudades el consumo de energía es más homogéneo?</mark>',
                 f'CV<sub>Cba</sub> = √3624,75/374,5 = {pc(r["kw_cba"])} · CV<sub>Ros</sub> = 20,4/340,75 = {pc(r["kw_ros"])} → <b>Rosario</b>')]) +
            c('2.', 'En una población el 47% de los habitantes son varones. Del total de varones, el 21% son casados. Del total de mujeres, el 34% son casadas. Es seleccionado un habitante al azar:', items=[
              it('.', '<mark>Obtener la tabla de probabilidades</mark>', 'V ∩ C = 0,0987 · V ∩ NC = 0,3713 · M ∩ C = 0,1802 · M ∩ NC = 0,3498' + ATRAS),
              it('a)', '<mark>Calcular la probabilidad de que sea mujer, sabiendo que no es casada.</mark>', f'0,3498/{n(1 - s["C"])} = <b>{n(s["MN"] / (1 - s["C"]))}</b>'),
              it('b)', '<mark>Calcular la probabilidad de que sea mujer, sabiendo que es casada.</mark>', f'0,1802/{n(s["C"])} = <b>{n(s["MC"] / s["C"])}</b>'),
              it('c)', '<mark>Calcular la probabilidad de que sea varón, sabiendo que es casado.</mark>', f'0,0987/{n(s["C"])} = <b>{n(s["VC"] / s["C"])}</b>'),
              it('d)', '<mark>Calcular la probabilidad de que sea varón, sabiendo que no es casado.</mark>', f'0,3713/{n(1 - s["C"])} = <b>{n(s["VN"] / (1 - s["C"]))}</b>')]) +
            c('3.', 'En un centro comercial el 25% de los clientes que ingresan realizan por lo menos una compra. Son seleccionados 15 clientes al azar. Calcular la probabilidad de que: JUSTIFICAR', items=[
              it('a)', '<mark>Menos de 3 clientes realicen compras</mark>', f'Binomial n = 15, p = 0,25: P(x &lt; 3) = P(x ≤ 2) = <b>{n(r["kw3"][0])}</b>'),
              it('b)', '<mark>A lo sumo 6 clientes realicen compras</mark>', f'P(x ≤ 6) = <b>{n(r["kw3"][1])}</b>')]) +
            c('4.', 'En una distribución normal con una desviación estándar de 5,0 la probabilidad de que una observación elegida al azar exceda 21 es de 0,14. <mark>Encontrar la media de la distribución.</mark>',
              notas=[mano(f'P(x &lt; 21) = 0,86 → z = {n(r["kw_z"], 2)} → μ = 21 − {n(r["kw_z"], 2)}·5 = <b>{n(r["kw_mu"], 1)}</b>')]) + '</div>')
    f1 = dev_agrupados(g, ' kw') + dev_mano(
        f'g) En promedio una familia consume {n(g["media"], 1)} kw; la mitad consume menos de {num(g["me"])} kw y el consumo más frecuente es {n(g["mo"], 0)} kw.',
        f'x̄ &lt; Me &lt; Mo: asimetría negativa (muchas familias con consumo alto, pocas con consumo bajo).',
        f'h) La varianza de Córdoba es la de esta tabla calculada con n: Σ(Mc − x̄)²f<sub>i</sub>/100 = 3624,75 → σ = {n(math.sqrt(3624.75), 2)} kw')
    f2 = tabla_prob(['Varón (V)', 'Mujer (M)'], ['Casado (C)', 'No casado (NC)'], [[s['VC'], s['VN']], [s['MC'], s['MN']]], [.47, .53], [s['C'], 1 - s['C']])
    f3 = dev_mano('Cada cliente compra o no, independiente de los demás, con p = 0,25 constante: binomial n = 15',
                  f'a) P(0) + P(1) + P(2) = {n(B.pmf(0, 15, .25))} + {n(B.pmf(1, 15, .25))} + {n(B.pmf(2, 15, .25))} = <b>{n(r["kw3"][0])}</b>',
                  f'b) P(x ≤ 6) = <b>{n(r["kw3"][1])}</b> (tabla binomial acumulada, n = 15, p = 0,25)')
    f4 = dev_mano(f'P(x &gt; 21) = 0,14 → Φ(z) = 0,86 → z = {n(r["kw_z"], 2)} (Φ = {n(fi(r["kw_z"]))})',
                  f'{n(r["kw_z"], 2)} = (21 − μ)/5 → μ = 21 − {n(r["kw_z"] * 5, 1)} = <b>{n(r["kw_mu"], 1)}</b>')
    return hoja + desarrollo('Modelo de 1º parcial · consumo de energía', [('1', '', f1), ('2', '', f2), ('3', '', f3), ('4', '', f4)])


# ───────────────────────── 1º parcial por filas (otra comisión) ─────────────────────────
def p1_fila_a(r):
    hoja = ('<div class="hj ver">' + cab_ver(curso=True) +
            '<div class="titver">Primer Examen Parcial Probabilidad y Estadística<br>Fila 1</div>' +
            '<div class="txt">1- <mark>Indicar cual/cuales de las siguientes son variables discretas</mark></div>' +
            opciones([('Número de quejas de los clientes', 1), ('Estatura de una persona', 0), ('Número de empleados de una fábrica', 1), ('Cantidad de autos en un estacionamiento', 1),
                      ('Distancia entre ciudades', 0), ('Precios en el supermercado', 0), ('Cantidad de hijos que tiene una familia', 1), ('Número de productos defectuosos', 1)]) +
            '<div class="txt" style="margin-top:6pt">2- <mark>Los eventos mutuamente excluyentes son aquellos que:</mark></div>' +
            opciones([('Tienen la misma probabilidad de ocurrencia', 0), ('No tienen puntos muestrales en común', 1), ('Tiene todos los puntos muestrales en común.', 0), ('Comparten algunos puntos muestrales', 0)]) +
            '<div class="txt" style="margin-top:6pt">3- Suponga que tiene un espacio muestral con cinco resultados experimentales que son igualmente posibles: E1, E2, E3, E4 y E5. Sean los eventos A={E1, E2} B={E3,E4} C={E3, E5}. <mark>¿Cual de las siguientes afirmaciones es correcta?</mark></div>' +
            opciones([('A y C son mutuamente excluyentes', 1), ('B y C son mutuamente excluyentes', 0), ('A es complemento de B', 0), ('C es complemento de A', 0)]) +
            '<div class="txt" style="margin-top:6pt">4- <mark>Indicar cuál/es de los siguientes diagramas corresponde a eventos mutuamente excluyentes:</mark></div>' +
            '<div class="figs3">' + ''.join(f'<div>{cb(x)}{venn(t)}</div>' for t, x in (('sep', 1), ('dentro', 0), ('nada', 0))) + '</div>' +
            '<div class="txt" style="margin-top:6pt">5- <mark>Indicar cuál/es de los siguientes gráficos corresponde a la intersección de dos eventos</mark></div>' +
            '<div class="figs3">' + ''.join(f'<div>{cb(x)}{venn(t)}</div>' for t, x in (('dentro_b', 1), ('a_menos_b', 0), ('lente', 1), ('difsim', 0))) + '</div>' +
            '<div class="txt" style="margin-top:6pt">6- <mark>¿Qué tipo de asimetría tiene la distribución que se muestra en la imagen? Indicar a qué medidas descriptivas corresponden los valores indicados</mark></div>' +
            f'<div style="display:flex;align-items:center;gap:14pt;margin-left:20pt">{mano("Asimetría negativa<br>(a la izquierda):<br>x̄ &lt; Me &lt; Mo")}{curva_asim(-1, ("Media", "Mediana", "Moda"))}</div>' +
            '<div class="txt" style="margin-top:6pt">7- <mark>Si la mediana de una distribución vale 12 eso quiere decir</mark></div>' +
            opciones([('Que la mitad de la población es 12.', 0), ('Que hay 12 sujetos por debajo y 12 por encima.', 0), ('Que el 12% de la población está por debajo.', 0), ('Que hay la misma cantidad de datos por debajo de 12 como por encima.', 1)]) +
            '<div class="txt" style="margin-top:6pt">8.- <mark>El rango intercuartílico es:</mark></div>' +
            opciones([('La diferencia entre el tercer cuartil y el primero.', 1), ('La diferencia entre el primer cuartil y el segundo.', 0), ('El 25% superior menos el 25% inferior.', 0)]) +
            '<div class="txt" style="margin-top:6pt">9- <mark>Dos sucesos A y B se dice que son independientes cuando:</mark></div>' +
            opciones([('La probabilidad de A condicionada por B es igual a la probabilidad de A.', 1), ('La probabilidad de la unión es igual a la suma de las probabilidades.', 0), ('La intersección de A y B es el suceso imposible.', 0), ('A y B no pueden ocurrir simultáneamente.', 0)]) +
            c('10-', 'Diez ingenieros han solicitado un puesto administrativo en una empresa. Se seleccionará a cuatro de ellos como finalistas para el puesto. <mark>¿De cuántas maneras se puede hacer esta selección?</mark>',
              notas=[mano(f'No importa el orden: C<sub>4</sub><sup>10</sup> = 10!/(4!·6!) = <b>{math.comb(10, 4)}</b> maneras')]) +
            c('11-', 'Los pozos de petróleo perforados en la región A tienen una probabilidad de 0.2 de producir. Los pozos perforados en la región B tienen una probabilidad de 0.09. Se perfora un pozo en cada región. Suponga que los pozos producen de manera independiente. '
                     '<mark>a) ¿Cuál es la probabilidad de que ambos pozos produzcan? b) ¿Cuál es la probabilidad de que ninguno produzca? c) ¿Cuál es la probabilidad de que al menos uno produzca?</mark>',
              notas=[mano(f'a) 0,2·0,09 = <b>{n(r["pozo"][0], 3)}</b> &nbsp; b) 0,8·0,91 = <b>{n(r["pozo"][1], 3)}</b> &nbsp; c) 1 − 0,728 = <b>{n(r["pozo"][2], 3)}</b>')]) +
            c('12-', 'Se ha encontrado que el diámetro interior de una tuerca es de 1,275 cm y su desviación estándar es de 0,0125 cm de una muestra de 200 tuercas producidas. El cliente aceptara las tuercas que entren dentro de la tolerancia máxima que especifica en cuanto al diámetro, la cual oscila entre 1.26 a 1.29 cm, de no caer dentro de esta especificación se considera defectuosa. '
                     '<mark>A) Determinar el porcentaje de tuercas defectuosas producidas</mark>, suponiendo que los diámetros están distribuidos normalmente. <mark>B) Calcular el número de tuercas con medidas inferiores a 1,29 cm. C) Calcular el número de tuercas con medidas inferiores a 1,26 cm.</mark>',
              notas=[mano(f'A) 1 − {n(r["tu"][0])} = <b>{pc(1 - r["tu"][0])}</b> &nbsp; B) {n(r["tu"][1])}·200 ≈ <b>{round(r["tu"][1] * 200)}</b> &nbsp; C) {n(r["tu"][2])}·200 ≈ <b>{round(r["tu"][2] * 200)}</b>')]) +
            c('13-', 'Para el ingreso a Tokio por los juegos olímpicos se solicita el carnet sanitario para controlar la propagación del covid 19. En la pequeña delegación de 20 atletas de Taipei, 15 de ellos tienen la vacuna correspondiente. Si se extrae al azar sin reposición, los carnets de 4 empleados, '
                     '<mark>a) calcular la probabilidad de que tres o más de los carnets correspondan a atletas vacunados, b) calcular la probabilidad de que a lo sumo 1 de los carnet corresponda a atletas vacunados.</mark>',
              notas=[mano(f'Hipergeométrica N = 20, a = 15, n = 4: a) P(x ≥ 3) = <b>{n(r["carn"][0])}</b> &nbsp; b) P(x ≤ 1) = <b>{n(r["carn"][1])}</b>')]) +
            c('14-', 'Se ha encontrado que el diámetro interior de una tuerca es de 1,275 cm y su desviación estándar es de 0,0125 cm de una muestra de 200 tuercas producidas. El cliente aceptara las tuercas que entren dentro de la tolerancia máxima que especifica en cuanto al diámetro, la cual oscila entre 1.26 a 1.29 cm, de no caer dentro de esta especificación se considera defectuosa. '
                     '<mark>A) Determinar el porcentaje de tuercas defectuosas producidas</mark>, suponiendo que los diámetros están distribuidos normalmente. <mark>B) Calcular el número de tuercas con medidas inferiores a 1,29 cm. C) Calcular el número de tuercas con medidas inferiores a 1,26 cm.</mark>',
              notas=[mano(f'A) <b>{pc(1 - r["tu"][0])}</b> &nbsp; B) <b>{round(r["tu"][1] * 200)}</b> tuercas &nbsp; C) <b>{round(r["tu"][2] * 200)}</b> tuercas')]) + PIE + '</div>')
    f12 = dev_mano('z = (1,29 − 1,275)/0,0125 = 1,2 · z = (1,26 − 1,275)/0,0125 = −1,2',
                   f'P(1,26 &lt; x &lt; 1,29) = {n(fi(1.2))} − {n(fi(-1.2))} = {n(r["tu"][0])} aceptadas → defectuosas {n(1 - r["tu"][0])} = <b>{pc(1 - r["tu"][0])}</b>',
                   f'B) P(x &lt; 1,29) = {n(fi(1.2))} → {n(fi(1.2) * 200, 2)} ≈ <b>177</b> · C) P(x &lt; 1,26) = {n(fi(-1.2))} → {n(fi(-1.2) * 200, 2)} ≈ <b>23</b>')
    f13 = dev_mano('Sin reposición de una población chica (n/N = 20 %): hipergeométrica',
                   f'a) [C<sub>3</sub><sup>15</sup>·C<sub>1</sub><sup>5</sup> + C<sub>4</sub><sup>15</sup>] / C<sub>4</sub><sup>20</sup> = (455·5 + 1365)/4845 = 3640/4845 = <b>{n(r["carn"][0])}</b>',
                   f'b) [C<sub>0</sub><sup>15</sup>·C<sub>4</sub><sup>5</sup> + C<sub>1</sub><sup>15</sup>·C<sub>3</sub><sup>5</sup>] / 4845 = (5 + 150)/4845 = <b>{n(r["carn"][1])}</b>')
    return hoja + desarrollo('1º parcial · otra comisión · Fila 1', [('12', '', f12), ('13', '', f13)])


def p1_fila_b(r):
    hoja = ('<div class="hj ver">' + cab_ver() + '<div class="titver">Primer Examen Parcial Probabilidad y Estadística<br>Fila 2</div>' +
            '<div class="txt">1- &nbsp; <mark>Indicar cual/cuales de las siguientes son variables continuas</mark></div>' +
            opciones([('Número de quejas de los clientes', 0), ('Distancia entre ciudades', 1), ('Estatura de una persona', 1), ('Precios en el supermercado', 1),
                      ('Número de empleados de una fábrica', 0), ('Cantidad de hijos que tiene una familia', 0), ('Cantidad de autos en un estacionamiento', 0), ('Número de productos defectuosos', 0)], cols=2) +
            '<div class="txt" style="margin-top:6pt">2- &nbsp; <mark>¿Qué medida de posición se utiliza para describir un valor que se encuentra en el centro de un conjunto de datos ordenados?</mark></div>' +
            opciones([('Media aritmética', 0), ('Moda', 0), ('Mediana', 1), ('Rango', 0)], cols=2) +
            '<div class="txt" style="margin-top:6pt">3- &nbsp; <mark>¿Cuál de las siguientes afirmaciones describe mejor el gráfico de cajas?</mark></div>' +
            opciones([('Es un gráfico circular que muestra la distribución porcentual de categorías en un conjunto de datos.', 0), ('Es un gráfico de barras que muestra la importancia relativa de diferentes categorías.', 0),
                      ('Es un gráfico utilizado para representar la tendencia temporal de una variable.', 0), ('Es un gráfico que muestra la distribución de un conjunto de datos mediante cuartiles y valores atípicos.', 1)]) +
            '<div class="txt" style="margin-top:6pt">4- &nbsp; Supongamos que tenemos un espacio muestral con ocho resultados experimentales igualmente posibles: E1, E2, E3, E4, E5, E6, E7 y E8. Considere los eventos A={E1, E2, E3}, B={E4, E5, E6} y C={E5, E7}. <mark>¿Cuál de las siguientes afirmaciones es correcta?</mark></div>' +
            opciones([('A y B son excluyentes.', 1), ('A es el complemento de B.', 0), ('B y C son excluyentes.', 0), ('C es el complemento de A.', 0)], cols=2) +
            '<div class="txt" style="margin-top:6pt">5- &nbsp; Si los datos de una distribución tienen asimentría positiva, <mark>¿cuál de las siguientes medidas de tendencia central será mayor: la media aritmética o la mediana?</mark></div>' +
            opciones([('Media aritmética', 1), ('Ambas serán iguales', 0), ('Mediana', 0), ('No se puede determinar sin más información', 0)], cols=2) +
            '<div class="txt" style="margin-top:6pt">6- &nbsp; <mark>En cada uno de los siguientes diagramas expresar con símbolos que representa el área sombreada</mark></div>' +
            '<div class="figs3" style="gap:60pt">' + ''.join(f'<div style="flex-direction:column;align-items:center">{venn(t, 160, 80)}<span class="linea">{mi(x)}</span></div>' for t, x in (('lente', 'A ∩ B'), ('difsim', '(A ∪ B) − (A ∩ B)'))) + '</div>' +
            '<div class="txt" style="margin-top:6pt">7- &nbsp; <mark>El rango intercuartílico es:</mark></div>' +
            opciones([('La diferencia entre el tercer cuartil y el primero.', 1), ('La diferencia entre el primer cuartil y el segundo.', 0), ('El 25% superior menos el 25% inferior.', 0)]) +
            '<div class="txt" style="margin-top:6pt">8- &nbsp; <mark>Indicar cuál/es de los siguientes gráficos corresponde a la suma de dos eventos</mark></div>' +
            '<div class="figs3">' + ''.join(f'<div>{cb(x)}{venn(t)}</div>' for t, x in (('dentro_b', 0), ('union', 1), ('difsim', 0), ('lente', 0))) + '</div>' +
            '<div class="txt" style="margin-top:6pt">9- &nbsp; <mark>Si la mediana de una distribución vale 12 eso quiere decir</mark></div>' +
            opciones([('Que la mitad de la población es 12.', 0), ('Que el 12% de la población está por debajo.', 0), ('Que hay 12 datos por debajo y 12 por encima.', 0), ('Que hay la misma cantidad de datos por debajo de 12 como por encima.', 1)], cols=2) +
            '<div class="txt" style="margin-top:6pt">10- &nbsp; <mark>Dos sucesos A y B se dice que son independientes cuando:</mark></div>' +
            opciones([('La probabilidad de A condicionada por B es igual a la probabilidad de A.', 1), ('La intersección de A y B es el suceso imposible.', 0), ('La probabilidad de la unión es igual a la suma de las probabilidades.', 0), ('A y B no pueden ocurrir simultáneamente.', 0)], cols=2) +
            c('11-', 'Una empresa constructora emplea a dos ingenieros de ventas. El ingeniero 1 hace el trabajo de estimar costos en 60% de las cotizaciones solicitadas a la empresa. El ingeniero 2 hace lo mismo en 40% de las cotizaciones. Se sabe que la tasa de error para el ingeniero 1 es tal que la probabilidad de encontrar un error en su trabajo es 0.02; mientras que la probabilidad de encontrar un error en el trabajo del ingeniero 2 es 0.04. '
                     'Suponga que al revisar una solicitud de cotización se encuentra un error grave en la estimación de los costos. <mark>¿Qué ingeniero supondría usted que hizo los cálculos? Explique su respuesta y muestre todo el desarrollo.</mark>',
              notas=[mano(f'Bayes: P(I1/E) = {n(r["bay"][1])} · P(I2/E) = {n(r["bay"][2])} → lo más probable es que haya sido el <b>ingeniero 2</b>' + ATRAS)]) +
            c('12-', 'Suponga que, para un embarque muy grande de circuitos integrados, la probabilidad de que falle cualquiera de ellos es de 0.10. <mark>Calcule la probabilidad de que en una muestra aleatoria de 20 fallen, a lo sumo, 3 chips integrados.</mark>',
              notas=[mano(f'Binomial n = 20, p = 0,10: P(x ≤ 3) = <b>{n(r["chip"])}</b>')]) +
            c('13-', 'En la inspección de hojalata producida por un proceso electrolítico continuo, se identifican 0.2 imperfecciones en promedio por minuto. <mark>Determine las probabilidades de identificar a) una imperfección en 3 minutos, b) al menos dos imperfecciones en 5 minutos,</mark>',
              notas=[mano(f'Poisson: a) λ = 0,6: P(1) = <b>{n(r["hoj"][0])}</b> &nbsp; b) λ = 1: P(x ≥ 2) = <b>{n(r["hoj"][1])}</b>')]) +
            c('14-', 'La temperatura durante el mes de septiembre está distribuida normalmente con media 18,7°C y desviación estándar de 5°C. <mark>Calcular la probabilidad de que la temperatura durante septiembre: a) esté por encima de los 21°C. b) esté entre 15°C y 20°C</mark>',
              notas=[mano(f'a) P(z &gt; 0,46) = <b>{n(r["tem"][0])}</b> &nbsp; b) Φ(0,26) − Φ(−0,74) = <b>{n(r["tem"][1])}</b>')]) +
            formulas() + '</div>')
    pe, a, b_ = r['bay']
    f11 = (f'<table class="t"><tr><th></th><th>P(I)</th><th>P(E/I)</th><th>P(I ∩ E)</th><th>P(I/E)</th></tr>'
           f'<tr><th>Ing. 1</th><td>0,6</td><td>0,02</td><td>0,012</td><td>{n(a)}</td></tr><tr><th>Ing. 2</th><td>0,4</td><td>0,04</td><td>0,016</td><td>{n(b_)}</td></tr>'
           f'<tr><th>Total</th><td>1</td><td></td><td>{n(pe, 3)}</td><td>1</td></tr></table>') + dev_mano(
        f'P(E) = 0,6·0,02 + 0,4·0,04 = {n(pe, 3)} · P(I2/E) = 0,016/0,028 = {n(b_)} &gt; P(I1/E): aunque hace menos cotizaciones, se equivoca el doble')
    f12 = dev_mano(f'P(x ≤ 3) = 0,9²⁰ + 20·0,1·0,9¹⁹ + C<sub>2</sub><sup>20</sup>·0,1²·0,9¹⁸ + C<sub>3</sub><sup>20</sup>·0,1³·0,9¹⁷ = {n(B.pmf(0, 20, .1))} + {n(B.pmf(1, 20, .1))} + {n(B.pmf(2, 20, .1))} + {n(B.pmf(3, 20, .1))} = <b>{n(r["chip"])}</b>')
    f13 = dev_mano(f'a) λ = 0,2·3 = 0,6: P(1) = 0,6·e<sup>−0,6</sup> = <b>{n(r["hoj"][0])}</b> · b) λ = 0,2·5 = 1: P(x ≥ 2) = 1 − e<sup>−1</sup>(1 + 1) = <b>{n(r["hoj"][1])}</b>')
    f14 = dev_mano(f'a) z = (21 − 18,7)/5 = 0,46 → 1 − {n(fi(.46))} = <b>{n(r["tem"][0])}</b>',
                   f'b) z<sub>1</sub> = (15 − 18,7)/5 = −0,74 · z<sub>2</sub> = (20 − 18,7)/5 = 0,26 → {n(fi(.26))} − {n(fi(-.74))} = <b>{n(r["tem"][1])}</b>')
    return hoja + desarrollo('1º parcial · otra comisión · Fila 2', [('11', '', f11), ('12', '', f12), ('13', '', f13), ('14', '', f14)])


def p1_fila_c(r):
    hoja = ('<div class="hj ver" style="font-size:10.4pt">' +
            c('11-', 'Una compañía ha contratado a 15 nuevos empleados y debe asignar seis al turno matutino, cinco al vespertino y cuatro al nocturno. <mark>¿De cuántas maneras se puede hacer la asignación?</mark>',
              notas=[mano(f'15!/(6!·5!·4!) = <b>{r["asig"]:,}</b> maneras'.replace(',', '.'))]) +
            c('12-', 'Un lote de mil componentes contiene 300 que están defectuosos. Si se evalúa 3 componentes extraídos de a uno y sin reposición. Determinar: <mark>a) La probabilidad de que al menos uno sea defectuoso b) La probabilidad de que exactamente 2 sean defectuosos</mark>',
              notas=[mano(f'Hipergeométrica N = 1000, a = 300, n = 3: a) <b>{n(r["lote"][0])}</b> &nbsp; b) <b>{n(r["lote"][1])}</b>')]) +
            c('13-', 'La resistencia de una aleación de aluminio se distribuye normalmente con media de 10GPa y desviación estándar de 1.4 GPa. <mark>a) ¿Cuál es la probabilidad de que una muestra de esta aleación tenga resistencia mayor a 13 GPa? b) ¿Cuál es la probabilidad de que una muestra de esta aleación tenga una resistencia entre 7 y 9 GPa?</mark>',
              notas=[mano(f'a) P(z &gt; 2,14) = <b>{n(r["ale"][0])}</b> &nbsp; b) Φ(−0,71) − Φ(−2,14) = <b>{n(r["ale"][1])}</b>')]) +
            c('14-', 'Se está evaluando las reacciones adversas de una de las vacunas contra el covid 19 y se observó que 1 de cada 1000 personas presenta algún síntoma, determinar la probabilidad de que de un total de 2000 individuos <mark>a) exactamente 3 tengan alguna reacción y, b) más de 2 individuos tengan reacción.</mark>',
              notas=[mano(f'Poisson λ = 2: a) <b>{n(r["sue"][0])}</b> &nbsp; b) <b>{n(r["sue"][1])}</b>')]) +
            c('15-', 'Para ir a clase, un estudiante utiliza su auto el 75 % de los días, mientras que va en colectivo el resto de los días. Cuando utiliza su auto, llega tarde el 30 % de los días, mientras que si va en colectivo llega a tiempo el 15 % de los días. Elegido un día al azar: '
                     '<mark>a) Calcular la probabilidad de que el estudiante llegue tarde. b) Sabiendo que ha llegado a tiempo, ¿cuál es la probabilidad de que haya ido en colectivo? c) Sabiendo que ha llegado tarde ¿cuál es la probabilidad de que haya ido en auto?</mark>',
              notas=[mano(f'a) P(T) = <b>{n(r["auto"][0])}</b> &nbsp; b) P(C/aT) = <b>{n(r["auto"][1])}</b> &nbsp; c) P(A/T) = <b>{n(r["auto"][2])}</b>')]) +
            formulas(True) + '</div>')
    f12 = dev_mano(f'a) P(x ≥ 1) = 1 − P(0) = 1 − (700·699·698)/(1000·999·998) = 1 − {n(1 - r["lote"][0])} = <b>{n(r["lote"][0])}</b>',
                   f'b) P(2) = C<sub>2</sub><sup>300</sup>·C<sub>1</sub><sup>700</sup>/C<sub>3</sub><sup>1000</sup> = 44850·700/166 167 000 = <b>{n(r["lote"][1])}</b>',
                   f'(como n/N = 0,3 % se puede aproximar con la binomial p = 0,3: 1 − 0,7³ = 0,657 y 3·0,3²·0,7 = 0,189)')
    f13 = dev_mano(f'a) z = (13 − 10)/1,4 = 2,14 → 1 − {n(fi(2.14))} = <b>{n(r["ale"][0])}</b>',
                   f'b) z<sub>1</sub> = (7 − 10)/1,4 = −2,14 · z<sub>2</sub> = (9 − 10)/1,4 = −0,71 → {n(fi(-.71))} − {n(fi(-2.14))} = <b>{n(r["ale"][1])}</b>')
    f15 = (f'<table class="t"><tr><th></th><th>Tarde (T)</th><th>A tiempo (aT)</th><th>Total</th></tr><tr><th>Auto</th><td>0,225</td><td>0,525</td><td>0,75</td></tr>'
           f'<tr><th>Colectivo</th><td>0,2125</td><td>0,0375</td><td>0,25</td></tr><tr><th>Total</th><td>{n(r["auto"][0])}</td><td>{n(1 - r["auto"][0])}</td><td>1</td></tr></table>') + dev_mano(
        'En colectivo llega a tiempo el 15 % → tarde el 85 %: 0,25·0,85 = 0,2125',
        f'b) 0,0375/{n(1 - r["auto"][0])} = {n(r["auto"][1])} · c) 0,225/{n(r["auto"][0])} = {n(r["auto"][2])}')
    return hoja + desarrollo('1º parcial · otra comisión · otra fila (hoja de problemas)', [('12', '', f12), ('13', '', f13), ('15', '', f15)])


def p1_fila_d(r):
    hoja = ('<div class="hj ver" style="font-size:9.6pt">' + cab_ver() +
            c('12-', 'Suponga que, para un embarque muy grande de circuitos integrados, la probabilidad de que falle cualquiera de ellos es de 0.10. <mark>Calcule la probabilidad de que en una muestra aleatoria de 20 fallen, a lo sumo, 3 chips integrados.</mark>',
              notas=[mano(f'Binomial n = 20, p = 0,10: P(x ≤ 3) = <b>{n(r["chip"])}</b>')]) +
            c('13-', 'Se estima que 4000 de los 10,000 residentes con derecho al voto de una ciudad están en contra de un nuevo impuesto sobre las ventas. Si se seleccionan al azar 15 votantes y se les pide su opinión, <mark>¿cuál es la probabilidad de que a lo sumo 7 estén a favor del nuevo impuesto?</mark>',
              notas=[mano(f'6000 a favor: hipergeométrica N = 10 000, a = 6000, n = 15 (≈ binomial p = 0,6): P(x ≤ 7) = <b>{n(r["votos"])}</b>')]) +
            c('14-', 'El propietario de una farmacia local sabe que, en promedio, llegan a su farmacia 100 personas por hora.', items=[
              it('a)', '<mark>Calcule la probabilidad de que en un periodo determinado de 3 minutos nadie entre a la farmacia.</mark>', f'λ = 100·3/60 = 5: P(0) = e<sup>−5</sup> = <b>{n(r["farm"][0])}</b>'),
              it('b)', '<mark>Calcule la probabilidad de que en un periodo dado de 3 minutos entren más de 5 personas a la farmacia.</mark>', f'P(x &gt; 5) = 1 − P(x ≤ 5) = <b>{n(r["farm"][1])}</b>')]) +
            c('15-', 'Suponga que la fuerza que actúa en una columna que ayuda a soportar un edificio está normalmente distribuida con media de 15.0 kips y desviación estándar de 1.25 kips.¿Cuál es la probabilidad de que la fuerza', items=[
              it('a.)', '<mark>sea de menos de 18 kips?</mark>', f'z = 2,4: P = <b>{n(r["col"][0])}</b>'),
              it('b.)', '<mark>esté entre 9 y 12 kips?</mark>', f'z de −4,8 a −2,4: P = {n(fi(-2.4))} − {n(fi(-4.8))} = <b>{n(r["col"][1])}</b>')]) +
            formulas() + PIE + '</div>')
    f13 = dev_mano('Se eligen sin reposición, pero n/N = 15/10 000 es muy chico: la binomial con p = 6000/10 000 = 0,6 da casi lo mismo',
                   f'binomial: P(x ≤ 7) = {n(B.cdf(7, 15, .6))} · hipergeométrica exacta: {n(r["votos"])}')
    f14 = dev_mano('100 personas por hora → en 3 minutos (1/20 de hora) λ = 5',
                   f'P(x ≤ 5) = e<sup>−5</sup>(1 + 5 + 5²/2 + 5³/6 + 5⁴/24 + 5⁵/120) = {n(PO.cdf(5, 5))} → P(x &gt; 5) = <b>{n(r["farm"][1])}</b>')
    f15 = dev_mano('a) z = (18 − 15)/1,25 = 2,4 → Φ(2,4) = <b>0,9918</b>', 'b) z<sub>1</sub> = (9 − 15)/1,25 = −4,8 · z<sub>2</sub> = (12 − 15)/1,25 = −2,4 → 0,0082 − 0,0000 = <b>0,0082</b>')
    return hoja + desarrollo('1º parcial · otra comisión · otra fila (hoja de problemas)', [('13', '', f13), ('14', '', f14), ('15', '', f15)])


def p1_fila_e(r):
    hoja = ('<div class="hj ver" style="font-size:9.8pt">' + cab_ver() +
            c('12-', 'Un área de control del gobierno sospecha que algunas fábricas infringen los reglamentos federales contra la contaminación ambiental en lo que se refiere a la descarga de cierto tipo de producto. Veinte empresas están bajo sospecha pero no todas se pueden inspeccionar. Suponga que 3 de las empresas infringen los reglamentos.', items=[
              it('a)', '<mark>¿Cuál es la probabilidad de que si se inspeccionan 5 empresas no se encuentre ninguna infracción?</mark>', f'Hipergeométrica N = 20, a = 3, n = 5: P(0) = <b>{n(r["emp"][0])}</b>'),
              it('b)', '<mark>¿Cuál es la probabilidad de que la inspección de 5 empresas descubra a 2 que infringen el reglamento?</mark>', f'P(2) = <b>{n(r["emp"][1])}</b>')]) +
            c('13-', 'Suponga que, para un embarque muy grande de circuitos integrados, la probabilidad de que falle cualquiera de ellos es de 0.10. <mark>Calcule la probabilidad de que en una muestra aleatoria de 20 fallen, a lo sumo, 3 chips integrados.</mark>',
              notas=[mano(f'Binomial n = 20, p = 0,10: P(x ≤ 3) = <b>{n(r["chip"])}</b>')]) +
            c('14-', 'El propietario de una farmacia local sabe que, en promedio, llegan a su farmacia 100 personas por hora.', items=[
              it('a)', '<mark>Calcule la probabilidad de que en un periodo determinado de 3 minutos nadie entre a la farmacia.</mark>', f'λ = 5: P(0) = <b>{n(r["farm"][0])}</b>'),
              it('b)', '<mark>Calcule la probabilidad de que en un periodo dado de 3 minutos entren más de 5 personas a la farmacia.</mark>', f'P(x &gt; 5) = <b>{n(r["farm"][1])}</b>')]) +
            c('15-', 'Suponga que la fuerza que actúa en una columna que ayuda a soportar un edificio está normalmente distribuida con media de 15.0 kips y desviación estándar de 1.25 kips.¿Cuál es la probabilidad de que la fuerza', items=[
              it('c.)', '<mark>sea de más de 18 kips?</mark>', f'P(z &gt; 2,4) = 1 − 0,9918 = <b>{n(r["col"][2])}</b>'),
              it('d.)', '<mark>esté entre 10 y 12 kips?</mark>', f'z de −4 a −2,4: 0,0082 − 0,0000 = <b>{n(r["col"][3])}</b>')]) +
            formulas() + PIE + '</div>')
    f12 = dev_mano('Se inspeccionan sin reposición 5 de 20: hipergeométrica, a = 3 infractoras, N − a = 17',
                   f'a) C<sub>0</sub><sup>3</sup>·C<sub>5</sub><sup>17</sup>/C<sub>5</sub><sup>20</sup> = 6188/15 504 = <b>{n(r["emp"][0])}</b>',
                   f'b) C<sub>2</sub><sup>3</sup>·C<sub>3</sub><sup>17</sup>/C<sub>5</sub><sup>20</sup> = 3·680/15 504 = <b>{n(r["emp"][1])}</b>')
    f15 = dev_mano('c) z = (18 − 15)/1,25 = 2,4 → 1 − 0,9918 = <b>0,0082</b>', 'd) z<sub>1</sub> = (10 − 15)/1,25 = −4 · z<sub>2</sub> = −2,4 → Φ(−2,4) − Φ(−4) = 0,0082 − 0,00003 = <b>0,0082</b>')
    return hoja + desarrollo('1º parcial · otra comisión · otra fila (hoja de problemas)', [('12', '', f12), ('15', '', f15)])


# ───────────────────────── 2º parcial ─────────────────────────
PROPIEDADES = ('Insesgado: E(θ̂) = θ, su esperanza es el parámetro · Eficiente: entre los insesgados, el de menor varianza · '
               'Consistente: al crecer n se acerca al parámetro · Suficiente: usa toda la información de la muestra')
METODOS = ('Aleatorio simple (todos con la misma probabilidad; población homogénea y listada) · Sistemático (uno cada k = N/n desde un arranque al azar) · '
           'Estratificado (estratos homogéneos por dentro: proporcional u óptimo) · Por conglomerados (grupos naturales; se sortean grupos enteros)')


def p2_2022(r):
    ny = r['neyman']
    filas = ''.join(f'<tr><td>{e}</td><td>{nv}</td><td>{Nh}</td><td>{d}</td><td class="hm">{round(x)}</td></tr>'
                    for e, nv, Nh, d, x in zip(('I', 'II', 'III'), ('Bajo', 'Medio', 'Alto'), (450, 1050, 750), ('3,15', '2.10', '4,95'), ny))
    tabla = ('<table class="fq" style="font-size:10.4pt;width:96%"><tr><th class="izq">Estrato</th><th>Nivel de conocimientos de inglés</th><th>Muestra del Estrato</th><th>Desviación Estándar del Estrato</th><th class="hm">n<sub>h</sub></th></tr>' + filas + '</table>')
    hoja = ('<div class="hj dof">' +
            f'<div style="display:flex;align-items:center;gap:18pt;margin-bottom:10pt"><div>SEGUNDO PARCIAL DE PROBABILIDAD Y ESTADISTICA AÑO 2022</div><div class="utnlogo" style="margin:0"><img src="{SP.escudo_uri()}"><b>UTN</b><span>FACULTAD<br>REGIONAL<br>CÓRDOBA</span></div></div>' +
            '<div class="txt">1)</div><div class="txt">Una población de estudiantes se encuentra dividida de acuerdo al nivel de conocimientos de ingles. Se necesita hacer una muestra de 150 alumnos.</div>'
            '<div class="txt" style="text-align:center"><mark>Realice un detalle de los tamaños de las muestras según el muestreo más apropiado.</mark></div>' + tabla +
            mano('Estratificado con afijación óptima (Neyman): los estratos tienen tamaños y desviaciones distintos → n<sub>h</sub> = n·N<sub>h</sub>σ<sub>h</sub>/ΣN<sub>h</sub>σ<sub>h</sub>: <b>29, 45 y 76</b>' + ATRAS) +
            '<div class="txt" style="margin-top:8pt">2)</div><div class="txt"><mark>Calcular el error de estimación</mark>, sabiendo que se opera con un 95% de confianza en una muestra de 16 datos, arrojando una media de 7,5 y una varianza de 3,3489</div>' +
            mano(f'σ desconocida y n chica → t de Student: E = t<sub>15; 0,025</sub>·S/√n = 2,131·1,83/4 = <b>{n(r["e22"])}</b>') +
            '<div class="txt" style="margin-top:8pt">3)</div><div class="txt"><mark>Calcular el intervalo de confianza de la varianza poblacional</mark> con un nivel de significación del 90 % , tomando una muestra de 29 datos y una varianza de 9</div>' +
            mano(f'Chi cuadrado, 28 gl, confianza 90 %: <b>{n(r["iv22"][0], 3)} &lt; σ² &lt; {n(r["iv22"][1], 3)}</b>' + ATRAS) +
            '<div class="txt" style="margin-top:8pt">4)</div><div class="txt">Se ha comprobado que la concentración promedio de zinc que se saca del agua de un río a partir de una muestra de mediciones de zinc en 36 sitios diferentes es de 2.6 gramos por mililitro. '
            '<mark>Encontrar los intervalos de confianza del 95% y 99% para la concentración media de zinc en el río</mark>, suponiendo que la desviación típica de la población es 0.3.</div>' +
            mano(f'σ conocida → z: 95 %: <b>{n(r["zn"][0], 3)} &lt; μ &lt; {n(r["zn"][1], 3)}</b> · 99 %: <b>{n(r["zn"][2], 3)} &lt; μ &lt; {n(r["zn"][3], 3)}</b>') +
            '<div class="txt" style="margin-top:8pt">5)</div><div class="txt">Una marca de nueces afirma que, como máximo, el 6% de las nueces están vacías. Se eligieron 300 nueces al azar y se detectaron 21 vacías.</div>' +
            it('a)', '<mark>Con un nivel de significación del 1%, ¿se puede aceptar la afirmación de la marca?</mark>',
               f'H<sub>0</sub>: p ≤ 0,06 · H<sub>1</sub>: p &gt; 0,06 · z = {n(r["nue_z"], 2)} &lt; 2,33 → no se rechaza: <b>se acepta</b> la afirmación' + ATRAS) +
            it('b)', 'Si se mantiene el porcentaje muestral de nueces que están vacías y 1-α = 0.95, <mark>¿qué tamaño muestral se necesitaría para estimar la proporción de nueces con un error menor del 1% por ciento?</mark>',
               f'n = z²·p̂·q̂/E² = 1,96²·0,07·0,93/0,01² = {n(r["nue_n"], 1)} → <b>n = {math.ceil(r["nue_n"])}</b> nueces') +
            '<div class="txt" style="margin-top:10pt;font-size:12pt">6) <mark>Propiedad de los estimadores, enumerarlos y definirlos.</mark></div>' + mano(PROPIEDADES) + '</div>')
    ns = r['ns']
    f1 = (f'<table class="t"><tr><th>estrato</th><th>N<sub>h</sub></th><th>σ<sub>h</sub></th><th>N<sub>h</sub>·σ<sub>h</sub></th><th>n<sub>h</sub> óptima</th><th>n<sub>h</sub> proporcional</th></tr>'
          + ''.join(f'<tr><td>{e}</td><td>{Nh}</td><td>{d}</td><td>{n(x, 1)}</td><td>{n(y, 2)} → {round(y)}</td><td>{round(p)}</td></tr>'
                    for e, Nh, d, x, y, p in zip(('I', 'II', 'III'), (450, 1050, 750), ('3,15', '2,10', '4,95'), ns, ny, r['prop']))
          + f'<tr><td>Σ</td><td>2250</td><td></td><td>{n(sum(ns), 1)}</td><td>150</td><td>150</td></tr></table>') + dev_mano(
        'La afijación óptima le da más muestra al estrato más disperso (el Alto) que la proporcional; si las desviaciones fueran parecidas, alcanzaría la proporcional.')
    f3 = dev_mano(f'gl = 28 · χ²<sub>0,95</sub> = {n(chi(28, .95), 3)} · χ²<sub>0,05</sub> = {n(chi(28, .05), 3)} (tabla χ², 28 gl)',
                  f'(n − 1)S²/χ²<sub>sup</sub> &lt; σ² &lt; (n − 1)S²/χ²<sub>inf</sub> → 252/{n(chi(28, .95), 3)} &lt; σ² &lt; 252/{n(chi(28, .05), 3)} → <b>{n(r["iv22"][0], 3)} &lt; σ² &lt; {n(r["iv22"][1], 3)}</b>')
    f4 = dev_mano('σ<sub>x̄</sub> = σ/√n = 0,3/6 = 0,05',
                  f'95 %: z = 1,96 → E = 0,098 → ({n(r["zn"][0], 3)} ; {n(r["zn"][1], 3)}) · 99 %: z = 2,575 → E = 0,129 → ({n(r["zn"][2], 3)} ; {n(r["zn"][3], 3)})',
                  'Con más confianza el intervalo es más ancho.')
    f5 = dev_mano('p̂ = 21/300 = 0,07 · prueba unilateral derecha, α = 0,01 → z<sub>crít</sub> = 2,33',
                  f'σ<sub>p</sub> = √(0,06·0,94/300) = {n(math.sqrt(.06 * .94 / 300))} → z = (0,07 − 0,06)/{n(math.sqrt(.06 * .94 / 300))} = <b>{n(r["nue_z"], 2)}</b>',
                  f'{n(r["nue_z"], 2)} &lt; 2,33: cae en la zona de no rechazo; la diferencia con el 6 % no es significativa.')
    return hoja + desarrollo('2º parcial 2022', [('1', '', f1), ('3', '', f3), ('4', '', f4), ('5', '', f5)])


def p2_modelo1(r):
    hoja = ('<div class="hj dof" style="font-size:11.4pt">' +
            c('1.', 'Se piensa que el tiempo medio que está en paro un tipo de profesional de un determinado sector es de 13.5 meses. Para contrastar esta hipótesis al nivel de significación frente a la alternativa (que no es cierto) se tomó una muestra de 45 profesionales que estuvieron en paro en ese sector y se obtuvo una media de 17,2 meses y una desviación típica de 15,3 meses. '
                    '<mark>Compruebe si se rechaza o acepta dicha hipótesis.</mark> Nivel de significación del 5%',
              notas=[mano(f'H<sub>0</sub>: μ = 13,5 · H<sub>1</sub>: μ ≠ 13,5 · z = {n(r["m1_z"], 2)} y |z| &lt; 1,96 → <b>no se rechaza</b> H<sub>0</sub>' + ATRAS)]) +
            c('2.', 'El tiempo utilizado en la atención al paciente sigue una distribución Normal. Para conocer el tiempo medio empleado en este servicio, se han recogido 20 observaciones que han tardado, en minutos, x̄ = 34 y S=2.3. , con una confianza del 95%, <mark>calcule el intervalo de confianza de la media poblacional del tiempo de atención</mark>',
              notas=[mano(f't<sub>19</sub> = 2,093 · E = {n(r["m1_e2"], 3)} → <b>{n(34 - r["m1_e2"], 2)} &lt; μ &lt; {n(34 + r["m1_e2"], 2)}</b> minutos')]) +
            c('3.', 'Para estimar la dispersión del peso de los huevos en una tienda se tomó una muestra de 15 huevos, y se obtuvieron los siguientes resultados (en gramos).<br>62, 57, 70, 58, 59, 67, 65, 69, 55, 57, 60, 54, 72, 66, 77<br>'
                    'Con un coeficiente de confianza de 95% <mark>construye un intervalo de confianza para la varianza de los huevos de esa tienda.</mark> Se sabe que la varianza muestral es de 51.19223',
              notas=[mano(f'χ² con 14 gl: <b>{n(r["m1_iv"][0], 2)} &lt; σ² &lt; {n(r["m1_iv"][1], 2)}</b> g²' + ATRAS)]) +
            c('4.', 'En un establecimiento dedicado a la elaboración de alimentos para aves, se afirma que su producto aumenta el peso promedio de las aves en 30 gr. diarios. En una muestra de 9 aves tomadas al azar, se obtuvo un aumento promedio de 35gr. con desviación de 3,04 gr. <mark>Estimar el mayor error de confianza al 95% para el verdadero aumento promedio</mark>',
              notas=[mano(f'E = t<sub>8; 0,025</sub>·S/√n = 2,306·3,04/3 = <b>{n(r["m1_e4"], 2)} g</b>')]) +
            c('5.', '<mark>Calcular el error de estimación</mark>, sabiendo que se opera con un 98% de confianza en una muestra de 16 datos, arrojando una media de 7,5 y una varianza de 3,3489',
              notas=[mano(f'E = t<sub>15; 0,01</sub>·S/√n = 2,602·1,83/4 = <b>{n(r["m1_e5"], 3)}</b>')]) +
            c('6.', '<mark>Propiedad de los estimadores, enumerarlos y definirlos.</mark>', notas=[mano(PROPIEDADES)]) +
            c('7.', '<mark>En un grafico de control si se observan ciclos que se debería hacer.</mark>',
              notas=[mano('Los ciclos son un patrón no aleatorio: el proceso está fuera de control aunque los puntos estén dentro de los límites. Hay que buscar la causa asignable (turnos, operarios, temperatura, mantenimiento) y eliminarla')]) +
            c('8.', '<mark>Explicar los métodos para seleccionar muestras</mark>', notas=[mano(METODOS)]) + '</div>')
    mh, vh = r['hue']
    f1 = dev_mano('n = 45 &gt; 30 → se usa z con S en lugar de σ · bilateral, α = 0,05 → ±1,96',
                  f'z = (17,2 − 13,5)/(15,3/√45) = 3,7/{n(15.3 / math.sqrt(45), 3)} = <b>{n(r["m1_z"], 3)}</b>',
                  f'−1,96 &lt; {n(r["m1_z"], 2)} &lt; 1,96: el valor cae en la zona de aceptación; la diferencia no es significativa al 5 %.')
    f2 = dev_mano(f'E = 2,093·2,3/√20 = 2,093·{n(2.3 / math.sqrt(20), 4)} = {n(r["m1_e2"], 3)} → 34 ± {n(r["m1_e2"], 3)}')
    f3 = dev_mano(f'Σx = 948 → x̄ = 948/15 = {n(mh, 1)} g · Σ(x − x̄)² = {n(vh * 14, 1)} → S² = {n(vh * 14, 1)}/14 = <b>{n(vh, 4)}</b> g²',
                  f'χ²<sub>14; 0,975</sub> = {n(chi(14, .975), 3)} · χ²<sub>14; 0,025</sub> = {n(chi(14, .025), 3)} · (n − 1)S² = {n(vh * 14, 1)}',
                  f'{n(vh * 14, 1)}/{n(chi(14, .975), 3)} &lt; σ² &lt; {n(vh * 14, 1)}/{n(chi(14, .025), 3)} → {n(r["m1_iv"][0], 2)} &lt; σ² &lt; {n(r["m1_iv"][1], 2)} → σ entre {n(math.sqrt(r["m1_iv"][0]), 2)} y {n(math.sqrt(r["m1_iv"][1]), 2)} g')
    return hoja + desarrollo('Modelo de 2º parcial · 1', [('1', '', f1), ('2', '', f2), ('3', '', f3)])


def p2_modelo2(r):
    e2 = r['m2_e2']
    hoja = ('<div class="hj dof" style="font-size:11.4pt">' +
            c('1.', 'Los resultados de una muestra seleccionada al azar de las calificaciones obtenidas por los 120 estudiantes de una academia de opositores en un examen ha sido media=35 puntos varianza=25 puntos El director de la academia establece que la media alcanzada por sus alumnos supera los 40 puntos. <mark>Contraste la hipótesis a un nivel de significación del 1 %.</mark>',
              notas=[mano(f'H<sub>0</sub>: μ ≤ 40 · H<sub>1</sub>: μ &gt; 40 · z = {n(r["m2_z"], 2)} &lt; 2,33 → <b>no se rechaza</b> H<sub>0</sub>: no se puede afirmar que supere los 40' + ATRAS)]) +
            c('2.', 'De una población con distribución normal se tomó una muestra de 4 observaciones, con una media de 10,975 y una varianza de 1,4825. <mark>Encuentre un intervalo de confianza del 90% para la media muestral.</mark>',
              notas=[mano(f'Para la media poblacional, t<sub>3; 0,05</sub> = 2,353: <b>{n(10.975 - e2, 3)} &lt; μ &lt; {n(10.975 + e2, 3)}</b>' + ATRAS)]) +
            c('3.', 'Una agencia de alquiler de automóviles necesita estimar el número medio de kilómetros diarios que realiza su flota de automóviles; a tal fin, a lo largo de varios días, se anotan los recorridos de cien vehículos de su flota y obtiene que la media muestral es de 165km/día y que la desviación muestral es 6km/día. <mark>Hallar un intervalo de confianza al 90 % para la varianza de dicha distribución</mark>',
              notas=[mano(f'χ² con 99 gl: <b>{n(r["m2_iv"][0], 2)} &lt; σ² &lt; {n(r["m2_iv"][1], 2)}</b> (km/día)²' + ATRAS)]) +
            c('4.', 'En un establecimiento dedicado a la elaboración de alimentos para aves, se afirma que su producto aumenta el peso promedio de las aves en 30 gr. diarios. En una muestra de 9 aves tomadas al azar, se obtuvo un aumento promedio de 35gr. con desviación de 3,04 gr. <mark>Estimar el mayor error de confianza al 99% para el verdadero aumento promedio</mark>',
              notas=[mano(f'E = t<sub>8; 0,005</sub>·S/√n = 3,355·3,04/3 = <b>{n(r["m2_e4"], 2)} g</b>')]) +
            c('5.', '<mark>Calcular el error de estimación</mark>, sabiendo que se opera con un 99% de confianza en una muestra de 16 datos, arrojando una media de 7,5 y una varianza de 3,3489',
              notas=[mano(f'E = t<sub>15; 0,005</sub>·S/√n = 2,947·1,83/4 = <b>{n(r["m2_e5"], 3)}</b>')]) +
            c('6.', '<mark>Propiedad de los estimadores, enumerarlos y definirlos.</mark>', notas=[mano(PROPIEDADES)]) +
            c('7.', 'En un gráfico de control si se observa que las mediciones se encuentran cerca del límite central de control de calidad, <mark>que se debería hacer.</mark>',
              notas=[mano('Si todos los puntos se pegan a la línea central, la variabilidad bajó o los subgrupos mezclan fuentes distintas: revisar cómo se arman los subgrupos y recalcular los límites con los datos nuevos')]) +
            c('8.', '<mark>Explicar los métodos para seleccionar muestras</mark>', notas=[mano(METODOS)]) + '</div>')
    f1 = dev_mano('n = 120 grande → z · S = √25 = 5 · unilateral derecha, α = 0,01 → z<sub>crít</sub> = 2,33',
                  f'z = (35 − 40)/(5/√120) = −5/{n(5 / math.sqrt(120), 4)} = <b>{n(r["m2_z"], 2)}</b>',
                  'Muy por debajo de 2,33 (la media muestral ni siquiera supera 40): se acepta H<sub>0</sub>.')
    f2 = dev_mano(f'S = √1,4825 = {n(math.sqrt(1.4825), 4)} · n = 4 → 3 gl · 90 % → t<sub>0,05</sub> = 2,353',
                  f'E = 2,353·{n(math.sqrt(1.4825), 4)}/2 = {n(e2, 3)} → 10,975 ± {n(e2, 3)}')
    f3 = dev_mano(f'gl = 99 · χ²<sub>0,95</sub> = {n(chi(99, .95), 3)} · χ²<sub>0,05</sub> = {n(chi(99, .05), 3)} · (n − 1)S² = 99·36 = 3564',
                  f'3564/{n(chi(99, .95), 3)} &lt; σ² &lt; 3564/{n(chi(99, .05), 3)} → {n(r["m2_iv"][0], 2)} &lt; σ² &lt; {n(r["m2_iv"][1], 2)} → σ entre {n(math.sqrt(r["m2_iv"][0]), 2)} y {n(math.sqrt(r["m2_iv"][1]), 2)} km/día')
    return hoja + desarrollo('Modelo de 2º parcial · 2', [('1', '', f1), ('2', '', f2), ('3', '', f3)])


def p2_modelo3(r):
    e = r['m3_e']
    hoja = ('<div class="hj dof" style="font-size:11.6pt">' +
            '<div class="txt"><b>1. Suponiendo que la producción de trigo por hectárea es una variable aleatoria con distribución normal, sabiendo que en 25 fincas elegidas al azar se produjeron de media 3200 kg por ha, y la desviación típica fue de 40 kg por ha, calcular:</b></div>' +
            it('<b>a)</b>', '<b><mark>Intervalo de confianza al 95% de la producción media de trigo por ha.</mark></b>', f't<sub>24</sub> = 2,064 · E = {n(e, 3)} → <b>{n(3200 - e, 2)} &lt; μ &lt; {n(3200 + e, 2)}</b> kg/ha') +
            it('<b>b)</b>', '<b><mark>Intervalo de confianza al 95% de la varianza.</mark></b>', f'χ² con 24 gl: <b>{n(r["m3_iv"][0], 2)} &lt; σ² &lt; {n(r["m3_iv"][1], 2)}</b>' + ATRAS) +
            '<div class="txt" style="margin-top:10pt"><b>2. La edad de los miembros de una determinada asociación sigue una distribución N (μ, σ). Sabemos que la distribución de las medias de las edades en muestras de tamaño 36 tiene como media 52 años y como desviación típica 0,5. <mark>Calcule el intervalo de confianza para la media aritmética .</mark></b></div>' +
            mano('σ<sub>x̄</sub> = 0,5 (ya es el error estándar) · al 95 %: 52 ± 1,96·0,5 → <b>51,02 &lt; μ &lt; 52,98</b> años') +
            '<div class="txt" style="margin-top:8pt;font-size:12.4pt">3. Una fábrica tiene una máquina que produce piezas para un coche con una alta precisión. Sin embargo, se tiene la sospecha de que se ha desviado y ahora fabrica las piezas con una varianza superior a 8 mm<sup>2</sup>. Para refutar esta suposición, se analiza una muestra de 25 piezas y su varianza muestral es de 9,1 mm<sup>2</sup>. <mark>¿Se puede rechazar la hipótesis inicial con un nivel de significación α=0,05?</mark></div>' +
            mano(f'H<sub>0</sub>: σ² ≤ 8 · H<sub>1</sub>: σ² &gt; 8 · χ² = 24·9,1/8 = {n(r["m3_chi"], 1)} &lt; {n(chi(24, .95), 3)} → <b>no se rechaza</b> H<sub>0</sub>') +
            '<div class="txt" style="margin-top:8pt;font-size:12.4pt">4. <mark>Tipos de muestreos, cuando se utiliza cada uno</mark></div>' +
            mano('Aleatorio simple: población homogénea y con listado completo · Sistemático: listado ordenado, se toma uno cada k · Estratificado: población con grupos distintos entre sí y homogéneos por dentro · Conglomerados: población dispersa en grupos naturales parecidos entre sí (barrios, cursos)') +
            '<div class="txt" style="margin-top:8pt;font-size:12.4pt">5. <mark>Diferencia entre consistencia y eficiencia</mark></div>' +
            mano('Consistencia: al aumentar n, el estimador se acerca al parámetro (su error tiende a 0). Eficiencia: entre los estimadores insesgados, es el de menor varianza. Una mira el tamaño de muestra; la otra compara estimadores con el mismo n') + '</div>')
    f1 = dev_mano(f'a) σ desconocida, n = 25 → t con 24 gl: t<sub>0,025</sub> = 2,064 · E = 2,064·40/√25 = {n(e, 3)} → 3200 ± {n(e, 3)}',
                  f'b) χ²<sub>24; 0,975</sub> = {n(chi(24, .975), 3)} · χ²<sub>24; 0,025</sub> = {n(chi(24, .025), 3)} · (n − 1)S² = 24·1600 = 38 400',
                  f'38 400/{n(chi(24, .975), 3)} &lt; σ² &lt; 38 400/{n(chi(24, .025), 3)} → {n(r["m3_iv"][0], 2)} &lt; σ² &lt; {n(r["m3_iv"][1], 2)} → σ entre {n(math.sqrt(r["m3_iv"][0]), 2)} y {n(math.sqrt(r["m3_iv"][1]), 2)} kg/ha')
    f3 = dev_mano('Prueba unilateral derecha sobre la varianza: χ² = (n − 1)S²/σ₀² con 24 gl',
                  f'χ²<sub>crít</sub> (α = 0,05, 24 gl) = {n(chi(24, .95), 3)} · χ²<sub>obs</sub> = 218,4/8 = {n(r["m3_chi"], 1)}',
                  f'{n(r["m3_chi"], 1)} &lt; {n(chi(24, .95), 3)}: no hay evidencia de que la varianza haya subido de 8 mm².')
    return hoja + desarrollo('Modelo de 2º parcial · 3', [('1', '', f1), ('3', '', f3)])


# ───────────────────────── armado ─────────────────────────
def guardar(paginas, destino, titulo, chromium, tmp):
    import pymupdf
    final = pymupdf.open()
    for i, cuerpo in enumerate(paginas):
        crudo = os.path.join(tmp, f'p{i}.pdf')
        SP.a_pdf_largo(cuerpo, crudo, chromium, CSS)
        final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')


EXAMENES = (
    ('p1', 'parcial-2022-resuelto', 'Probabilidad y Estadística · 1º parcial 2022 (resuelto)', (p1_2022,)),
    ('p1', 'parcial-2023-resuelto', 'Probabilidad y Estadística · 1º parcial 2023 (resuelto)', (p1_2023,)),
    ('p1', 'recuperatorio-resuelto', 'Probabilidad y Estadística · Recuperatorio del 1º parcial (resuelto)', (p1_recuperatorio,)),
    ('p1', 'modelos-de-parcial-resueltos', 'Probabilidad y Estadística · Modelos de 1º parcial (resueltos)', (p1_edades, p1_horas, p1_fila1, p1_consumo)),
    ('p1', 'parcial-por-filas-resuelto', 'Probabilidad y Estadística · 1º parcial por filas, otra comisión (resuelto)', (p1_fila_a, p1_fila_b, p1_fila_c, p1_fila_d, p1_fila_e)),
    ('p2', 'parcial-2022-resuelto', 'Probabilidad y Estadística · 2º parcial 2022 (resuelto)', (p2_2022,)),
    ('p2', 'modelos-de-parcial-resueltos', 'Probabilidad y Estadística · Modelos de 2º parcial (resueltos)', (p2_modelo1, p2_modelo2, p2_modelo3)),
)


def main():
    r = cuentas()
    comprobar(r)
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fns in EXAMENES:
            if filtro and filtro not in parte + '/' + nombre: continue
            guardar([fn(r) for fn in fns], os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
