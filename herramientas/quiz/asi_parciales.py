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
/* 2º parcial conceptual 2022 */
.hj table.af.gr th { background: #d9d9d9; }
.hj .par { display: flex; gap: 10pt; align-items: center; margin-left: 22pt; }
.hj .par table.af { margin-left: 0; width: 100%; }
.hj table.pt { border-collapse: collapse; font-family: Verdana, 'DejaVu Sans', sans-serif; font-size: 9pt; line-height: 1.2; }
.hj table.pt td, .hj table.pt th { border: .9pt solid #000; padding: 2pt 5pt; font-weight: 400; vertical-align: middle; }
.hj table.pt td:first-child { width: 205pt; white-space: nowrap; } .hj table.pt td.r { width: 150pt; text-align: center; } .hj table.pt .mi { font-size: 19pt; }
.hj ul.ers { list-style: none; margin: 2pt 0 2pt 44pt; padding: 0; }
.hj ul.ers li { margin: 3pt 0; } .hj ul.ers li::before { content: '•'; margin-right: 10pt; }
.hj ul.ers .ln { display: inline-block; width: 210pt; border-bottom: 1.2pt dotted #000; } .hj ul.ers .mi { font-size: 14.5pt; }
.hj ul.bul { margin: 2pt 0 2pt 60pt; padding: 0; } .hj ul.bul li { margin: 1pt 0; }
/* 2º parcial práctico 2022 (nieve) */
.hj .caso5 h3 { font-family: Arimo, Arial, 'Liberation Sans', sans-serif; font-style: italic; font-size: 13.5pt; margin: 4pt 0 6pt; }
.hj .caso5 p { margin: 0; text-indent: 26pt; text-align: justify; font-size: 11.8pt; line-height: 1.34; }
.hj table.nv { border-collapse: collapse; width: 100%; margin: 3pt 0 5pt; font-family: Arimo, Arial, 'Liberation Sans', sans-serif; font-size: 10.6pt; line-height: 1.15; }
.hj table.nv th, .hj table.nv td { border: .8pt solid #000; padding: 1.5pt 4pt; text-align: left; vertical-align: top; }
.hj table.nv th { font-weight: 700; }
.rf { columns: 2; column-gap: 18pt; } .rf > div { break-inside: avoid; margin-bottom: 5pt; }
.rf b { font-weight: 400; text-decoration: underline; }
/* 2º parcial 2023 · 2K6 (ALLCELULAR) */
.hj.ac { font-family: Verdana, 'DejaVu Sans', sans-serif; font-size: 9.4pt; line-height: 1.3; }
.hj .cab6 { display: grid; grid-template-columns: 27% 46% 27%; align-items: center; border-bottom: .8pt solid #000; padding-bottom: 6pt; margin-bottom: 8pt; }
.hj .cab6 .uni { text-align: center; font-size: 5.6pt; line-height: 1.25; } .hj .cab6 .uni img { width: 15pt; display: block; margin: 0 auto 2pt; }
.hj .cab6 .t { text-align: center; font-family: Carlito, Calibri, sans-serif; font-size: 13.5pt; line-height: 1.25; } .hj .cab6 .t b { font-size: 14pt; }
.hj .cab6 .d { font-size: 7.4pt; line-height: 1.45; }
.hj .alu6 { display: grid; grid-template-columns: 1fr 120pt; border: .9pt solid #000; margin: 2pt 0 10pt; font-size: 9pt; }
.hj .alu6 span { padding: 4pt 6pt; } .hj .alu6 span + span { border-left: .9pt solid #000; }
.hj.ac p { margin: 0 0 7pt; text-align: justify; }
.hj.ac h3.ce { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11pt; margin: 2pt 0 4pt; }
.hj.ac ul.pd { margin: 0; padding-left: 10pt; list-style: none; } .hj.ac ul.pd li::before { content: '•'; margin-right: 5pt; }
.hj.ac .fono { float: left; margin: 2pt 10pt 2pt 0; }
.hj.ac h4 { font-size: 12pt; text-decoration: underline; margin: 14pt 0 8pt; }
.hj.ac ol.c6 { margin: 0; padding-left: 26pt; } .hj.ac ol.c6 > li { margin: 0 0 8pt; text-align: justify; }
.hj.ac ol.c6 ol { list-style: upper-alpha; padding-left: 16pt; margin: 2pt 0; } .hj.ac ol.c6 ol li { margin: 2pt 0; }
.hj.ac .cx { display: inline-flex; align-items: center; gap: 4pt; font-size: 10pt; letter-spacing: .2pt; }
.hj.ac .cx i { display: inline-block; width: 11pt; height: 11pt; border: .9pt solid #000; position: relative; font-style: normal; }
.hj.ac .cx i .mi { position: absolute; left: 1pt; top: -6pt; font-size: 19pt; }
.hj.ac .rel { display: grid; grid-template-columns: 46% 54%; border: .8pt solid #666; padding: 8pt; margin: 6pt 0; font-size: 10pt; }
.hj.ac .rel table { border-collapse: collapse; width: 92%; align-self: center; } .hj.ac .rel td, .hj.ac .rel th { border: .8pt solid #000; padding: 2pt 3pt; font-size: 8.4pt; text-align: left; }
.hj.ac .rel th { font-size: 10pt; text-align: center; } .hj.ac .rel .bx { border: .8pt solid #666; padding: 3pt 8pt; margin: 4pt 0; text-align: center; }
.hj.ac .pie6 { display: flex; justify-content: space-between; border-top: .7pt solid #000; margin-top: 16pt; padding-top: 2pt; font-size: 8pt; }
.hj.ac .pie6 small { display: block; font-size: 5pt; }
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


def pie_conceptual(hoja, de, ciclo='2019', turno='Tarde'):
    return f'<div class="pie3"><span>Ciclo lectivo {ciclo}</span><span>Turno: {turno}</span><span>Hoja: {hoja} de {de}</span><small>F0025-W-201102</small></div>'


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


# ═════════════════════════ 2º parcial conceptual 2022 · 2K10 · 19/10/2022 (3 hojas) ═════════════════════════
def p2c_figura():
    """el fragmento del diagrama de casos de uso de la consigna 2.3, como viene impreso"""
    D = Dibujo(250, 236, mano=False)
    D.casos_de_uso([('s', 196, 112, 'Sistema de Notificación Mail'), ('i', 196, 206, 'Interesado')],
                   [('c3', 64, 30, '3. Registrar interesado', 52), ('c2', 64, 112, '2. Registrar solicitud de alquiler de stand', 56),
                    ('cp', 64, 200, 'Registrar pago de alquiler de stand', 52)],
                   [('c3', 'c2', 'ext'), ('c2', 's', 'asoc>'), ('i', 'c2', 'asoc>'), ('i', 'cp', 'asoc>')], ry=20, tam=7.6)
    return D.svg(250)


def p2c_relacion(actores, casos, rel, w, h):
    D = Dibujo(w, h)
    D.casos_de_uso(actores, casos, rel, ry=24, tam=14)
    return f'<div class="fig" style="margin:2pt 0 6pt">{D.svg(w)}</div>'


def p2c_hojas():
    cab = lambda h, p=False: cab_conceptual('2° Parcial Conceptual', '2K10', '19/10/2022', h, 3, p)
    pie = lambda h: pie_conceptual(h, 3, '2022', 'Noche')
    gr = lambda filas, col='V-F': tabla_af(filas, col).replace('<table class="af">', '<table class="af gr">', 1)
    h1 = (cab(1, True)
          + '<h2 class="sec">1. &nbsp;Elicitación de Requerimientos <span>(19 pts.)</span></h2>'
          + sub('1.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', '10 pts')
          + gr([('En el proceso de Elicitación debe elegirse una fuente específica de información a la cual recurrir.', 'F'),
                ('Para una fuente de información puede existir más de una técnica de elicitación a aplicar', 'V'),
                ('El resultado de la Elicitación es la lista de requerimientos.', 'V'),
                ('Como resultado de la Elicitación se elabora -entre otras posibilidades- un modelo de casos de uso.', 'F'),
                ('La Elicitación produce las entradas para el proceso de especificación.', 'V')])
          + '<div class="sub" style="font-weight:400"><span class="nro">1.2.</span>Marcar con una <b>X</b> la/las respuesta/s según lo solicitado</div>'
          + f'<div class="preg" style="margin-left:52pt">Indique cuáles de las siguientes constituyen “{mk("Técnicas de Elicitación")}” en la actividad de Elicitación de Requerimientos: <span style="font-weight:400;font-style:normal">(4 Pts.)</span></div>'
          + gr([('Modelado de la solución actual.', ''), ('Observación del funcionamiento del sistema de software actual.', 'X'),
                ('Entrevista a usuarios del nivel jerárquico.', 'X'), ('Adquirir el conocimiento sobre el trabajo de la competencia', '')], 'X')
          + f'<div class="sub" style="font-weight:400;font-style:italic"><span class="nro" style="font-style:normal">1.3.</span>¿Cuál de las siguientes afirmaciones es/son <b><u>{mk("incorrecta/s")}</u></b>? <span style="font-style:normal">(5 Pts.)</span></div>'
          + gr([('Las entrevistas es una técnica para aplicar de manera grupal', 'X'),
                ('El cuestionario es una técnica que conviene aplicar cuando las personas sobre las que se aplicará están geográficamente dispersas.', ''),
                ('El estudio de documentación permite analizar los datos a través de estudio de reportes, documentos y otros formularios', ''),
                ('La observación es una actividad de indagación y exploración de las actividades y documentos de la organización', 'X'),
                ('La observación es una técnica que se puede aplicar a software funcionando.', '')], 'X')
          + '<h2 class="sec">2. &nbsp;Especificación de Requerimientos <span>( 65 pts.)</span></h2>'
          + sub('2.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', ' 4 pts.')
          + gr([('Los requerimientos se deben especificar en un único nivel de detalle.', 'F'),
                ('El documento de especificación de requerimientos de software es la única entrada al proceso de validación de requerimientos', 'F'),
                ('El documento de especificación de requerimientos de software contiene la definición detallada y completa de los requerimientos de distinto tipo.', 'V'),
                ('El documento de especificación de requerimientos de software la descripción detallada del software a construir.', 'V')])
          + '<div class="sub" style="font-weight:400"><span class="nro">2.2.</span>Marcar con una <b>X</b> la/las respuesta/s según lo solicitado</div>'
          + f'<div class="preg" style="font-weight:400;font-style:normal">A la hora de {mk("caracterizar los actores")} podemos decir que (seleccione una o más de una): ( 6 pts.)</div>'
          + gr([('Un actor secundario tiene un objetivo para satisfacer el cual necesita la ayuda del sistema', ''),
                ('Encontrar los actores ayuda a definir los límites del sistema', 'X'), ('Actor es quién recibe la información del sistema.', 'X')], 'X')
          + pie(1))
    h2 = (cab(2)
          + f'<div class="preg" style="font-style:normal;font-weight:400">Sobre <b>descripciones de casos de Uso</b>, identifique la/s afirmación/es <b>{mk("INCORRECTA/s")}</b>: ( 4 pts.)</div>'
          + gr([('Describe las acciones que realiza el usuario en relación al sistema.', ''),
                ('Una descripción de caso de uso describe los pasos que sigue el sistema para conseguir los objetivos de un actor.', ''),
                ('Un escenario de éxito en descripción de caso de uso es el que concluye con el cumplimiento del objetivo del actor.', ''),
                ('Los escenarios en los casos de uso pueden ser de fracaso por el curso normal o el alternativo.', 'X')], 'X')
          + f'<div class="preg" style="font-style:normal;font-weight:400">{mk("Un actor puede ser")}: (seleccione una o más de una): ( 6 pts.)</div>'
          + gr([('Otro sistema que se relaciona con el sistema en desarrollo.', 'X'),
                ('Un elemento de hardware utilizado por el sistema para emitir un reporte o documento.', 'X'),
                ('Un rol desempeñado por un único usuario', 'X')], 'X')
          + f'<div class="preg" style="font-style:normal;font-weight:400">Cuál de los siguientes <b>{mk("NO")}</b> {mk("compone el modelo de Casos de Uso")}: ( 5 pts.)</div>'
          + gr([('El diagrama de casos de uso del sistema.', ''), ('La definición de roles que interactuarán con el sistema.', ''),
                ('Los casos de uso esenciales del sistema.', ''), ('Los prototipos de interfaz asociados a cada caso de uso.', ''),
                ('La especificación de cada caso de uso de soporte', 'X')], 'X')
          + f'<div class="preg" style="font-style:normal;font-weight:400">¿Cuál de las siguientes afirmaciones sobre los casos de uso {mk("NO es correcta")}? ( 4 pts.)</div>'
          + gr([('Los casos de usos describen comportamientos del sistema bajo ciertas condiciones.', ''),
                ('Los casos de uso representan formas en que los actores usan el sistema.', ''),
                ('Los casos de uso representan partes fundamentales del proceso de desarrollo de software.', 'X'),
                ('Los casos de uso cuentan historias sobre los requerimientos del sistema.', '')], 'X')
          + '<div class="sub" style="font-weight:400"><span class="nro">2.3.</span>Considerando el siguiente fragmento de un diagrama de casos de uso para el sistema Gestión de alquiler de stands para una feria:</div>'
          + f'<div class="par"><div>{p2c_figura()}</div><div style="flex:1"><div class="preg" style="margin-left:0">Indicar cuál/es de las siguientes afirmaciones es/son {mk("correcta/s")} <span style="font-weight:400;font-style:normal">( 5 pts.)</span></div>'
          + gr([('El caso de uso Registrar interesado es un caso de uso de extensión.', 'X'),
                ('El caso de uso Registrar solicitud de alquiler de stand es un caso de uso abstracto.', ''),
                ('El actor Sistema de Notificación de mail es un actor principal', ''),
                ('El caso de uso Registrar pago de alquiler de stand es un caso de uso concreto.', 'X'),
                ('El actor Interesado es actor principal del caso de uso Registrar interesado.', 'X')], 'X') + '</div></div>'
          + pie(2))
    pat = [('a) CommonSubBehavior', 'Comportamiento Común Subordinado', 'a'), ('b) VerbPhraseName', 'Nombrar con una frase verbal', 'c'),
           ('c) Technology Neutral', 'Tecnología neutral', 'b'), ('d) DetectableConditions', 'Condiciones detectables', 'b'),
           ('e) ExhaustiveAlternatives', 'Alternativas exhaustivas', 'b'), ('f) ClearCastofCharacters', 'Reparto claro de roles', 'd')]
    t24 = ('<table class="pt"><tr><td style="text-align:center">Nombre Patrón</td><td class="r" style="font-size:8.6pt;text-align:left">Indicar actividad/es del modelado de CU relacionadas con el patrón:</td></tr>'
           + ''.join(f'<tr><td><b>{a}</b><br>&nbsp; ({b})</td><td class="r">{mi(c)}</td></tr>' for a, b, c in pat) + '</table>')
    act = ('<div style="font-family:Verdana,\'DejaVu Sans\',sans-serif;font-size:9.6pt;line-height:1.6"><b>(*)</b> Actividades del Modelado de casos de uso:'
           '<div style="margin:6pt 0 0 16pt">a) Estructurar el modelo de casos de uso<br>b) Describir casos de uso<br>c) Identificar casos de uso<br>d) Identificar actores</div></div>')
    ers = ['Clientes del sistema', 'Administradores (gerentes)', 'Ingenieros de sistemas', 'Ingenieros de prueba del sistema', 'Ingenieros de mantenimiento']
    h3 = (cab(3)
          + sub('2.4.', f'Patrones de Casos de Uso: {mk("Complete las consignas del siguiente cuadro")}:', ' 6 pts.').replace('font-weight:700', 'font-weight:400')
          + f'<div class="par" style="align-items:flex-start;margin:4pt 0 6pt 30pt;gap:16pt"><div>{t24}</div><div style="padding-top:40pt">{act}</div></div>'
          + '<div class="sub" style="font-weight:400"><span class="nro">2.5.</span>Diagrama de máquina de estados:</div>'
          + f'<div class="preg">Indicar cuál/es de las siguientes afirmaciones es/son {mk("correcta/s")} <span style="font-weight:400;font-style:normal">( 3 pts.)</span></div>'
          + gr([('Cada evento de llamada debe asociarse con una responsabilidad en la clase a la que corresponde la máquina de estados.', 'X'),
                ('Una transición siempre conduce a un nuevo estado distinto al estado origen de la misma.', ''),
                ('En una transición siempre debe indicarse al menos una condición', '')], 'X')
          + '<div class="sub" style="font-weight:400"><span class="nro">2.6.</span>Pregunta de desarrollo: &nbsp;( 10 pts.)</div>'
          + f'<div style="margin-left:52pt">{mk("Defina cada tipo de relación entre casos de uso y grafique un ejemplo")} para cada una:</div>'
          + '<ul class="bul"><li>Extensión</li><li>Inclusión</li><li>Generalización</li></ul>'
          + manoi('Extensión: implícita, solo bajo una condición. Inclusión: explícita, siempre. Generalización: el hijo hereda del padre y lo especializa.' + ATRAS)
          + f'<div class="sub" style="font-weight:400"><span class="nro">2.7.</span>{mk("Mencione los distintos usuarios del documento de requerimientos (ERS)")}. &nbsp;( 12 pts.)</div>'
          + '<ul class="ers">' + ''.join(f'<li><span class="ln">{mi(u)}</span>' + (' &nbsp; ← <b>Explique para qué utilizan la ERS dos de ellos.</b> ' + mi('Clientes y probadores' + ATRAS) if i == 4 else '') + '</li>' for i, u in enumerate(ers)) + '</ul>'
          + '<h2 class="sec">3. &nbsp;Validación de Requerimientos <span>( 16 pts.)</span></h2>'
          + sub('3.1.', f'Indicar {mk("V ó F")} (Verdadero o Falso) en cada afirmación.', '6 pts')
          + gr([('Los prototipos deben ser ejecutables para que sean de utilidad y los usuarios puedan experimentar.', 'F'),
                ('Las comprobaciones de validez buscan determinar que no haya descripciones diferentes de la misma función del sistema.', 'F'),
                ('Si un caso de prueba es difícil o imposible de diseñar debería reconsiderarse el requerimiento.', 'V'),
                ('La Validación traduce la información recopilada en la actividad de Elicitación en un documento.', 'F'),
                ('El proceso de validación certifica la consistencia del modelo de dominio especificado mediante casos de uso con las intenciones de clientes y usuarios.', 'F'),
                ('Las comprobaciones de consistencia buscan determinar que no haya restricciones contradictorias.', 'V')])
          + '<div class="sub" style="font-weight:400"><span class="nro">3.2.</span>Pregunta de desarrollo. (10 pts)</div>'
          + f'<div style="margin-left:22pt">Dados los siguientes tipos de verificación: {mk("explique en qué consisten y dé un ejemplo concreto")} de cada uno.</div>'
          + '<ul style="margin:2pt 0 0 40pt;padding:0;list-style:\'-    \'"><li>Comprobación de realismo.</li><li>Comprobación de verificabilidad.</li></ul>'
          + manoi('Realismo: que se pueda construir con la tecnología, el presupuesto y los plazos. Verificabilidad: que se pueda probar.' + ATRAS)
          + pie(3))
    return [f'<div class="hj">{h}</div>' for h in (h1, h2, h3)]


def p2c_paginas():
    t = '2º parcial conceptual · 2K10 · 19/10/2022'
    h = p2c_hojas()
    ext = p2c_relacion([('v', 40, 62, 'Vendedor')], [('a', 165, 46, 'Registrar venta', 66), ('b', 392, 46, 'Registrar cliente', 68)],
                       [('v', 'a', 'asoc>'), ('b', 'a', 'ext')], 470, 108)
    inc = p2c_relacion([('v', 40, 96, 'Vendedor')], [('a', 175, 36, 'Registrar venta', 66), ('d', 175, 138, 'Registrar devolución', 74),
                                                    ('b', 365, 88, 'Buscar cliente', 64)],
                       [('v', 'a', 'asoc>'), ('v', 'd', 'asoc>'), ('a', 'b', 'inc'), ('d', 'b', 'inc')], 440, 182)
    gen = p2c_relacion([('c', 40, 92, 'Cajero')], [('p', 175, 86, 'Registrar pago', 64), ('t', 360, 34, 'Registrar pago con tarjeta', 76),
                                                  ('e', 360, 142, 'Registrar pago en efectivo', 76)],
                       [('c', 'p', 'asoc>'), ('t', 'p', 'gen'), ('e', 'p', 'gen')], 440, 182)
    return [
        ('largo', h[0]), ('largo', h[1]), ('largo', h[2]),
        ('largo', desarrollo(t, [
            ('2.6', '10',
             mano('Extensión («extend»): el caso de uso base incorpora de manera implícita el comportamiento del caso de uso de extensión, en un punto de extensión y solo si se cumple una condición. '
                  'El base tiene sentido solo, sin la extensión. La flecha punteada va de la extensión al base. Ejemplo: si el cliente no está registrado, Registrar venta extiende a Registrar cliente.') + ext
             + mano('Inclusión («include»): el caso de uso base incorpora de manera explícita el comportamiento del incluido, siempre que se ejecuta. '
                    'Se usa para un comportamiento común a dos o más casos de uso, así no se repite en cada descripción. La flecha punteada va del base al incluido. '
                    'Ejemplo: Registrar venta y Registrar devolución incluyen Buscar cliente.') + inc
             + mano('Generalización: el caso de uso hijo hereda el comportamiento y el significado del padre, y puede agregar o especializar pasos. '
                    'La línea continua con punta de triángulo vacío va del hijo al padre. Ejemplo: Registrar pago con tarjeta y Registrar pago en efectivo especializan a Registrar pago.') + gen),
            ('2.7', '12', mano('• Clientes del sistema: definen los requerimientos, los leen y verifican que cumplen sus necesidades, y especifican los cambios.',
                               '• Ingenieros de prueba del sistema: usan los requerimientos para desarrollar las pruebas de validación del sistema.')),
            ('3.2', '10', mano('Comprobación de realismo: verificar que cada requerimiento se pueda implementar con la tecnología existente, dentro del presupuesto y del calendario del proyecto. '
                               'Ejemplo: «el sistema reconocerá el rostro de cada expositor al entrar a la feria» no es realista para una feria chica con una sola PC; se reemplaza por el ingreso con el número de stand y el DNI.',
                               'Comprobación de verificabilidad: escribir los requerimientos de manera que se pueda diseñar un conjunto de pruebas que demuestre que el sistema entregado los cumple. '
                               'Ejemplo: «el sistema debe ser rápido» no se puede probar; verificable: «el sistema muestra los stands disponibles en menos de 2 segundos».')),
        ])),
    ]


# ═════════════════════════ 2º parcial práctico 2022 · 2K10 · 28/06/2022 · alquiler de equipos para nieve ═════════════════════════
NV_CASO = [
    '<i>Se trata de</i> una organización que se dedica al alquiler de equipos para nieve y esquí ubicada en un centro turístico de la ciudad de Mendoza. Los equipos solo '
    'existen para alquiler y la modalidad de este servicio puede ser individual o por contingente, variando la tarifa según se trate. Se requiere modelar un sistema de '
    'información para el proceso “Alquiler de equipos a contingentes”:',
    'Los contingentes se comunican con la organización a través del Responsable de contingente (RC) quien debe solicitar con una antelación de 72 Hs. como mínimo sus '
    'necesidades indicando: componentes de los equipos que necesitaran (guantes, antiparras, botas, etc.) talles, cantidad por talle, fecha y horario estimativo en que se '
    'retirara el material solicitado.',
    'Las reservas deben realizarse por mail.  Para que las mismas sean efectivas el RC debe efectuar un depósito del 50% del costo total del alquilar a fin de garantizar la '
    'disponibilidad. Si quien contrata (RC) es la primera vez que opera con la empresa deberá primero ingresar a la página de la empresa y registrarse como cliente a los '
    'fines de lograr la correcta identificación como nuevo cliente y poder luego la empresa emitir la/s facturas por seña y cancelación correspondientes, según las '
    'exigencias legales.',
    'Una vez recibido la transferencia (el RC) debe remitir por wp o mail confirmación de recepción, junto a la factura en concepto de seña, la será entregada al momento de '
    'retirar los equipos y pagar el saldo restante (momento en que se emitirá una nueva factura por la diferencia a saldar).',
    'Si vencida la fecha, el interesado no se presenta a retirar el pack reservado se da por cancelada la operación y se coloca como disponible en stock la indumentaria '
    '(productos) afectados a la operación sin devolución de importe alguno.',
    'El alquiler puede realizarse por uno o varios días, teniendo en ambos casos precios diferentes. También varían los precios según sean talles: niños (2 a 12), '
    'adolescentes (14 a 20) o adultos (21 en adelante). Es decir que al momento del alquiler debe considerarse por ejemplo el siguiente grupo de características:']
NV_CASO2 = [
    'Los cobros se reciben en todos los casos en efectivo',
    'En todos los casos en que se verifique que las prendas alquiladas no están en condiciones al momento de su devolución el responsable deberá abonar el costo de la '
    'misma por lo que se extiende una factura por dicho concepto quedando la prenda en poder del usuario.',
    'Al finalizar el día, la cajera debe efectuar la rendición de recaudaciones al administrador con el detalle correspondiente en un informe impreso en papel y guardado '
    'en un archivo .pdf']
NV_TABLA = [('5', 'Pares de Botas', '2', 'Rojo', '34', '$ 1200 c/u', '$ 800 c/u'), ('', '', '3', 'Negras', '40', '$ 1350 c/u', '$ 1000 c/u'),
            ('2', 'Enteritos', '2', 'Multicolor', '12', '$ 1000 c/u', '$ 800 c/u'), ('4', 'Antiparras', '2', 'Plateadas', 'Niños', '$ 500 c/u', '$ 350 c/u'),
            ('', '', '2', 'Negras', 'Adultos', '$700 c/u', '$ 600 c/u')]


def nv_hoja():
    cab = (f'<div class="cab4"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
           'Ing. en Sistemas de Información</div><div class="t"><div class="t1">SEGUNDO PARCIAL DE APLICACIÓN PRÁCTICA</div><div class="t2">ANÁLISIS DE SISTEMAS</div></div>'
           '<div class="d">Curso: 2K10<br>Fecha: 28/06/22</div></div>'
           '<div class="alu3"><span>Apellido y Nombres: …………………………………………………………………</span><span class="r">Legajo: ……………</span></div>')
    tabla = ('<table class="nv"><tr><th>Cantidad Productos</th><th>Producto (Componentes)</th><th>Cantidad del Ítem</th><th>Color del Ítem</th><th>Talle del Ítem</th>'
             '<th>Precio Por 1 Día</th><th>Precio Por Varios Días</th></tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in NV_TABLA) + '</table>')
    caso = ('<div class="caso5"><h3>CASO DE ESTUDIO: Alquiler de equipos para nieve</h3>' + ''.join(f'<p>{t}</p>' for t in NV_CASO) + tabla
            + ''.join(f'<p>{t}</p>' for t in NV_CASO2) + '</div>')
    return (f'<div class="hj">{cab}{caso}<p style="margin:12pt 0 2pt"><b>Se pide:</b></p><ol class="sp4">'
            f'<li>Realizar el {mk("listado de requerimientos funcionales (globales y detallados)")}. (Puntaje: 30 pts.)'
            + mano('7 globales, cada uno con sus detallados.' + ATRAS) + '</li>'
            f'<li>Realizar el {mk("modelo de objetos del dominio completo")}: Identificar clases con atributos, responsabilidades, sus relaciones y multiplicidad. '
            f'Recuerde {mk("aplicar los patrones estructurales de dominio")}. (Puntaje: 70 pts).'
            + mano('17 clases. Reserva → Alquiler (transacción subsiguiente) y Producto → Ejemplar (ítem específico).' + ATRAS) + '</li></ol></div>')


NV_RF = [
    ('Administrar datos de clientes (responsables de contingente)', ['Registrar cliente desde la página web', 'Modificar datos de cliente', 'Registrar baja de cliente', 'Consultar clientes']),
    ('Administrar productos, ejemplares y precios', ['Registrar producto (componente del equipo)', 'Modificar producto', 'Registrar baja de producto',
                                                     'Registrar ejemplar (talle y color)', 'Registrar baja de ejemplar',
                                                     'Registrar precios por 1 día y por varios días según la categoría de talle', 'Consultar stock disponible por producto, talle y color']),
    ('Gestionar reservas de alquiler a contingentes', ['Consultar disponibilidad de ejemplares para la fecha de retiro', 'Registrar reserva (controla las 72 hs de antelación)',
                                                       'Modificar reserva', 'Registrar cobro de seña (50 % del total)', 'Generar factura de seña',
                                                       'Registrar cancelación de reserva no retirada (libera el stock, sin devolución)', 'Consultar reservas y su estado']),
    ('Gestionar retiro de equipos', ['Registrar retiro del pack reservado (asigna los ejemplares)', 'Registrar cobro del saldo', 'Generar factura por el saldo',
                                     'Consultar alquileres en curso']),
    ('Gestionar devolución de equipos', ['Registrar devolución de ejemplares y su estado', 'Registrar cobro de prenda en mal estado',
                                         'Generar factura por prenda en mal estado', 'Consultar devoluciones pendientes']),
    ('Gestionar rendición de recaudaciones', ['Consultar cobros del día', 'Generar rendición diaria al administrador (informe impreso y archivo .pdf)', 'Consultar rendiciones']),
    ('Administrar datos auxiliares', ['Registrar, modificar, dar de baja y consultar tipos de documento', 'Registrar, modificar, dar de baja y consultar categorías de talle',
                                      'Registrar, modificar, dar de baja y consultar conceptos de cobro', 'Registrar, modificar, dar de baja y consultar empleados']),
]


def nv_rf():
    h = '<div class="mano">El sistema permitirá:</div><div class="mano rf">'
    for i, (g, ds) in enumerate(NV_RF, 1):
        h += f'<div><b>{i}. {g}</b>' + ''.join(f'<div style="padding-left:30pt;text-indent:-20pt">{i}.{j} {d}</div>' for j, d in enumerate(ds, 1)) + '</div>'
    return h + '</div>'


def nv_dominio():
    D = Dibujo(1015, 1045)
    D.clases([
        ('td', 10, 8, 'TipoDocumento', ['nombre', 'descripcion'], ['crear()', 'mostrarTipoDocumento()'], 160),
        ('pre', 560, 8, 'Precio', ['categoriaTalle: CategoriaTalle', 'precioPorUnDia', 'precioPorVariosDias', 'fechaVigencia'],
         ['crear()', 'mostrarPrecio()', 'estaVigente()', 'conocerCategoriaTalle()'], 180),
        ('cat', 800, 8, 'CategoriaTalle', ['nombre', 'talleDesde', 'talleHasta'], ['crear()', 'mostrarCategoria()', 'incluyeTalle()'], 160),
        ('cli', 10, 150, 'Cliente', ['tipoDocumento: TipoDocumento', 'numeroDocumento', 'apellido', 'nombre', 'cuit', 'mail', 'telefono', 'domicilio: Domicilio',
                                     'fechaAlta', 'reserva: Reserva'],
         ['crear()', 'mostrarCliente()', 'conocerTipoDocumento()', 'conocerDomicilio()', 'conocerReserva()', 'mostrarReservasPendientes()'], 235),
        ('res', 290, 170, 'Reserva', ['numero', 'fechaReserva', 'horaReserva', 'fechaRetiroPrevista', 'horaRetiroPrevista', 'cantidadDias', 'estado: Estado',
                                      'detalle: DetalleReserva', 'seña: Cobro', 'alquiler: Alquiler', 'fechaCancelacion'],
         ['crear()', 'mostrarReserva()', 'verificarAntelacion()', 'calcularImporteTotal()', 'calcularSeña()', 'estaVencida()', 'cancelar()', 'conocerEstado()',
          'conocerDetalle()', 'conocerSeña()', 'conocerAlquiler()'], 215),
        ('dr', 560, 170, 'DetalleReserva', ['producto: Producto', 'talle', 'color', 'cantidad', 'precioUnitario'],
         ['crear()', 'mostrarDetalle()', 'calcularSubtotal()', 'conocerProducto()'], 190),
        ('pro', 800, 170, 'Producto', ['codigo', 'nombre', 'descripcion', 'ejemplar: Ejemplar', 'precio: Precio'],
         ['crear()', 'mostrarProducto()', 'calcularStockDisponible()', 'buscarPrecio()', 'conocerEjemplar()', 'conocerPrecio()'], 190),
        ('est', 570, 380, 'Estado', ['nombre', 'ambito', 'descripcion'], ['crear()', 'mostrarEstado()', 'esAmbitoReserva()', 'esAmbitoEjemplar()', 'esDisponible()'], 150),
        ('eje', 800, 400, 'Ejemplar', ['codigo', 'talle', 'color', 'categoriaTalle: CategoriaTalle', 'estado: Estado'],
         ['crear()', 'mostrarEjemplar()', 'estaDisponible()', 'reservar()', 'liberar()', 'darDeBaja()', 'conocerCategoriaTalle()', 'conocerEstado()'], 190),
        ('dom', 10, 430, 'Domicilio', ['calle', 'numero', 'piso', 'departamento', 'barrio', 'localidad'], ['crear()', 'mostrarDomicilio()'], 150),
        ('alq', 290, 550, 'Alquiler', ['numero', 'fechaRetiro', 'horaRetiro', 'fechaDevolucionPrevista', 'fechaDevolucion', 'detalle: DetalleAlquiler', 'cobro: Cobro'],
         ['crear()', 'mostrarAlquiler()', 'calcularSaldo()', 'registrarDevolucion()', 'calcularImporteMalEstado()', 'conocerDetalle()', 'conocerCobro()'], 215),
        ('da', 560, 550, 'DetalleAlquiler', ['ejemplar: Ejemplar', 'enCondiciones', 'observacion'],
         ['crear()', 'mostrarDetalle()', 'registrarEstadoDevolucion()', 'conocerEjemplar()'], 190),
        ('cob', 10, 620, 'Cobro', ['numero', 'fecha', 'hora', 'importe', 'concepto: ConceptoCobro', 'factura: Factura'],
         ['crear()', 'mostrarCobro()', 'esDeFecha()', 'conocerConcepto()', 'conocerFactura()'], 200),
        ('fac', 10, 840, 'Factura', ['numero', 'tipo', 'fecha', 'importe', 'cae'], ['crear()', 'mostrarFactura()', 'imprimir()'], 150),
        ('con', 185, 840, 'ConceptoCobro', ['nombre', 'descripcion'], ['crear()', 'mostrarConcepto()'], 150),
        ('ren', 390, 840, 'RendicionRecaudacion', ['numero', 'fecha', 'hora', 'importeTotal', 'cajera: Empleado', 'cobro: Cobro'],
         ['crear()', 'mostrarRendicion()', 'calcularImporteTotal()', 'imprimirInforme()', 'generarPdf()', 'conocerCajera()', 'conocerCobro()'], 210),
        ('emp', 660, 840, 'Empleado', ['legajo', 'apellido', 'nombre', 'cargo'], ['crear()', 'mostrarEmpleado()'], 150),
    ], [
        ('cli', 'td', 'asoc', '0..*', '1', [(90, 120)], ''),
        ('cli', 'dom', 'asoc', '1', '1', [(90, 410)], ''),
        ('cli', 'res', 'asoc', '1', '0..*', [(268, 270)], '#3'),
        ('res', 'dr', 'asoc', '1', '1..*', [(532, 250)], '#6'),
        ('dr', 'pro', 'asoc', '0..*', '1', [(775, 250)], '#9'),
        ('pro', 'pre', 'asoc', '1', '1..*', [(830, 130)], ''),
        ('pre', 'cat', 'asoc', '0..*', '1', [(765, 50)], '#12'),
        ('pro', 'eje', 'asoc', '1', '1..*', [(895, 372)], '#11'),
        ('eje', 'cat', 'asoc', '0..*', '1', [(1004, 440), (1004, 60)], ''),
        ('res', 'est', 'asoc', '0..*', '1', [(537, 430)], '#12'),
        ('eje', 'est', 'asoc', '0..*', '1', [(760, 470)], ''),
        ('res', 'alq', 'asoc', '1', '0..1', [(400, 517)], '#7'),
        ('alq', 'da', 'asoc', '1', '1..*', [(532, 600)], '#6'),
        ('da', 'eje', 'asoc', '0..*', '1', [(775, 585)], '#10'),
        ('res', 'cob', 'asoc', '1', '0..1', [(250, 470), (250, 640)], 'seña #7'),
        ('alq', 'cob', 'asoc', '1', '1..*', [(245, 700)], '#7'),
        ('cob', 'fac', 'asoc', '1', '1', [(80, 818)], '#7'),
        ('cob', 'con', 'asoc', '0..*', '1', [(195, 818)], ''),
        ('ren', 'cob', 'asoc', '0..1', '1..*', [(420, 785)], ''),
        ('ren', 'emp', 'asoc', '0..*', '1', [(630, 900)], ''),
    ])
    return D.svg()


def nv_paginas():
    t = '2º parcial práctico · 2K10 · 28/06/2022 · Alquiler de equipos para nieve'
    pat = mano('#3 Participante – Transacción · #6 Transacción – Detalle · #7 Transacción – Transacción subsiguiente · #9 Ítem – Detalle · '
               '#10 Ítem específico – Detalle · #11 Ítem – Ítem específico · #12 Asociación – Otra asociación')
    return [('largo', nv_hoja()),
            ('largo', desarrollo(t, [('1', '30', nv_rf())])),
            ('largo:297', desarrollo(t, [('2', '70', f'<div class="fig">{nv_dominio()}</div>' + pat)]))]


# ═════════════════════════ 2º parcial 2023 · 2K6 · 04/07/2023 · ALLCELULAR (otra comisión) ═════════════════════════
def ac_cab(nombre=True):
    c = (f'<div class="cab6"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
         'Ing. en Sistemas de Información</div><div class="t"><b>2do. Parcial</b><br>ANÁLISIS DE SISTEMAS DE<br>INFORMACIÓN</div>'
         '<div class="d"><u>Curso</u>: 2K6<br><u>Fecha</u>: 04/07/2023</div></div>')
    return c + ('<div class="alu6"><span>Apellido y Nombre:</span><span>Legajo:</span></div>' if nombre else '')


def ac_pie(h): return f'<div class="pie6"><span>Ciclo lectivo: 2023 &nbsp;Turno: Tarde<small>F0025-W-201102</small></span><span>Hoja: {h} de 3</span></div>'


def ac_fono():
    """la foto de la funda con el skin de hojas que trae la consigna, dibujada"""
    hojas = ''.join(f'<path d="M{x},{y} q{9 * d},-14 0,-30 q{-9 * d},14 0,30 z" fill="#9aa39a" stroke="#5d665d" stroke-width=".8" transform="rotate({r} {x} {y})"/>'
                    for x, y, r, d in [(22, 40, -30, 1), (58, 34, 25, -1), (30, 82, 15, 1), (70, 78, -40, 1), (20, 128, -10, -1), (60, 122, 30, 1),
                                       (34, 170, -25, 1), (72, 166, 15, -1), (24, 206, 35, 1), (66, 208, -20, 1), (48, 60, 80, 1), (46, 148, -70, 1)])
    return (f'<svg class="fono" width="96" height="176" viewBox="0 0 96 230"><rect x="3" y="3" width="90" height="224" rx="16" fill="#e6e8e3" stroke="#444" stroke-width="2"/>'
            f'{hojas}<circle cx="40" cy="36" r="13" fill="#d8dcd4" stroke="#333" stroke-width="2"/><circle cx="40" cy="36" r="6" fill="#555"/>'
            '<circle cx="40" cy="66" r="7" fill="#333"/></svg>')


def ac_hojas():
    x = '<i><span class="mi">✗</span></i>'
    o = '<i></i>'
    h1 = (ac_cab() + '<p>A continuación, se plantea el caso de estudio a considerar, las consignas y preguntas a desarrollar.</p>'
          '<h3 class="ce">Caso de Estudio: Empresa ALLCELULAR - Skins Adhesivos Personalizados</h3>'
          '<p>ALLCELULAR es una empresa que se dedica a la elaboración de <b>Skins Adhesivos Personalizados</b> para celular y necesita un sistema que permita a sus clientes '
          'hacer pedidos OnLine. El funcionamiento solicitado debe considerar lo siguiente:</p>'
          '<p>El cliente debe estar registrado como usuario de la plataforma para poder realizar un pedido. Para ello debe indicar nombre, apellido, email, celular y domicilio '
          'a la hora de registrarse. Culminado el proceso de registración tanto el email como el celular deben ser verificados, motivo por el cual al finalizar la registración '
          'se genera y se envía un email y un SMS, utilizando los servicios de <b>www.clicksend.com</b>, con un código de verificación de 6 dígitos alfanumérico, para que el '
          'usuario al ingresar por primera vez a la plataforma ingrese dichos códigos para así poder realizar pedidos online.</p>'
          f'<div>{ac_fono()}<p style="margin-bottom:2pt">Para realizar un pedido deberá indicar para cada skin solicitado lo siguiente:</p><ul class="pd">'
          '<li>Foto que desea (imagen tipo &nbsp;.jpg o .png),</li><li>Marca y modelo del celular</li>'
          '<li>Debe indicar domicilio de entrega: puede ingresar un nuevo domicilio, en caso de que el domicilio declarado durante la registración no sea el domicilio previsto para la entrega.</li>'
          '<li>Por último se debe mostrar el detalle de los skins a imprimir con el costo asociado a cada detalle, el costo del envío y el total a abonar. El precio de cada '
          'fotografía está determinado por el tamaño del &nbsp;celular según la marca y el modelo ingresados.</li></ul><p style="margin-top:7pt">Si el cliente está conforme, '
          'confirma la operación realizando el pago respectivo. Luego, se genera la orden de trabajo informando al cliente el número de orden, el monto total y la fecha probable '
          'de llegada a su domicilio. Los medios de pago aceptados pueden ser tarjetas de débito o crédito de cualquier banco, para ello se solicita: número de tarjeta, apellido '
          'y nombre del titular, fecha de expiración y cvv, se emite el comprobante de pago respectivo. El Costo de envío está calculado en función de la cantidad de skins '
          '(entre 1 y 10 $900, más de 10 gratis)</p></div>'
          '<p>Diariamente el Responsable de Impresiones y Entregas (RIE) consulta los pedidos pendientes y genera los skins utilizando una impresora canon PRO1000. Al finalizar '
          'cada pedido marca al mismo como realizado para que un cadete se encargue de preparar el sobre, para ello debe generar a través del sistema la etiqueta adhesiva de 15 cm. '
          'por 5cm. de papel térmico que indica el remitente y el destinatario, y llevar las impresiones a la sucursal de correo argentino más cercana para ser enviado al domicilio del cliente.</p>'
          '<p>Una vez que el cadete regresa a la empresa el mismo debe entregar el comprobante de guía de ese pedido, otorgado por el correo. El RIE debe escanear el número de '
          'guía, utilizando la app Barcode Scanner, presente en el comprobante y registrarlo en el sistema.<br>Cuando correo argentino realiza la entrega, lo comunica, para que el '
          'RIE registre en el sistema la fecha de entrega y una observación con el nombre de quien ha recibido el pedido en caso de tratarse de otra persona diferente al destinatario.</p>'
          + ac_pie(1))
    h2 = (ac_cab(False) + '<p style="margin-bottom:2pt">Periódicamente se generan los siguientes reportes:</p>'
          '<p style="margin-bottom:0">-Cantidad de pedidos realizados, por localidad y por tipo de celular (marca y modelo) en el último trimestre</p>'
          '<p>-Listado de clientes registrados que aún no han confirmado su email o número de celular</p>'
          '<p>Durante la etapa de entrevistas los directivos de ALLCELULAR han manifestado que el sistema debe ser WEB, estar instalado en un entorno Cloud de AWS, utilizando '
          'como repositorio de datos DynamoDB. En cuanto a lenguajes de programación no se ha realizado especificación alguna.</p>'
          '<p style="margin:12pt 0 0"><b><u>Glosario:</u></b><br><b>CVV:</b> Es un código de seguridad de 3 o 4 números situado en el reverso de la tarjeta de crédito o débito.<br>'
          '<b>Número de guía:</b> es un nro. generado por correo argentino para poder hacer seguimiento de la entrega de un paquete.<br><b>SKIN:</b> Un Skin es un vinilo adhesivo, '
          'el cual tiene un diseño específico elegido por una persona. En este caso en particular la empresa realiza esto para fundas de celulares personalizadas.</p>'
          '<h4>Resuelva las siguientes consignas:</h4><ol class="c6">'
          f'<li>{mk("Definir objetivo del sistema de información")} a desarrollar. (5 pts.)' + mano('Gestionar los pedidos online de skins, del registro del cliente a la entrega.' + ATRAS) + '</li>'
          f'<li>Definir los {mk("requerimientos funcionales (globales y detallados)")} que el sistema de información debe cubrir, considerando la situación planteada. (30 pts.)'
          + mano('7 globales con sus detallados.' + ATRAS) + '</li>'
          f'<li>Identificar y definir los {mk("requerimientos no funcionales")}. (10 pts.)' + mano('Web en AWS con DynamoDB, clicksend, fotos .jpg o .png…' + ATRAS) + '</li>'
          '<li>Es necesario realizar un relevamiento y búsqueda de información con el Responsable de Impresiones y entregas (RIE) para indagar y profundizar respecto de lo que '
          'necesita que contemple el sistema a desarrollar &nbsp;según las tareas que desempeña, los datos a consultar y a registrar y los procesos necesarios. &nbsp;&nbsp;(12 pts.)<ol>'
          f'<li>¿En función de ello {mk("seleccione que técnica de elicitación")} considera apropiada?<div style="margin:8pt 0 8pt 60pt;display:flex;gap:70pt">'
          f'<span class="cx">{x} ENTREVISTA</span><span class="cx">{o} CUESTIONARIO/ENCUESTA</span></div></li>'
          f'<li>{mk("Explique el porqué de su elección")} y justifique su respuesta de manera completa.' + mano('Es una sola persona y hay que profundizar en su trabajo.' + ATRAS) + '</li>'
          f'<li>Elabore: {mk("2 preguntas abiertas y 1 pregunta cerrada")}, que le realizaría al RIE en función de la información a recopilar.' + mano('Sobre su trabajo diario y los datos de cada pedido.' + ATRAS) + '</li></ol></li>'
          '<li>El directivo de la empresa ALLCELULAR ha planteado que desea conocer la opinión de los clientes de la empresa respecto del servicio que ofrece y que puedan indicar '
          'sus quejas y sugerencias en algún espacio. Ud. es el responsable de indagar y buscar dicha informacion. (10 pts.)<ol>'
          f'<li>¿{mk("Que Técnica de elicitación utilizaría?")} Indique el nombre.' + mano('Cuestionario (encuesta online).') + '</li>'
          f'<li>{mk("Justifique el porqué de su elección")}, explicando los fundamentos necesarios.' + mano('Son muchos clientes y están dispersos.' + ATRAS) + '</li></ol></li></ol>'
          + ac_pie(2))
    h3 = (ac_cab() + '<ol class="c6" start="6">'
          '<li>En el caso de tener que desarrollar un sistema informático, &nbsp;en referencia a un producto de software, indagando su mercado posible, su audiencia, buscando '
          'garantizar que se tenga una comprensión completa del alcance y las limitaciones de un sistema informático &nbsp;a desarrollar, ayudando a comprender a los usuarios '
          'finales, sus necesidades y requisitos: &nbsp;&nbsp;&nbsp;(10 pts.)<ol>'
          f'<li>¿{mk("Qué técnicas")} de las que se enuncian a continuación utilizaría? Márquelas con una cruz.'
          '<div style="display:grid;grid-template-columns:repeat(3,auto);gap:9pt 18pt;margin:8pt 0 8pt 10pt">'
          f'<span class="cx">{o} TORBELLINO DE IDEAS</span><span class="cx">{x} MAPA DE EMPATIA</span><span class="cx">{o} ENTREVISTA</span>'
          f'<span class="cx">{x} MODELADO PERSONA</span><span class="cx">{o} OBSERVACIÓN</span><span class="cx">{x} MAPA DE IMPACTO</span></div></li>'
          f'<li>{mk("Considere UNA de las técnicas seleccionadas y comente para que le serviría")} en función de lo planteado. Justifique.'
          + mano('Mapa de empatía: para ponerse en el lugar del usuario.' + ATRAS) + '</li></ol></li>'
          '<li>Relaciones entre conceptos (23 pts.)<div style="margin-left:-12pt">A- &nbsp;Relacione los conceptos de la TABLA enumerados del 1 al 5 con el o los conceptos '
          'presentados con letras (A a la E). Indique para cada relación, el nro. y la/s letras relacionadas.<br>&nbsp;&nbsp;&nbsp;&nbsp;Puede existir entre ellos una, más de una '
          f'o ninguna relación.<br>B- &nbsp;{mk("Explique el porqué están relacionados")}, en cada caso.</div></li></ol>'
          '<div class="rel"><table><tr><th>CONCEPTOS TABLA</th></tr>'
          + ''.join(f'<tr><td><b>{c}</b></td></tr>' for c in ['1. PRODUCT BACKLOG', '2. FUENTES DE INFORMACIÓN', '3. HISTORIA DE USUARIO', '4. VISIÓN DE PRODUCTO',
                                                            '5. INGENIERÍA DE REQUERIMIENTOS']) + '</table><div>'
          + ''.join(f'<div class="bx" style="margin-left:{m}pt">{c}</div>' for c, m in [('A. COMO, QUIERO, PARA', 0), ('B. LISTADO VIVO, DINÁMICO – REPRIORIZADO POR SPRINT', 40),
                                                                                          ('C. ELICITACIÓN, ESPECIFICACIÓN, VALIDACIÓN', 0), ('D. CRITERIOS DE ACEPTACIÓN', 40),
                                                                                          ('E. PERSONAS, INFORMACIÓN DOCUMENTADA, OTROS SISTEMAS', 6)]) + '</div></div>'
          + mano('1 → B &nbsp;&nbsp; 2 → E &nbsp;&nbsp; 3 → A y D &nbsp;&nbsp; 4 → ninguna &nbsp;&nbsp; 5 → C' + ATRAS)
          + ac_pie(3))
    return [f'<div class="hj ac">{h}</div>' for h in (h1, h2, h3)]


AC_RF = [
    ('Administrar clientes', ['Registrar cliente como usuario de la plataforma', 'Enviar los códigos de verificación por email y SMS', 'Registrar verificación de email y celular',
                              'Modificar datos de cliente', 'Registrar domicilio de entrega', 'Consultar clientes']),
    ('Administrar marcas, modelos y precios', ['Registrar marca y modelo de celular con su tamaño', 'Registrar precio del skin por tamaño de celular',
                                               'Modificar y dar de baja marcas, modelos y precios', 'Consultar marcas, modelos y precios']),
    ('Gestionar pedidos online', ['Registrar pedido (foto, marca y modelo de cada skin)', 'Calcular costo de cada skin, del envío y total',
                                  'Registrar pago con tarjeta de débito o crédito', 'Emitir comprobante de pago',
                                  'Generar orden de trabajo (número, monto total y fecha probable de llegada)', 'Consultar pedidos y su estado']),
    ('Gestionar impresión y envío de pedidos', ['Consultar pedidos pendientes', 'Registrar pedido como realizado', 'Generar etiqueta adhesiva del sobre',
                                                'Registrar número de guía del correo']),
    ('Gestionar entregas', ['Registrar entrega (fecha y quién recibió)', 'Consultar pedidos enviados sin entregar']),
    ('Brindar información de pedidos y clientes', ['Emitir cantidad de pedidos del último trimestre por localidad y por marca y modelo',
                                                   'Emitir listado de clientes que no confirmaron su email o celular']),
    ('Administrar usuarios y permisos', ['Registrar usuario y sus permisos', 'Modificar y dar de baja usuarios', 'Iniciar sesión']),
]


def ac_rf():
    h = '<div class="mano">El sistema permitirá:</div><div class="mano rf">'
    for i, (g, ds) in enumerate(AC_RF, 1):
        h += f'<div><b>{i}. {g}</b>' + ''.join(f'<div style="padding-left:30pt;text-indent:-20pt">{i}.{j} {d}</div>' for j, d in enumerate(ds, 1)) + '</div>'
    return h + '</div>'


def ac_paginas():
    t = '2º parcial · 2K6 · 04/07/2023 · ALLCELULAR'
    return ac_hojas_largas(t)


def ac_hojas_largas(t):
    h = ac_hojas()
    d1 = desarrollo(t, [
        ('1', '5', mano('Gestionar los pedidos online de skins adhesivos personalizados: la registración y verificación de los clientes, la toma del pedido con su pago y '
                        'su orden de trabajo, la impresión, el envío por correo y el registro de la entrega, y brindar información de los pedidos realizados y de los clientes sin verificar.')),
        ('2', '30', ac_rf()),
        ('3', '10', mano('• El sistema debe ser web.', '• Debe estar instalado en un entorno cloud de AWS.', '• El repositorio de datos debe ser DynamoDB.',
                         '• El email y el SMS de verificación se envían con los servicios de www.clicksend.com.', '• El código de verificación es alfanumérico de 6 dígitos.',
                         '• Las fotos se aceptan solo en formato .jpg o .png.', '• Los skins se imprimen con la impresora Canon PRO1000.',
                         '• La etiqueta del sobre se imprime en papel térmico adhesivo de 15 cm × 5 cm.', '• El número de guía se lee con la app Barcode Scanner.')),
    ])
    d2 = desarrollo(t, [
        ('4 B', '12', mano('Entrevista, porque la información la tiene una sola persona, el RIE, y hay que profundizar en sus tareas, los datos que consulta y registra y los procesos '
                           'que sigue. En la entrevista se puede repreguntar, aclarar dudas en el momento y pedirle que muestre los comprobantes y etiquetas que usa. El cuestionario '
                           'sirve para muchas personas dispersas y no deja profundizar.')),
        ('4 C', '', mano('Abierta: ¿Cómo es su trabajo, paso a paso, desde que consulta los pedidos pendientes hasta que registra el número de guía?',
                         'Abierta: ¿Qué datos necesita ver de cada pedido para imprimir los skins y armar la etiqueta del sobre?',
                         'Cerrada: ¿Imprime los pedidos el mismo día en que se confirma el pago? (Sí / No)')),
        ('5 B', '10', mano('Cuestionario (encuesta online), porque los clientes son muchos y están dispersos en distintas localidades: se les llega por mail o desde la plataforma, '
                           'cada uno responde cuando puede y sin costo, y las respuestas se pueden tabular. Con preguntas cerradas se mide la opinión sobre el servicio (calidad, '
                           'precio, tiempo de entrega) y con preguntas abiertas se recogen las quejas y las sugerencias.')),
        ('6 B', '10', mano('Mapa de empatía: sirve para ponerse en el lugar del cliente ideal y entender qué piensa y siente, qué oye, qué ve, qué dice y hace, sus esfuerzos '
                           '(miedos, frustraciones) y los resultados que espera. Así se comprenden las necesidades reales de los usuarios finales antes de definir el alcance, '
                           'y se complementa con el modelado de persona.')),
        ('7 B', '23', mano('1 → B: el product backlog es la lista viva y dinámica de lo que hay que hacer, que el product owner vuelve a priorizar en cada sprint.',
                           '2 → E: las fuentes de información de la elicitación son las personas, la información documentada y otros sistemas.',
                           '3 → A y D: la historia de usuario se escribe «Como [rol], quiero [funcionalidad], para [beneficio]» y lleva sus criterios de aceptación, que dicen cuándo está terminada.',
                           '4 → ninguna: la visión de producto es la definición, a alto nivel, del objetivo a largo plazo del producto; ninguna de las letras la describe.',
                           '5 → C: las actividades de la ingeniería de requerimientos son la elicitación, la especificación y la validación.')),
    ])
    return [('largo', h[0]), ('largo', h[1]), ('largo', h[2]), ('largo', d1), ('largo', d2)]


# ═════════════════════════ 3º parcial 2023, 2ª instancia (teórico) · 01/11/2023 · relación entre modelos ═════════════════════════
def rm_hoja():
    cab = (f'<div class="cab3"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
           'Ing. en Sistemas de Información</div><div class="t"><div class="t1">EVALUACIÓN PARCIAL</div><div class="t3" style="font-size:10.5pt">Análisis de Sistemas de información</div>'
           '<div class="t3" style="font-size:10.5pt">2º Instancia -3° Parcial</div></div><div class="d" style="font-size:10.5pt;line-height:1.45">Curso: 2K1<br>Fecha: 01/11/2023</div></div>'
           '<div style="text-align:right;font-size:10.5pt;margin:6pt 0"><b>Total Puntaje:</b> ………………</div>'
           '<div class="alu3" style="font-size:10.5pt"><span><b>APELLIDO Y NOMBRE:</b> …………………………………………………………</span><span class="r"><b>NRO. LEGAJO:</b> ……………</span></div>')
    return (f'<div class="hj" style="font-size:10.6pt">{cab}<p style="margin:4pt 0 8pt"><b><i><u>Responda las consignas indicadas a continuación:</u></i></b></p>'
            '<ol style="padding-left:16pt;margin:0"><li style="margin-bottom:10pt">Relación entre modelos, herramientas y conceptos del modelado de sistemas de información (16 pts.)'
            '<p style="margin:6pt 0 4pt -16pt">Considere el siguiente listado de modelos y herramientas para el planteo de la propuesta de desarrollo de un sistema de información:</p>'
            '<ul style="margin:4pt 0 6pt 18pt;padding-left:14pt;list-style:disc"><li>A. Listado de Requerimientos</li><li>B. Diagrama de casos de Uso</li><li>C. Descripciones de Casos de Uso y Prototipos de interfaz</li>'
            '<li>D. Diagrama de clases (MODP)</li><li>E. Diagrama de Estados</li></ul>'
            f'<p style="margin:6pt 0 0 -16pt">Desarrolle y explique las {mk("relaciones, correspondencias y control de consistencias")} que existe entre los distintos modelos y herramientas. Describa en forma completa.</p>'
            + mano('Cada modelo sale del anterior y se controla contra él: A → B → C → D → E, y E vuelve a B y C.' + ATRAS) + '</li>'
            '<li>Especificación requerimientos (4 pts.)<p style="margin:6pt 0 0 -16pt">Si ud. forma parte de un equipo de desarrollo de sistemas. '
            f'¿{mk("Realizaría la actividad de especificación de requerimientos")} de la propuesta del sistema o directamente desarrollaría el sistema sin especificar ni modelar la propuesta. '
            'SI –NO - Porque. Justifique.</p>' + mano('SÍ: para acordar qué se construye y poder validarlo y probarlo.' + ATRAS) + '</li></ol>'
            '<div style="height:40pt"></div>' + pie_conceptual(1, 1, '2023', 'Mañana') + '</div>')


def rm_mapa():
    D = Dibujo(590, 296)
    for x, y, t in [(10, 20, 'A. Listado de requerimientos'), (340, 20, 'B. Diagrama de casos de uso'), (340, 140, 'C. Descripciones y prototipos'),
                    (10, 140, 'D. Diagrama de clases (MODP)'), (10, 250, 'E. Diagrama de estados')]:
        D.caja(x, y, 220, 34); D.texto(x + 110, y + 17, t, tam=14)
    D.flecha([(230, 37), (340, 37)]); D.texto(285, 24, 'cada RF → CU', tam=13)
    D.flecha([(450, 54), (450, 140)]); D.texto(442, 88, 'cada CU → su descripción', tam=13, ancla='end'); D.texto(442, 105, 'y su pantalla', tam=13, ancla='end')
    D.flecha([(340, 157), (230, 157)]); D.texto(285, 144, 'datos → clases', tam=13)
    D.flecha([(120, 174), (120, 250)]); D.texto(128, 212, 'clase con estados → su diagrama', tam=13, ancla='start')
    D.flecha([(230, 267), (450, 267), (450, 174)]); D.texto(458, 212, 'cada evento →', tam=13, ancla='start'); D.texto(458, 229, 'el CU que lo provoca', tam=13, ancla='start')
    return D.svg()


def rm_paginas():
    t = '3º parcial 2023 · 2ª instancia · 01/11/2023'
    return [('largo', rm_hoja()), ('largo', desarrollo(t, [
        ('1', '16', f'<div class="fig">{rm_mapa()}</div>' + mano(
            '<u>A con B</u>: cada requerimiento funcional detallado se corresponde con uno o más casos de uso, y los requerimientos globales agrupan casos de uso. '
            'Control: no queda ningún requerimiento sin caso de uso ni ningún caso de uso que no salga de un requerimiento.',
            '<u>B con C</u>: cada caso de uso del diagrama tiene su descripción, con el mismo nombre, los mismos actores y los «include» y «extend» del diagrama como puntos '
            'de inclusión o de extensión en los pasos; cada caso de uso tiene su prototipo de interfaz, con los datos que la descripción muestra y pide. '
            'Control: no hay caso de uso sin descripción ni prototipo, y ningún prototipo muestra un dato que no esté en la descripción.',
            '<u>C con D</u>: los datos que aparecen en las descripciones y en los prototipos son clases y atributos del modelo de objetos del dominio, y lo que el sistema hace '
            'en cada paso son responsabilidades (métodos) de esas clases. Control: todo dato que se muestra o se registra está en alguna clase, y cada clase tiene sentido en algún caso de uso.',
            '<u>D con E</u>: se hace un diagrama de estados por cada clase que pasa por distintos estados (por ejemplo, Pedido). Los estados son los valores de su atributo estado, '
            'y cada evento de una transición es una responsabilidad (método) de esa clase.',
            '<u>E con B y C</u>: cada evento que cambia un estado lo provoca algún caso de uso, y la descripción de ese caso de uso registra el cambio de estado; además, '
            'tiene que haber casos de uso que lleven al objeto por todos sus estados. Control: no hay estados a los que no se llegue ni eventos sin caso de uso y sin método.',
            'En todos los modelos se usan los mismos nombres para lo mismo.')),
        ('2', '4', mano('SÍ. Especificar la propuesta permite acordar con el cliente y los usuarios qué se va a construir antes de construirlo, y la especificación es la base '
                        'del diseño, de las pruebas de validación, de la estimación de tiempos y costos y del mantenimiento. Un error en los requerimientos que se descubre '
                        'cuando el sistema ya está desarrollado cuesta mucho más corregirlo; sin especificar ni modelar se termina construyendo algo que no es lo que el cliente necesita.')),
    ]))]


# ═════════════════════════ 3º parcial 2023, 3ª instancia · 2K6 · 07/11/2023 · viajes para centros de jubilados ═════════════════════════
CSS += """
.hj.ti { font-size: 11.6pt; line-height: 1.34; }
.hj.ti .cab7 { display: grid; grid-template-columns: 25% 51% 24%; align-items: center; border-bottom: .8pt solid #000; padding-bottom: 5pt; }
.hj.ti .cab7 .uni { text-align: center; font-size: 6.4pt; line-height: 1.3; } .hj.ti .cab7 .uni img { width: 19pt; display: block; margin: 0 auto 2pt; }
.hj.ti .cab7 .t { text-align: center; font-size: 16.5pt; line-height: 1.35; }
.hj.ti .cab7 .d { font-size: 9pt; line-height: 1.5; }
.hj.ti .alu7 { display: flex; justify-content: space-between; border-bottom: .8pt solid #000; font-size: 14.5pt; padding: 12pt 0 1pt; margin-bottom: 3pt; }
.hj.ti .alu7 span:last-child { width: 30%; }
.hj.ti .dom { color: #8f8f8f; font-size: 12pt; margin: 3pt 0 0 30pt; letter-spacing: .3pt; }
.hj.ti p { margin: 0; text-indent: 28pt; text-align: justify; }
.hj.ti ul.v { margin: 1pt 0; padding-left: 52pt; list-style: disc; } .hj.ti ul.v li { padding-left: 10pt; text-align: justify; }
.hj.ti table.vj { border-collapse: collapse; width: 100%; margin: 3pt 0 2pt; font-size: 11.4pt; line-height: 1.3; }
.hj.ti table.vj th { background: #d9d9d9; border: 1.1pt solid #000; font-weight: 700; padding: 3pt 5pt; }
.hj.ti table.vj td { border: 1.1pt solid #000; padding: 3pt 5pt; vertical-align: top; }
.hj.ti .pie7 { display: grid; grid-template-columns: 1fr 1fr 1fr; border-top: .8pt solid #000; margin-top: 16pt; padding-top: 3pt; font-size: 11pt; }
.hj.ti .pie7 span:nth-child(2) { text-align: center; } .hj.ti .pie7 span:nth-child(3) { text-align: right; font-weight: 700; }
.hj.ti .pie7 small { grid-column: 1 / 4; font-size: 5.6pt; }
.hj.ti .sp7 { font-weight: 700; margin: 22pt 0 10pt; }
.hj.ti ol.c7 { margin: 0; padding-left: 50pt; } .hj.ti ol.c7 > li { margin: 0 0 8pt; padding-left: 8pt; text-align: justify; }
.hj.ti .fig7 { text-align: center; margin: 8pt 0 12pt; }
.hj.ti ol.c7 .mano { text-align: left; }
/* 2º parcial 2023 · Automatic House */
.hj.ah { font-size: 11.6pt; }
.hj.ah .cab3 .d { font-weight: 600; font-size: 10.6pt; line-height: 1.45; }
.hj.ah .alu8 { display: flex; justify-content: space-between; font-size: 10pt; margin: 4pt 0 10pt; font-family: 'DejaVu Sans', Verdana, sans-serif; }
.hj.ah .caso p { font-family: 'DejaVu Sans', Verdana, sans-serif; font-size: 9.3pt; line-height: 1.42; text-align: justify; margin: 0 0 10pt; }
.hj.ah .caso p.i { text-indent: 44pt; }
.hj.ah .caso .figd { float: left; margin: 2pt 14pt 2pt 0; }
.hj.ah .caso::after { content: ''; display: block; clear: both; }
.hj.ah h4 { font-family: 'DejaVu Sans', Verdana, sans-serif; font-size: 10.4pt; margin: 14pt 0 8pt; }
.hj.ah ol.c8 { margin: 0; padding-left: 22pt; font-size: 12.2pt; } .hj.ah ol.c8 > li { margin: 0 0 12pt; padding-left: 4pt; }
.hj.ah ol.c8 ol { list-style: upper-alpha; margin: 3pt 0; padding-left: 22pt; } .hj.ah ol.c8 ol li { margin: 3pt 0; padding-left: 6pt; }
.hj.ah .cx8 { display: flex; gap: 90pt; margin: 6pt 0 4pt 50pt; font-size: 11.6pt; font-weight: 700; letter-spacing: .2pt; }
.hj.ah .cx8 span { display: inline-flex; align-items: center; gap: 6pt; }
.hj.ah .cx8 i { display: inline-block; width: 13pt; height: 13pt; border: 1.4pt solid #000; position: relative; }
.hj.ah .cx8 i svg { position: absolute; left: -3pt; top: -4pt; width: 20pt; height: 20pt; overflow: visible; }
.hj.ah .pie8 { display: grid; grid-template-columns: 1fr 1fr 1fr; border-top: .8pt solid #000; margin-top: 18pt; padding-top: 3pt; font-size: 11pt; }
.hj.ah .pie8 span:nth-child(2) { text-align: center; } .hj.ah .pie8 span:nth-child(3) { text-align: right; }
.hj.ah .pie8 small { grid-column: 1 / 4; font-size: 5.6pt; margin-top: 4pt; }
"""

TI_VIAJES = [('Hotel Embalse -<br>Río Tercero /<br>Córdoba', 'Incluye albergue, pensión completa y actividades recreativas de caminatas. Charlas sobre características de la zona geográfica.',
              '2 días - 1<br>Noche', '$40000', '50'),
             ('Hostal Ansenuza -<br>Mar Chiquita<br>/Córdoba', 'Incluye albergue, pensión completa y actividades recreativas de caminatas, karaoke y baile.',
              '3 días - 2<br>Noches', '$50000', '40')]


def ti_cab(alumno=True):
    c = (f'<div class="cab7"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
         'Ing. en Sistemas de Información</div><div class="t">3º Parcial - 3era. Instancia<br>Análisis de Sistemas de Información</div>'
         '<div class="d">Curso: 2K6<br>Fecha: 07/11/2023</div></div>')
    return c + ('<div class="alu7"><span>Apellido y nombre:</span><span>Legajo:</span></div>' if alumno else '')


def ti_pie(h): return f'<div class="pie7"><span>Ciclo lectivo 2023</span><span>Turno: Tarde</span><span>Hoja: {h} de 2</span><small>F0025-W-201102</small></div>'


def ti_cu_catedra():
    """el diagrama de casos de uso que da la consigna 1 (impreso)"""
    D = Dibujo(560, 206, mano=False)
    D.casos_de_uso([('ea', 70, 118, 'Encargada administrativa')],
                   [('u1', 330, 34, '1. Iniciar sesión', 58), ('u3', 420, 104, '3. Registrar Responsable Centro Jubilados', 118),
                    ('u2', 300, 178, '2. Registrar solicitud viaje', 80)],
                   [('ea', 'u1', 'asoc>'), ('ea', 'u2', 'asoc>'), ('u3', 'u2', 'ext')],
                   sistema=(178, 6, 376, 196, ''), ry=14, tam=8.6)
    return D.svg()


TI_4 = ('SolicitudViaje es una clase porque representa un concepto del dominio del que hay muchos objetos, una solicitud por cada viaje que pide un centro de '
        'jubilados, y todos tienen los mismos atributos (número, fecha de solicitud, cantidad de jubilados, estado), el mismo comportamiento (registrarse, '
        'mostrarse, cambiar de estado) y las mismas relaciones (con la fecha de viaje elegida, el centro de jubilados y su estado). Cada objeto tiene identidad '
        'propia, el número de solicitud, y el sistema tiene que guardar sus datos mientras pasa por los estados recibida, presupuestada, señada, pagada, cancelada y realizada.')


def ti_hojas():
    tabla = ('<table class="vj"><tr><th style="width:19%">Alojamiento</th><th>Descripción</th><th style="width:11.5%">Duración</th>'
             '<th style="width:11.5%">Costo por<br>jubilado</th><th style="width:13%">Cupo máximo<br>de jubilados</th></tr>'
             + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in TI_VIAJES) + '</table>')
    h1 = (ti_cab() + '<div class="dom">DOMINIO</div>'
          '<p>La Secretaría de la tercera edad de la Agencia Córdoba Turismo se dedica a organizar y realizar viajes para centros de jubilados de la provincia de '
          'Córdoba. Para ello ha contratado a la Empresa NewSoft a fines de que se desarrolle un sistema informático tendiente a cubrir la siguiente situación en '
          'cuanto a la realización de viajes para centros de jubilados:</p>'
          '<p>El Encargado de viajes de la Secretaría (EV) diagrama los viajes, las fechas de los mismos y establece los precios del servicio, manteniendo los costos '
          'según la distancia a los distintos destinos. Realiza el presupuesto de las solicitudes de viaje y hace el seguimiento de los pagos. Además, se encarga de '
          'buscar, gestionar y establecer convenios con alojamientos y empresas de transporte que proveerán los servicios necesarios, dentro del país.</p>'
          '<p>El Encargado de logística (EL) prepara los vouchers que se entregan a cada jubilado el día del viaje y efectúa los pagos de alojamiento y transporte.</p>'
          '<p>El Encargado de bancos (EB) se encarga de gestionar la apertura, mantenimiento y movimientos de la o las cuentas que se tiene en los distintos bancos con '
          'los que trabaja la empresa. De cada cuenta se lleva el detalle del Nro. cuenta, CBU, alias y el nombre del Banco.</p>'
          '<p>El Responsable de animación (RA) es el que realiza el viaje con los jubilados y se encarga de todas las actividades de recreación.</p>'
          '<p>Cuando un centro de jubilados está interesado en realizar un viaje, la Encargada administrativa (EA), del centro de Jubilados, genera una solicitud de '
          'viaje por internet ingresando al portal de la Secretaría (Es necesario para poder loguearse contar con un usuario de CIDI nivel 2 y utilizar los web services '
          'que la plataforma provee para el servicio de login). El sistema pide:</p>'
          '<ul class="v"><li>Elegir uno de los viajes disponibles. La información mostrada de cada viaje es la siguiente:</li></ul>' + tabla +
          '<ul class="v"><li>Seleccionar fecha de inicio del viaje entre las fechas existentes programadas para el mismo.</li>'
          '<li>Ingresar la cantidad de jubilados que van a realizar el viaje.</li>'
          '<li>El sistema verifica que se tenga cupo suficiente. Si hay cupo el sistema solicita seleccionar el Centro de jubilados e ingresar datos del responsable '
          'legal del centro si no está registrado en el sistema (apellido, nombre, celular de contacto, email).</li></ul>'
          '<p style="text-indent:0">A continuación se registra la solicitud de viaje, el sistema muestra el número de solicitud y la registra como recibida.</p>'
          '<p>El EV elabora un presupuesto calculando el costo total del viaje. El presupuesto se envía por mail al responsable del centro en formato .pdf y la '
          'solicitud se registra como presupuestada.</p>'
          '<p>Antes de perder la vigencia el presupuesto, que es de un mes, el responsable del centro de jubilados debe depositar el monto de la seña (la seña es un 30% '
          'del monto total) en alguna de las cuentas bancarias de la Secretaría y enviar por mail el comprobante de la transferencia.</p>'
          '<p>Si la seña fue depositada, la solicitud se registra como señada y el EV efectúa las reservas de los servicios de turismo (alojamiento y transporte) '
          'necesarias. El saldo puede pagarse en uno o dos pagos. De cada pago del centro de jubilados, de seña o saldo, se registra: fecha de pago, monto pago, número '
          'de depósito y nro. cuenta en la que se realizó el depósito.</p>' + ti_pie(1))
    h2 = (ti_cab(False) +
          '<p style="margin-top:4pt">Cinco días antes del viaje, el EV controla si fue depositado el saldo. Si el saldo no ha sido pagado se cancela la solicitud y se '
          'notifica al centro de jubilados que se cancela el viaje contratado hasta que se pague lo que corresponde y que la reprogramación dependerá de la '
          'disponibilidad existente en ese momento del pago. Si el saldo ha sido pagado se confirma la solicitud de viaje como pagada.</p>'
          '<p>El día del viaje, el Responsable de Animación (RA) retira al contingente y entrega los vouchers. Se realiza el traslado al destino convenido y se '
          'desarrollan las actividades previstas durante el período de día/los días previstos. Al finalizar el mismo, se registran las observaciones sobre su ejecución, '
          'se adjunta una filmación con un compilado de momentos del viaje, en formato .mp4 y se cierra la solicitud de viaje como realizada.</p>'
          '<p>Semestralmente el Director de la Agencia solicita un reporte, que debe poseer el logo y la gráfica de los formularios de la empresa, de los viajes '
          'realizados en donde se detallen el destino, el/los centros de jubilados que participaron y la cantidad de viajeros.</p>'
          '<div class="sp7">Se pide:</div><ol class="c7">'
          f'<li>{mk("Describir el caso de uso")} del sistema de información Registrar solicitud viaje.<b>(20 puntos)</b>'
          f'<div class="fig7">{ti_cu_catedra()}</div>'
          + mano('La EA elige viaje, fecha y cantidad; el sistema controla el cupo, pide el centro (y su responsable, si no está: CU 3) y registra la solicitud como «Recibida».' + ATRAS) + '</li>'
          f'<li>{mk("Construir el o los prototipos de pantalla")} asociados al caso de uso descripto. <b>(8 puntos)</b>'
          + mano('Una pantalla: Registrar solicitud de viaje.' + ATRAS) + '</li>'
          f'<li>{mk("Construir el Modelo de Objetos del Dominio")} para la situación descripta en el CU del punto 1, Registrar solicitud viaje, utilizando un diagrama de '
          f'clases. Definir {mk("clases (con sus atributos y métodos), relaciones, navegabilidad y multiplicidad")}.<b>(22 puntos)</b>'
          + mano('SolicitudViaje, FechaViaje, Viaje, Alojamiento, Localidad, Provincia, CentroJubilados, ResponsableCentro y Estado.' + ATRAS) + '</li>'
          f'<li>Considere la {mk("clase identificada principal")} referida a la solicitud de viaje y {mk("explique porque es una clase")}. <b>(5 puntos)</b>'
          + mano(TI_4) + '</li></ol><div style="height:30pt"></div>' + ti_pie(2))
    return [f'<div class="hj ti">{h}</div>' for h in (h1, h2)]


TI_NORMAL = ['1. La EA selecciona la opción «Registrar solicitud de viaje».',
             '2. El sistema busca y muestra los viajes disponibles con su alojamiento, descripción,',
             '    duración, costo por jubilado y cupo máximo, y solicita se seleccione uno.',
             '3. La EA selecciona el viaje.',
             '4. El sistema busca y muestra las fechas de inicio programadas para el viaje y solicita',
             '    se seleccione una.',
             '5. La EA selecciona la fecha de inicio.',
             '6. El sistema solicita se ingrese la cantidad de jubilados que van a realizar el viaje.',
             '7. La EA ingresa la cantidad de jubilados.',
             '8. El sistema verifica que haya cupo suficiente para esa fecha, y lo hay.',
             '9. El sistema busca y muestra los centros de jubilados y solicita se seleccione uno.',
             '10. La EA selecciona el centro de jubilados.',
             '11. El sistema busca y muestra el responsable legal del centro: apellido, nombre,',
             '    celular de contacto y email.',
             '12. El sistema solicita confirmación de la solicitud.',
             '13. La EA confirma.',
             '14. El sistema genera el número de solicitud, registra la solicitud de viaje con la fecha',
             '    actual en estado «Recibida» y muestra el número de solicitud.',
             '15. Fin del CU.']
TI_ALT = ['A1: Paso 2: no hay viajes disponibles. A1.1 El sistema informa la situación. A1.2 Se cancela el CU.',
          'A2: Paso 8: no hay cupo suficiente para la cantidad ingresada.',
          '      A2.1 El sistema informa el cupo disponible. A2.2 La EA elige otra fecha o ingresa',
          '      otra cantidad: vuelve al paso 4. Si no quiere, se cancela el CU.',
          'A3: Paso 11: el centro no tiene responsable legal registrado.',
          '      A3.1 Se llama al CU 3. Registrar Responsable Centro Jubilados (punto de extensión).',
          '      A3.2 Sigue en el paso 12.',
          'A4: Paso 13: la EA no confirma la solicitud. A4.1 Se cancela el CU.']


def ti_descripcion():
    def fila(r, v): return f'<tr><td style="width:118pt"><b>{r}</b></td><td>{v}</td></tr>'
    def lineas(xs): return '<br>'.join(x.replace('    ', '&nbsp;' * 6) for x in xs)
    return ('<table class="tm" style="width:100%">'
            + fila('Nombre del CU', 'Registrar solicitud viaje')
            + fila('Actor principal', 'Encargada administrativa del centro de jubilados (EA)')
            + fila('Actor secundario', 'No tiene')
            + fila('Tipo de CU', 'Concreto')
            + fila('Objetivo', 'Registrar la solicitud de un viaje para un centro de jubilados, con el viaje, la fecha de inicio y la cantidad de jubilados, controlando que haya cupo.')
            + fila('Precondición', 'La EA inició sesión en el portal con su usuario de CIDI nivel 2 (CU 1. Iniciar sesión).')
            + f'<tr><th colspan="2">Curso normal</th></tr><tr><td colspan="2">{lineas(TI_NORMAL)}</td></tr>'
            + f'<tr><th colspan="2">Cursos alternativos</th></tr><tr><td colspan="2">{lineas(TI_ALT)}</td></tr>'
            + fila('Postcondición de éxito', 'Solicitud de viaje registrada en estado «Recibida», con su número.')
            + fila('Fracaso: el CU se cancela cuando', '• No hay viajes disponibles.<br>• No hay cupo y la EA no cambia la fecha ni la cantidad.<br>• La EA no confirma la solicitud.')
            + fila('Puntos de extensión', 'Paso 11: CU 3. Registrar Responsable Centro Jubilados.')
            + fila('Observaciones', 'La EA puede cancelar el CU en cualquier momento antes de confirmar.')
            + '</table>')


def ti_proto():
    D = Dibujo(690, 520)
    D.ventana(8, 6, 674, 508, 'Registrar solicitud de viaje')
    D.texto(22, 46, 'Viaje', tam=14, ancla='start', peso=700)
    D.grilla(22, 58, [('', 28), ('Alojamiento', 214), ('Duración', 118), ('Costo por jubilado', 136), ('Cupo máximo', 110)],
             [['●', 'Hotel Embalse - Río Tercero', '2 días - 1 noche', '$ 40.000', '50'], ['○', 'Hostal Ansenuza - Mar Chiquita', '3 días - 2 noches', '$ 50.000', '40']], alto=22)
    D.texto(22, 140, 'Descripción: incluye albergue, pensión completa, caminatas y charlas sobre la zona.', tam=12.5, ancla='start')
    x = D.campo(22, 170, 'Fecha de inicio:', 130, '18/03/2024', combo=True, ancho_rot=104)
    x = D.campo(x + 24, 170, 'Cantidad de jubilados:', 44, '32', ancho_rot=146)
    D.boton(x + 16, 170, 92, 'Verificar cupo')
    D.texto(22, 198, 'Cupo disponible para la fecha: 50 jubilados', tam=12.5, ancla='start')
    D.linea(18, 214, 672, 214, 1)
    D.texto(22, 232, 'Centro de jubilados', tam=14, ancla='start', peso=700)
    D.campo(22, 260, 'Centro:', 330, 'Centro de Jubilados San Martín', combo=True, ancho_rot=58)
    D.texto(22, 292, 'Responsable legal', tam=14, ancla='start', peso=700)
    D.boton(520, 292, 146, 'Nuevo responsable')
    D.campo(22, 322, 'Apellido:', 200, 'Pérez', ancho_rot=66)
    D.campo(330, 322, 'Nombre:', 200, 'Ana', ancho_rot=62)
    D.campo(22, 354, 'Celular:', 200, '351 1234567', ancho_rot=66)
    D.campo(330, 354, 'Email:', 260, 'anaperez@correo.com', ancho_rot=62)
    D.linea(18, 378, 672, 378, 1)
    D.texto(22, 400, 'Importe estimado: 32 × $ 40.000 = $ 1.280.000 (lo confirma el presupuesto)', tam=12.5, ancla='start')
    D.texto(22, 432, 'Solicitud Nº 0153 registrada · Estado: Recibida', tam=13.5, ancla='start', peso=700)
    D.boton(452, 486, 100, 'Confirmar')
    D.boton(566, 486, 100, 'Cancelar')
    return D.svg()


def ti_dominio():
    D = Dibujo(1012, 600)
    D.clases([
        ('est', 10, 10, 'Estado', ['nombre', 'ambito', 'descripcion'], ['mostrarEstado()', 'esAmbitoSolicitud()', 'esRecibida()'], 170),
        ('sol', 260, 10, 'SolicitudViaje', ['numero', 'fechaSolicitud', 'cantidadJubilados', 'fechaViaje: FechaViaje', 'centroJubilados: CentroJubilados', 'estado: Estado'],
         ['crear()', 'mostrarSolicitud()', 'generarNumero()', 'conocerFechaViaje()', 'conocerCentroJubilados()', 'conocerEstado()', 'asignarEstado()'], 230),
        ('cen', 570, 10, 'CentroJubilados', ['nombre', 'domicilio', 'telefono', 'responsable: ResponsableCentro'],
         ['mostrarCentro()', 'tieneResponsable()', 'conocerResponsable()', 'asignarResponsable()'], 210),
        ('res', 850, 10, 'ResponsableCentro', ['apellido', 'nombre', 'celular', 'email'], ['crear()', 'mostrarResponsable()'], 152),
        ('fv', 260, 290, 'FechaViaje', ['fechaInicio', 'fechaFin', 'cupoDisponible', 'viaje: Viaje'],
         ['mostrarFecha()', 'esFutura()', 'hayCupo(cantidad)', 'descontarCupo(cantidad)', 'conocerViaje()'], 230),
        ('via', 570, 290, 'Viaje', ['nombre', 'descripcion', 'duracionDias', 'duracionNoches', 'costoPorJubilado', 'cupoMaximo', 'alojamiento: Alojamiento',
                                    'fechaViaje: FechaViaje'],
         ['mostrarViaje()', 'estaDisponible()', 'buscarFechasProgramadas()', 'conocerAlojamiento()', 'conocerFechaViaje()'], 210),
        ('alo', 850, 290, 'Alojamiento', ['nombre', 'tipo', 'domicilio', 'localidad: Localidad'], ['mostrarAlojamiento()', 'conocerLocalidad()'], 152),
        ('loc', 850, 470, 'Localidad', ['nombre', 'distanciaKm', 'provincia: Provincia'], ['mostrarLocalidad()', 'conocerProvincia()'], 152),
        ('pro', 600, 520, 'Provincia', ['nombre'], ['mostrarProvincia()'], 150),
    ], [
        ('sol', 'est', 'asoc', '0..*', '1', [(220, 60)], ''),
        ('sol', 'cen', 'asoc', '0..*', '1', [(530, 60)], ''),
        ('cen', 'res', 'asoc', '1', '0..1', [(810, 60)], ''),
        ('sol', 'fv', 'asoc', '0..*', '1', [(375, 250)], ''),
        ('fv', 'via', 'asoc-', '1..*', '1', [(530, 340)], ''),
        ('via', 'alo', 'asoc', '0..*', '1', [(820, 330)], ''),
        ('alo', 'loc', 'asoc', '0..*', '1', [(926, 440)], ''),
        ('loc', 'pro', 'asoc', '0..*', '1', [(800, 545)], ''),
    ])
    return D.svg()


def ti_paginas():
    t = '3º parcial 2023 · 3ª instancia · 2K6 · 07/11/2023'
    h = ti_hojas()
    return [('largo', h[0]), ('largo', h[1]),
            ('largo', desarrollo(t, [('1', '20', ti_descripcion())])),
            ('largo:240', desarrollo(t, [('2', '8', f'<div class="fig">{ti_proto()}</div>')])),
            ('largo:297', desarrollo(t, [('3', '22', f'<div class="fig">{ti_dominio()}</div>'
                                          + mano('La relación entre FechaViaje y Viaje es navegable en los dos sentidos: el viaje conoce sus fechas programadas '
                                                 'y cada fecha conoce su viaje. El cupo disponible de cada fecha arranca en el cupo máximo del viaje.'))]))]


# ═════════════════════════ 2º parcial 2023 · 2K1 · 07/07/2023 · Automatic House (domótica) ═════════════════════════
def ah_cab(alumno=True):
    c = (f'<div class="cab3"><div class="uni"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>'
         'Ing. en Sistemas de Información</div><div class="t"><div class="t1">EVALUACIÓN PARCIAL</div><div class="t3" style="font-size:10.5pt">Análisis de Sistemas de información</div>'
         '<div class="t3" style="font-size:12pt;font-weight:700">2º Parcial</div></div><div class="d">Curso: 2K1<br>Fecha: 07/07/2023</div></div>')
    return c + ('<div class="alu8"><span>Alumno:…………………………………………………………………………………………</span><span>Legajo:………………………</span></div>' if alumno else '')


def ah_pie(h): return f'<div class="pie8"><span>Ciclo lectivo 2023</span><span>Turno: Mañana</span><span>Hoja: <b>{h}</b> de 3</span><small>F0025-W-201102</small></div>'


def ah_figura():
    """el dibujo de la hoja: una casa con artefactos conectados y una tablet con wifi"""
    g = '#444'
    return (f'<svg class="figd" width="150" height="132" viewBox="0 0 150 132" fill="none" stroke="{g}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M8 62 L75 8 L142 62"/><path d="M20 54 V126 H60"/><path d="M130 54 V80"/>'
            '<rect x="30" y="34" width="7" height="18" rx="3"/><circle cx="33.5" cy="56" r="5"/>'
            '<circle cx="58" cy="74" r="9"/><path d="M54 84 h8 M55 88 h6"/>'
            '<rect x="24" y="70" width="18" height="12"/><path d="M33 82 v4 M28 87 h10"/>'
            '<rect x="25" y="98" width="14" height="10"/><path d="M28 103 h8"/>'
            '<rect x="88" y="26" width="16" height="9"/><path d="M104 30 l8 -4 v10 l-8 -4"/>'
            '<rect x="112" y="46" width="18" height="12"/>'
            '<rect x="70" y="58" width="58" height="52" rx="5" fill="#d4d4d4"/>'
            '<path d="M84 84 q15 -15 30 0 M89 90 q10 -9 20 0" stroke-width="3"/><circle cx="99" cy="96" r="3" fill="#444"/>'
            '<path d="M66 110 q-6 8 2 18 M132 110 q6 8 -2 18"/><path d="M84 122 h30 l6 -4"/></svg>')


AH_CASO1 = [
    ('i', 'La empresa <b>Automatic House</b> se dedica a instalar domótica en inmuebles particulares, desde la ciudad de Córdoba. La domótica integra sensores, '
          'cerraduras, luminarias, motores, termostatos y otros artefactos del hogar, a través de los dispositivos móviles de sus residentes, estos artefactos se '
          'comunican entre sí y con los habitantes de la casa para ofrecerte seguridad, confort, ahorro energético y posibilidades ilimitadas para convertir a una casa '
          'en un hogar inteligente.'),
    ('', 'Se requiere el desarrollo de un sistema de informático que contemple la comercialización e instalación de un sistema de domótica para un inmueble. El sistema '
         'debe ser una aplicación web, que pueda ser instalada en una PC de escritorio con sistema operativo Windows 8 o superior y en tablets (sistema operativo '
         'Android), por ello debe ser web responsive.')]
AH_CASO2 = [
    'El vendedor consulta las visitas a realizar, se presenta en el domicilio realiza el relevamiento previo con lo cual confecciona el plano de ubicación del sistema '
    'de domótica, determina la cantidad de cada pieza a instalar y elabora el presupuesto. Para poder elaborar el presupuesto, cuenta con información sobre el importe '
    'de las piezas y de los trabajos (mano de obra) a realizar, que han sido determinados previamente por el área de Ventas. Le informa el presupuesto al cliente y '
    'espera la confirmación. Cuando el cliente confirma el presupuesto al vendedor, se concreta la venta con la forma de pago que podrá ser de contado o con tarjeta de crédito.',
    'Al regresar a la empresa luego de efectuar las visitas de ese día, el vendedor registra el resultado de la visita. Para el caso de los presupuestos aceptados, '
    'envía toda la documentación - datos del cliente y domicilio de instalación, presupuesto elaborado y relevamiento previo con el plano de ubicación del sistema de '
    'domótica - al área Técnica. Si el cliente no aceptó el presupuesto, el vendedor registra esta situación y archiva toda la documentación.',
    'En el área Técnica, cuando el Encargado Técnico (E.T.) recibe la documentación de los presupuestos aceptados, debe generar la Orden de Instalación para llevar a '
    'cabo el trabajo de instalación. Para ello el Encargado Técnico consulta cada presupuesto confeccionado por el vendedor en donde figuran: el número de cliente, '
    'nombre y apellido del cliente, la dirección donde se realizó la visita, las piezas necesarias para el sistema de seguridad y cantidad de las mismas y la forma de '
    'pago del trabajo. El E.T. se comunica con el cliente para consultarle una fecha probable de instalación, en función de esto verifica si existen instaladores '
    'disponibles para la fecha informada, y acuerda la hora en que se realizará la instalación del sistema de seguridad. Luego el E.T. consulta en el presupuesto las '
    'piezas y la cantidad de cada una para incluirlas en la orden de instalación; detalla las observaciones y genera la orden de instalación.',
    'El Stock de las piezas es administrado por Compras, la cual se ocupa de realizar las adquisiciones necesarias, para que se puedan generar las órdenes de '
    'instalación por parte del E.T.']
AH_CASO3 = [
    'Cabe aclarar que un determinado instalador sólo puede efectuar un trabajo de instalación por día, es decir, no se le puede asignar más de una orden de instalación '
    'en una determinada fecha. Todos los días el instalador consulta la orden de instalación asignada a él en esa fecha, y procede a imprimirla. El instalador se '
    'dirige al domicilio indicado y realiza la instalación del sistema de domótica. Una vez que termina la instalación hace firmar la orden de instalación por el '
    'cliente, como conformidad del trabajo realizado. Cuando el instalador regresa a la empresa, registra la hora de finalización y entrega la orden de instalación '
    'finalizada al vendedor, quien genera la factura correspondiente, considerando la reglamentación vigente de AFIP, y se presenta en el domicilio del cliente para '
    'realizar el cobro de la instalación. Si éste se realiza con tarjeta de crédito, el vendedor solicita la autorización de la compra a la entidad crediticia. Cuando '
    'el vendedor regresa a la empresa rinde los cobros efectuados al encargado de atención al cliente, quien registra los datos del pago que correspondan.',
    'El gerente general solicita un informe mensual de la cantidad de servicios de domótica que ha vendido cada vendedor. También solicita la cantidad de instalaciones '
    'que realiza cada técnico en el mes. Todos los documentos generados por el sistema deben llevar arriba a la derecha el logo de la empresa en color azul, deben estar '
    'paginadas y en formato de hoja A4.',
    'También se ha establecido que deberán realizarse resguardo de los datos (backups) en forma semanal, deseando que este tiempo sea parametrizable.',
    'Cada empleado o directivo debe tener su usuario, para acceder al sistema, sólo a las opciones que le corresponden y un usuario administrador con permisos para '
    'todas las opciones del sistemas.']

AH_OBJ = ('Gestionar la comercialización e instalación de sistemas de domótica: las visitas y los presupuestos, las órdenes de instalación con su instalador, '
          'la facturación y los cobros, y brindar información de los servicios vendidos por cada vendedor y de las instalaciones de cada técnico.')


def ah_hojas():
    caja = lambda x: f'<i>{CRUZ if x else ""}</i>'
    h1 = (ah_cab() + '<div class="caso"><p>A continuación, se plantea el caso de estudio a considerar y luego las consignas y preguntas a desarrollar.</p>'
          + ''.join(f'<p class="{c}">{t}</p>' for c, t in AH_CASO1)
          + f'{ah_figura()}<p style="margin-bottom:0">El sistema debe considerar lo siguiente:<br>Cuando un cliente solicita información de los distintos servicios y '
            'productos que brinda la empresa, es el Encargado de Atención al Cliente (E.A.C.) quien se ocupa de atender la consulta. Para el caso en que el cliente esté '
            'interesado en instalar domótica en un inmueble se pacta una visita al domicilio para efectuar un relevamiento y determinar el presupuesto del trabajo a '
            'realizar. Para concertar la visita, el EAC procede a verificar los datos personales del cliente interesado, si el cliente no se encuentra registrado se lo '
            'da de alta como un nuevo cliente con sus datos personales e inmediatamente se acuerda la fecha y hora de la visita al domicilio correspondiente, siendo el '
            'EAC el responsable de registrar estos datos.</p><div style="clear:both;height:10pt"></div>'
          + ''.join(f'<p class="i">{t}</p>' for t in AH_CASO2) + '</div>' + ah_pie(1))
    h2 = (ah_cab(False) + '<div class="caso">' + ''.join(f'<p class="i">{t}</p>' for t in AH_CASO3) + '</div>'
          '<h4>Resuelva las siguientes consignas:</h4><ol class="c8">'
          f'<li>{mk("Definir el objetivo del sistema")} de información propuesto a desarrollar (5 pts.)' + mano(AH_OBJ) + '</li>'
          f'<li>Definir los {mk("Requerimientos funcionales (Globales y detallados)")} (30 pts.)' + mano('8 globales, cada uno con sus detallados.' + ATRAS) + '</li>'
          f'<li>Identificar los {mk("Requerimientos no funcionales")}. (10 pts.)'
          + mano('Web responsive (PC con Windows 8 o superior y tablets Android), facturas según AFIP, documentos con logo azul en A4, backups semanales parametrizables…' + ATRAS) + '</li>'
          '<li>Es necesario realizar un relevamiento y búsqueda de información a todos los vendedores que posee la empresa (en total son 3) para indagar y conocer lo '
          'que ellos necesitan que contemple el sistema a desarrollar según las tareas que desempeñan, los datos a consultar y a registrar y los procesos necesarios. (12 pts.)<ol>'
          f'<li>¿En función de ello {mk("seleccione que técnica de elicitación")} considera apropiada?'
          f'<div class="cx8"><span>{caja(True)} ENTREVISTA</span><span>{caja(False)} CUESTIONARIO/ENCUESTA</span></div></li>'
          f'<li>{mk("Explique el porqué de su elección")} y justifique su respuesta de manera completa.'
          + mano('Son solo 3 vendedores y hay que profundizar en sus tareas, datos y procesos.' + ATRAS) + '</li>'
          f'<li>Elabore: {mk("2 preguntas abiertas y 1 pregunta cerrada")}, que le realizaría a los vendedores en función de la información a recopilar.'
          + mano('Sobre su trabajo en la visita, el presupuesto y el cobro.' + ATRAS) + '</li></ol></li>'
          '<li>Respecto de la <b>orden de instalación</b> que se genera en la empresa de domótica Automatic House, es necesario indagar una muestra significativa para '
          'ver que datos contiene, que datos son realmente necesarios, detectar que otros datos se pueden agregar y analizar en forma completa el mismo. (12 pts.)<ol>'
          f'<li>¿{mk("Qué Técnica de elicitación utilizaría?")}' + mano('Muestreo e investigación de documentos (las órdenes de instalación).') + '</li>'
          f'<li>{mk("Justifique el porqué de su elección")}, explicando los fundamentos necesarios.' + mano('Los datos están en las órdenes ya hechas.' + ATRAS) + '</li>'
          f'<li>{mk("Describa como la aplicaría")} y llevaría a cabo.' + mano('Tamaño de muestra, elección al azar por instalador y mes, tabla de datos.' + ATRAS) + '</li></ol></li></ol>'
          + ah_pie(2))
    return [f'<div class="hj ah">{h}</div>' for h in (h1, h2)]


AH_RF = [
    ('Administrar clientes', ['Registrar cliente (datos personales)', 'Modificar datos de cliente', 'Consultar clientes']),
    ('Gestionar visitas', ['Registrar visita (fecha, hora y domicilio)', 'Consultar visitas a realizar por vendedor', 'Registrar resultado de la visita']),
    ('Gestionar presupuestos', ['Registrar presupuesto (plano de ubicación, piezas y cantidades, trabajos de mano de obra)', 'Calcular importe del presupuesto',
                                'Registrar aceptación del presupuesto con la forma de pago (contado o tarjeta de crédito)', 'Registrar rechazo del presupuesto',
                                'Consultar presupuestos aceptados']),
    ('Gestionar órdenes de instalación', ['Consultar instaladores disponibles para una fecha', 'Generar orden de instalación (instalador, fecha, hora, piezas y observaciones)',
                                          'Consultar e imprimir la orden de instalación asignada del día', 'Registrar finalización de la instalación (hora)',
                                          'Consultar órdenes de instalación y su estado']),
    ('Gestionar facturación y cobros', ['Generar factura de la instalación', 'Registrar autorización de la entidad crediticia (tarjeta de crédito)',
                                        'Registrar rendición de cobros del vendedor', 'Registrar pago del cliente']),
    ('Administrar piezas, precios y stock', ['Registrar, modificar y consultar piezas con su importe', 'Registrar, modificar y consultar trabajos de mano de obra con su importe',
                                             'Actualizar stock de piezas', 'Consultar stock de piezas']),
    ('Brindar información a la gerencia', ['Emitir informe mensual de servicios de domótica vendidos por vendedor', 'Emitir informe mensual de instalaciones realizadas por técnico']),
    ('Administrar usuarios y permisos', ['Registrar usuario y sus permisos', 'Modificar y dar de baja usuarios', 'Iniciar sesión']),
]


def ah_rf():
    h = '<div class="mano">El sistema permitirá:</div><div class="mano rf">'
    for i, (g, ds) in enumerate(AH_RF, 1):
        h += f'<div><b>{i}. {g}</b>' + ''.join(f'<div style="padding-left:30pt;text-indent:-20pt">{i}.{j} {d}</div>' for j, d in enumerate(ds, 1)) + '</div>'
    return h + '</div>'


def ah_paginas():
    t = '2º parcial · 2K1 · 07/07/2023 · Automatic House'
    h = ah_hojas()
    d1 = desarrollo(t, [
        ('2', '30', ah_rf()),
        ('3', '10', mano('• El sistema debe ser una aplicación web responsive, para PC de escritorio con Windows 8 o superior y para tablets con Android.',
                         '• Las facturas se generan según la reglamentación vigente de AFIP.',
                         '• Interfaz con la entidad crediticia para autorizar los cobros con tarjeta de crédito.',
                         '• Todos los documentos llevan arriba a la derecha el logo de la empresa en color azul, están paginados y en hoja A4.',
                         '• Se hacen backups de los datos en forma semanal, con la frecuencia parametrizable.',
                         '• Cada empleado o directivo accede con su usuario solo a las opciones que le corresponden; un usuario administrador tiene permisos para todas.',
                         '• Un instalador no puede tener asignada más de una orden de instalación en una misma fecha.')),
    ])
    d2 = desarrollo(t, [
        ('4 B', '12', mano('Entrevista, porque los vendedores son solo 3: se los puede entrevistar a todos, uno por uno, sin que lleve mucho tiempo. Hay que profundizar '
                           'en cómo hacen su trabajo (las visitas, el relevamiento con el plano, el presupuesto, la entrega de la factura y el cobro, la rendición), qué datos '
                           'consultan y registran y qué problemas tienen. En la entrevista se puede repreguntar, aclarar dudas en el momento, pedirles que muestren los '
                           'presupuestos y planos que usan y observar sus reacciones. El cuestionario sirve para muchas personas dispersas y no deja profundizar.')),
        ('4 C', '', mano('Abierta: ¿Cómo es su trabajo, paso a paso, desde que consulta las visitas del día hasta que rinde los cobros al encargado de atención al cliente?',
                         'Abierta: ¿Qué datos necesita tener del cliente, de las piezas y de los trabajos para armar el presupuesto en el domicilio?',
                         'Cerrada: ¿Arma el presupuesto en el momento de la visita, en el domicilio del cliente? (Sí / No)')),
        ('5 B', '12', mano('Porque lo que hay que analizar es un documento, la orden de instalación, y de esas órdenes hay muchas '
                           'ya hechas. Revisarlas muestra los datos que de verdad se registran (no los que alguien recuerda), cuáles se dejan en blanco, cuáles se repiten '
                           'y qué se agrega a mano en las observaciones. Como son muchas, no hace falta revisarlas todas: una muestra significativa, elegida al azar, '
                           'representa al total con un nivel de confianza conocido, y se hace sin interrumpir al E.T. ni a los instaladores.')),
        ('5 C', '', mano('1) Pedir al E.T. las órdenes de instalación del último año (la población), las firmadas y las que tienen observaciones.',
                         '2) Calcular el tamaño de la muestra: n = 0,25 × (factor de confiabilidad / error aceptado)². Con 90 % de confianza (1,645) y 10 % de error: '
                         'n = 0,25 × (1,645 / 0,10)² = 67,65 → 68 órdenes.',
                         '3) Elegirlas al azar y en forma estratificada: de todos los instaladores, de todos los meses y de las dos formas de pago.',
                         '4) Armar una tabla con cada dato de la orden (número, fecha, hora acordada, cliente, dirección, instalador, piezas y cantidades, observaciones, '
                         'firma del cliente, hora de finalización) y marcar en cuántas órdenes está completo, vacío o mal cargado.',
                         '5) Concluir qué datos son necesarios, cuáles sobran y cuáles conviene agregar (número de presupuesto, teléfono del cliente, hora de inicio, '
                         'piezas realmente usadas, estado de la orden).',
                         '6) Validar las conclusiones con el E.T. y los instaladores, y documentar la nueva orden de instalación.')),
    ])
    return [('largo', h[0]), ('largo', h[1]), ('largo', d1), ('largo', d2)]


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
    ('p2', 'parcial-conceptual-2022-resuelto', 'Análisis de Sistemas · 2º parcial conceptual 2022 (2K10, resuelto)', p2c_paginas),
    ('p2', 'parcial-practico-2022-equipos-para-nieve-resuelto', 'Análisis de Sistemas · 2º parcial práctico 2022 (2K10): alquiler de equipos para nieve (resuelto)', nv_paginas),
    ('p2', 'parcial-2023-allcelular-resuelto', 'Análisis de Sistemas · 2º parcial 2023 (2K6): ALLCELULAR, skins para celular (resuelto)', ac_paginas),
    ('p2', 'parcial-2023-automatic-house-resuelto', 'Análisis de Sistemas · 2º parcial 2023 (2K1): Automatic House, domótica (resuelto)', ah_paginas),
    ('p2', 'parcial-2023-teorico-relacion-entre-modelos-resuelto', 'Análisis de Sistemas · 3º parcial 2023, 2ª instancia (teórico): relación entre modelos (resuelto)', rm_paginas),
    ('p2', 'parcial-2023-tercera-instancia-viajes-jubilados-resuelto', 'Análisis de Sistemas · 3º parcial 2023, 3ª instancia (2K6): viajes para jubilados (resuelto)', ti_paginas),
    ('p2', 'parcial-2024-venta-de-bicicletas-resuelto', 'Análisis de Sistemas · 2º parcial 2024 (2K7): venta de bicicletas (resuelto)', bi_paginas),
)


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = AN.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fn in EXAMENES:
            if filtro and filtro not in f'{parte}/{nombre}': continue
            guardar(fn(), os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
