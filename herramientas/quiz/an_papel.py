#!/usr/bin/env python3
"""Análisis Numérico (22): piezas comunes de los exámenes «en papel» (la hoja de la cátedra pasada en limpio y la
resolución a mano encima, con el desarrollo abajo de la línea punteada). Lo usan an_p1.py (1º parcial), an_p2.py
(cuestionarios en papel), an_p3.py (3º parcial) y an_finales.py.
Gráficos: señales (tramos, rampas, exponenciales e impulsos) y espectros en SVG; en negro si son de la hoja y en
azul si son de la resolución.
"""
import os, sys, tempfile
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-numerico')
AZUL = '#1d4ed8'

CSS = """
.an { font-family: Carlito, Calibri, sans-serif; font-size: 11.2pt; line-height: 1.32; color: #111; }
.an .cab { border: .8pt solid #555; padding: 2pt 6pt; display: grid; grid-template-columns: 1fr auto auto; column-gap: 26pt; align-items: end; font-size: 10.6pt; }
.an .cab .d { font-weight: 700; font-style: italic; }
.an .alu { display: grid; grid-template-columns: 26pt 1fr auto auto; column-gap: 12pt; align-items: center; margin: 6pt 0 3pt;
           border-bottom: .8pt solid #555; padding-bottom: 2pt; font-size: 10.8pt; }
.an .alu img { width: 20pt; }
.an .alu.se { grid-template-columns: 1fr auto auto; }
.an .alu span { text-decoration: underline; }
.an .alu span.l { min-width: 110pt; } .an .alu span.c { min-width: 60pt; }
.an .temas { font-style: italic; font-size: 10.4pt; margin: 3pt 0 4pt 12pt; }
.an .temas u { font-style: italic; }
.an .nota { border: .8pt solid #555; padding: 1pt 5pt; font-size: 10.4pt; font-style: italic; margin-bottom: 9pt; }
.an .crit { font-style: italic; font-size: 10.2pt; margin: 0 0 8pt; }
.an .ej { margin: 0 0 8pt 10pt; break-inside: avoid; }
.an .ej > p { margin: 0 0 2pt; padding-left: 20pt; text-indent: -20pt; }
.an .ej > p > b.n { display: inline-block; width: 20pt; text-indent: 0; font-weight: 400; }
.an .it { margin: 2pt 0 2pt 20pt; padding-left: 16pt; text-indent: -16pt; }
.an .ej > p.sub, .an .sub { margin: 2pt 0 1pt 20pt; padding-left: 0; text-indent: 0; }
.an .fm { margin: 3pt 0 3pt 20pt; }
.an .fm.c { text-align: center; margin-left: 0; }
.an .fig { margin: 3pt 0 3pt 20pt; }
.an .fig.c { text-align: center; margin-left: 0; }
.m { font-family: 'Liberation Serif', 'Times New Roman', serif; font-style: italic; white-space: nowrap; font-size: 1.06em; }
.m .r { font-style: normal; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 1pt; text-indent: 0; line-height: 1.15; }
.fr > span:first-child { border-bottom: .8pt solid currentColor; padding: 0 2pt; } .fr > span:last-child { padding: 0 2pt; }
.an .mano.r { margin: 1pt 0 3pt 36pt; font-size: 14.5pt; }
.an .mano.r .fr { font-size: .92em; }
.dev .c .mano { margin: 2pt 0 3pt; font-size: 14pt; }
.dev .c .mano .fr { font-size: .9em; }
.dev .rot { font-family: Mano; color: #1d4ed8; font-weight: 700; font-size: 14pt; margin: 4pt 0 0; }
.figs { display: flex; gap: 10pt; align-items: flex-start; flex-wrap: wrap; }
.figs > div { text-align: center; }
.figs .pie { font-family: Mano; color: #1d4ed8; font-size: 13pt; margin-top: -2pt; }
table.tm { border-collapse: collapse; margin: 3pt 0; font-family: Mano; color: #1d4ed8; font-size: 13pt; line-height: 1.05; }
table.tm td, table.tm th { border: .9pt solid rgba(29, 78, 216, .55); padding: 1pt 6pt; text-align: center; white-space: nowrap; }
table.tm th { font-weight: 700; }
table.tm td.hl { background: #fde68a; }
.mk { background: #fde68a; }
.box { border: 1.3pt solid #1d4ed8; border-radius: 3pt; padding: 0 3pt; }
"""


# ───────────────────────── piezas de texto ─────────────────────────
def F(n, d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def m(t): return f'<span class="m">{t}</span>'
def mano(t): return f'<div class="mano r">{t}</div>'
def dev_mano(*lineas): return '<div class="mano">' + '<br>'.join(lineas) + '</div>'
def rot(t): return f'<div class="rot">{t}</div>'
def box(t): return f'<span class="box">{t}</span>'
ATRAS = ' <span class="atras">(sigue atrás)</span>'


NOTA_55 = 'Para aprobar el presente examen se deberá alcanzar, como mínimo, un 55% de la evaluación.'
NOTA_68 = NOTA_55 + ' Para alcanzar una nota de 7(siete) se deberá obtener 68%.'


def cab(examen, fecha, tema='', temas='', nota=NOTA_55, curso=True, catedra='Cátedra de Análisis Numérico', crit=None, escudo=True):
    """encabezado de la cátedra: el recuadro, el escudo (si la hoja lo trae) con nombre, legajo y curso, los temas y la nota"""
    h = (f'<div class="an"><div class="cab"><div>UTN – FRC – Ingeniería en Sistemas de Información<br>{catedra}</div>'
         f'<div class="d">{examen}{" – " + fecha if fecha else ""}</div><div class="d">{tema}</div></div>'
         f'<div class="alu{"" if escudo else " se"}">{f"<img src={chr(34)}{SP.escudo_uri()}{chr(34)}>" if escudo else ""}<div>Nombre y Apellido:</div><div>Legajo:<span class="l">&nbsp;</span></div>'
         f'<div>{"Curso:" if curso else ""}<span class="c">&nbsp;</span></div></div>')
    if temas: h += f'<div class="temas"><u>Temas</u>: {temas}</div>'
    if crit: h += f'<div class="crit"><u>Criterios de Evaluación</u>: {crit}</div>'
    if nota: h += f'<div class="nota"><b>NOTA</b>: {nota}</div>'
    return h


def ej(n, texto, *partes):
    """una consigna: el número con su texto y lo que sigue (fórmulas, figuras, ítems y la respuesta a mano)"""
    return f'<div class="ej"><p><b class="n">{n})</b>{texto}</p>' + ''.join(partes) + '</div>'


def fm(t, centro=False): return f'<div class="fm{" c" if centro else ""}">{t}</div>'
def fig(svg, centro=True): return f'<div class="fig{" c" if centro else ""}">{svg}</div>'
def it(t): return f'<div class="it">{t}</div>'


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


def tabla(enc, filas, resaltar=()):
    """tabla escrita a mano; resaltar: índices de fila a pintar"""
    h = '<table class="tm"><tr>' + ''.join(f'<th>{e}</th>' for e in enc) + '</tr>'
    for i, f in enumerate(filas):
        cl = ' class="hl"' if i in resaltar else ''
        h += '<tr>' + ''.join(f'<td{cl}>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def figs(*pares):
    """varios gráficos en fila, cada uno con su rótulo abajo: figs((svg, 'a) x(t)'), ...)"""
    return '<div class="figs">' + ''.join(f'<div>{s}<div class="pie">{p}</div></div>' for s, p in pares) + '</div>'


def n4(v, d=4):
    """número con coma decimal y d decimales (como en la hoja)"""
    s = f'{v:.{d}f}'.replace('-', '−')
    return s.replace('.', ',')


# ───────────────────────── gráficos ─────────────────────────
def senal(tramos=(), imps=(), xr=(-5, 5), yr=(-1, 3), ancho=300, alto=None, mano=True, ticks=None, yticks=None, rot_x='t', rot_y=None,
          eje_y=0, punteadas=True, textos=(), lineas=()):
    """tramos: (t0, t1, f) con f(t) vectorizada (o un número); imps: (t, área, rótulo) dibujados como flechas.
    Los saltos entre tramos se dibujan con una línea vertical. mano=True: azul y letra a mano; False: negro (hoja)."""
    (x0, x1), (y0, y1) = xr, yr
    alto = alto or max(70, ancho * .42)
    ex = ancho / (x1 - x0); ey = alto / (y1 - y0)
    X = lambda t: (t - x0) * ex; Y = lambda v: (y1 - v) * ey
    col = AZUL if mano else '#111'
    fam = 'Mano' if mano else 'Carlito'
    fs = 13.5 if mano else 8.5
    tfs = 11.5 if mano else 7.5
    s = (f'<svg viewBox="-16 -8 {ancho + 30} {alto + 24}" width="{ancho + 30}" xmlns="http://www.w3.org/2000/svg" '
         f'font-family="{fam}" fill="{col}">')
    _MID[0] += 1; mid = f'pf{_MID[0]}'
    s += f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker></defs>'
    gris = '#64748b' if mano else '#111'
    s += (f'<g stroke="{gris}" stroke-width=".8"><line x1="0" y1="{Y(0):.1f}" x2="{ancho}" y2="{Y(0):.1f}"/>'
          f'<line x1="{X(eje_y):.1f}" y1="{alto}" x2="{X(eje_y):.1f}" y2="0"/></g>')
    s += f'<text x="{ancho + 3}" y="{Y(0) + 4:.1f}" font-size="{fs}" fill="{gris}">{rot_x}</text>'
    if rot_y: s += f'<text x="{X(eje_y) + 4:.1f}" y="6" font-size="{fs}">{rot_y}</text>'
    for t in (ticks if ticks is not None else []):
        tv, tl = (t if isinstance(t, tuple) else (t, fmt(t)))
        s += (f'<line x1="{X(tv):.1f}" y1="{Y(0) - 2:.1f}" x2="{X(tv):.1f}" y2="{Y(0) + 2:.1f}" stroke="{gris}" stroke-width=".7"/>'
              f'<text x="{X(tv):.1f}" y="{Y(0) + tfs + 3:.1f}" font-size="{tfs}" text-anchor="middle" fill="{gris}">{tl}</text>')
    for t in (yticks if yticks is not None else []):
        tv, tl = (t if isinstance(t, tuple) else (t, fmt(t)))
        s += (f'<line x1="{X(eje_y) - 2:.1f}" y1="{Y(tv):.1f}" x2="{X(eje_y) + 2:.1f}" y2="{Y(tv):.1f}" stroke="{gris}" stroke-width=".7"/>'
              f'<text x="{X(eje_y) - 4:.1f}" y="{Y(tv) + 3:.1f}" font-size="{tfs}" text-anchor="end" fill="{gris}">{tl}</text>')
    ant = None
    for t0, t1, f in tramos:
        ts = np.linspace(t0, t1, 160)
        vs = np.full_like(ts, float(f)) if np.isscalar(f) else np.asarray(f(ts), dtype=float)
        vs = np.clip(vs, y0 - (y1 - y0), y1 + (y1 - y0))
        pts = ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in zip(ts, vs))
        s += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.4"/>'
        # salto al empezar el tramo (desde el final del anterior o desde 0)
        v_ini = vs[0]; v_prev = ant[1] if ant is not None and abs(ant[0] - t0) < 1e-9 else 0.0
        if abs(v_ini - v_prev) > 1e-6:
            s += f'<line x1="{X(t0):.1f}" y1="{Y(v_prev):.1f}" x2="{X(t0):.1f}" y2="{Y(v_ini):.1f}" stroke="{col}" stroke-width="1.2"/>'
        ant = (t1, vs[-1])
        nxt = [tr for tr in tramos if abs(tr[0] - t1) < 1e-9]
        if not nxt and abs(vs[-1]) > 1e-6 and t1 < x1:
            s += f'<line x1="{X(t1):.1f}" y1="{Y(vs[-1]):.1f}" x2="{X(t1):.1f}" y2="{Y(0):.1f}" stroke="{col}" stroke-width="1.2"/>'
    for t, a, r in imps:
        s += f'<line x1="{X(t):.1f}" y1="{Y(0):.1f}" x2="{X(t):.1f}" y2="{Y(a):.1f}" stroke="{col}" stroke-width="1.6" marker-end="url(#{mid})"/>'
        if r: s += f'<text x="{X(t) + 3:.1f}" y="{Y(a) + (-3 if a >= 0 else 11):.1f}" font-size="{fs}">{r}</text>'
    for (a, b), (c, d) in lineas:
        s += f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="{gris}" stroke-width=".7" stroke-dasharray="3 2"/>'
    for (tx, ty), txt in textos:
        s += f'<text x="{X(tx):.1f}" y="{Y(ty):.1f}" font-size="{fs}">{txt}</text>'
    return s + '</svg>'


_MID = [0]


def fmt(v):
    if abs(v - round(v)) < 1e-9: return str(int(round(v))).replace('-', '−')
    return f'{v:g}'.replace('.', ',').replace('-', '−')


# ───────────────────────── comprobaciones numéricas ─────────────────────────
def conv_num(x, h, t, imps_h=(), lim=(-40, 40), n=400001):
    """(x * h)(t) numérica: x y h funciones vectorizadas; imps_h: (t0, área) de los impulsos de h"""
    tau = np.linspace(lim[0], lim[1], n); d = tau[1] - tau[0]
    out = []
    for tt in np.atleast_1d(t):
        v = np.sum(x(tau) * h(tt - tau)) * d
        for t0, a in imps_h: v += a * x(np.array([tt - t0]))[0]
        out.append(v)
    return np.array(out)


def u(t): return (np.asarray(t) >= 0).astype(float)


def igual(a, b, tol=2e-3, que=''):
    a, b = np.asarray(a, dtype=complex), np.asarray(b, dtype=complex)
    err = np.max(np.abs(a - b))
    assert err < tol, f'{que}: diferencia {err}'


# ───────────────────────── PDF ─────────────────────────
def guardar(paginas, destino, titulo, chromium=None):
    """una página del alto justo por examen (o por parte, si el examen va en hojas separadas)"""
    import pymupdf
    chromium = chromium or A.chromium()
    final = pymupdf.open()
    with tempfile.TemporaryDirectory() as tmp:
        for i, cuerpo in enumerate(paginas):
            crudo = os.path.join(tmp, f'p{i}.pdf')
            SP.a_pdf_largo(cuerpo, crudo, chromium, CSS)
            final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')
