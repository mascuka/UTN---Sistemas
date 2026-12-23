#!/usr/bin/env python3
"""Sintaxis y Semántica de los Lenguajes · parciales y finales anteriores, pasados en limpio desde las fotos (sin nombres,
legajos ni notas de nadie) y resueltos. Cada examen va primero «en papel», como lo entrega la cátedra y con la respuesta
corta escrita a mano (ssl_papel.py), y enseguida su resolución completa. Cada autómata, máquina y gramática de las resoluciones se comprueba con
ssl_maquinas.py antes de dibujarse (si algo no da, el script se corta).

Los datos están en ssl_parciales_p1.py, ssl_parciales_p2.py y ssl_parciales_final.py; cada uno tiene examenes() (lo que
va al PDF) y QUIZ (las preguntas de teoría con respuesta cerrada, que ssl_quiz.py suma a los quiz de cada parte).

Salida:
  material/sintaxis-y-semantica-de-los-lenguajes/p1/parciales/parciales-anteriores-resueltos.pdf
  material/sintaxis-y-semantica-de-los-lenguajes/p2/parciales/parciales-anteriores-resueltos.pdf
  material/sintaxis-y-semantica-de-los-lenguajes/final/finales-anteriores-resueltos.pdf
Necesita Chromium (el de Playwright), pymupdf y Graphviz (dot). Desde la raíz:
  python3 herramientas/quiz/ssl_parciales.py [--fuente CARPETA_OPEN_SANS] [--html CARPETA]
"""
import argparse, os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import ssl_parciales_p1 as P1, ssl_parciales_p2 as P2, ssl_parciales_final as FIN  # noqa: E402
import ssl_papel as PAPEL                                                             # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'sintaxis-y-semantica-de-los-lenguajes')
CHROMIUM = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium'), shutil.which('chromium-browser')) if c and os.path.exists(c)), None)

CSS = """
@page { size: A4; margin: 13mm 14mm 16mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 9.6pt; color: #1e293b; line-height: 1.45; margin: 0; }
.cab { background: linear-gradient(120deg, #1e3a5f, #6d28d9); color: #fff; border-radius: 10pt; padding: 14pt 18pt 12pt; }
.cab small { display: block; font-size: 8pt; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; opacity: .85; }
.cab h1 { font-size: 19pt; font-weight: 700; margin: 4pt 0 3pt; }
.cab p { margin: 0; opacity: .93; }
.indice { margin: 10pt 0 0; font-size: 9pt; } .indice td { border: none; text-align: left; padding: 1.5pt 6pt; } .indice td:first-child { color: #6d28d9; font-weight: 700; white-space: nowrap; }
.como { background: #f1f5f9; border-radius: 8pt; padding: 7pt 12pt; margin: 10pt 0; font-size: 8.8pt; color: #334155; }
.ex { break-before: page; }
h2 { background: #1e3a5f; color: #fff; font-size: 12pt; border-radius: 6pt; padding: 6pt 11pt; margin: 0 0 3pt; break-after: avoid; }
.sub { color: #475569; font-size: 8.8pt; margin: 0 0 8pt 2pt; break-after: avoid; }
.intro { font-size: 8.8pt; color: #334155; margin: 0 0 8pt; }
.q { margin: 0 0 10pt; }
.qh { display: flex; gap: 6pt; align-items: center; break-after: avoid; margin-bottom: 2pt; }
.qh .n { background: #6d28d9; color: #fff; font-weight: 700; border-radius: 10pt; padding: 0 8pt; font-size: 9pt; }
.qh .pts { color: #6d28d9; font-size: 8.4pt; font-weight: 600; }
.en { border-left: 2pt solid #cbd5e1; padding: 1pt 9pt; color: #475569; font-size: 8.8pt; break-inside: avoid; }
.en table.t { font-size: 8.2pt; }
.banda { background: #ecfdf5; border: 1px solid #a7f3d0; color: #065f46; border-radius: 8pt; padding: 6pt 11pt; font-size: 9pt; margin: 0 0 8pt; }
.rs { border-left: 3pt solid #10b981; background: #f0fdf4; border-radius: 0 7pt 7pt 0; padding: 5pt 10pt 6pt; margin-top: 4pt; }
.rs .rt { display: block; color: #047857; font-size: 8pt; letter-spacing: .08em; text-transform: uppercase; margin-bottom: 1pt; break-after: avoid; }
p { margin: 2pt 0; } ul, ol { margin: 2pt 0 2pt 15pt; padding: 0; } li { margin: 1pt 0; }
.res { display: inline-block; background: #d1fae5; color: #065f46; font-weight: 700; border-radius: 5pt; padding: 0 6pt; }
.tip { background: #fef3c7; border-radius: 6pt; padding: 4pt 9pt; margin: 5pt 0; font-size: 8.6pt; color: #78350f; break-inside: avoid; }
table.t { border-collapse: collapse; margin: 4pt 0; font-size: 8.8pt; break-inside: avoid; background: #fff; }
table.t td, table.t th { border: 1px solid #cbd5e1; padding: 1.4pt 7pt; text-align: center; }
table.t th { background: #e2e8f0; font-weight: 600; }
table.t.op td:nth-child(3), table.t.op td:nth-child(2) { font-family: 'DejaVu Sans Mono', monospace; }
table.t.mt td { font-size: 8.2pt; white-space: nowrap; padding: 1.2pt 4pt; }
table.t.izq td { text-align: left; }
.fig { margin: 5pt 0; break-inside: avoid; text-align: center; }
.fig svg { height: auto; }
.fig .pie { font-size: 8pt; color: #64748b; }
.mono { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.8pt; }
.dos { display: flex; gap: 14pt; align-items: flex-start; flex-wrap: wrap; }
.op { display: block; }
sub, sup { font-size: .72em; line-height: 0; }
"""


def fuentes(carpeta):
    if not carpeta: return ''
    css = ''
    for peso in (400, 600, 700):
        f = os.path.join(carpeta, f'open-sans-latin-{peso}-normal.woff2')
        if os.path.exists(f):
            css += "@font-face { font-family: 'Open Sans'; font-weight: %d; src: url('file://%s') format('woff2'); }\n" % (peso, f)
    return css


def portada(titulo, bajada, examenes, css_f):
    indice = ''.join(f'<tr><td>{x["t"]}</td><td>{x["sub"]}</td></tr>' for x in examenes)
    como = ('Cada examen está dos veces. Primero, <b>la hoja como la entrega la cátedra</b>, pasada en limpio desde las fotos, con la '
            'respuesta corta escrita a mano (y en rojo lo que marcó el docente, cuando la hoja estaba corregida). Después, '
            '<b>la resolución completa</b>, consigna por consigna. Los autómatas y máquinas se probaron con un programa (aceptan lo que '
            'tienen que aceptar y nada más), así que podés confiar en los grafos y las tablas. En las pilas el tope va a la derecha '
            '(#xy: y es el tope), como en clase.')
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{css_f}{CSS}</style></head><body>'
            f'<div class="cab"><small>Sintaxis y Semántica de los Lenguajes</small><h1>{titulo}</h1><p>{bajada}</p></div>'
            f'<div class="como">{como}</div><table class="indice">{indice}</table></body></html>')


def resolucion(x, css_f):
    cuerpo = f'<h2>{x["t"]} · Resolución</h2><div class="sub">{x["sub"]}</div>'
    cuerpo += '<div class="banda">Hasta acá, el examen como lo entregan. Desde acá, la resolución.' + (f' {x["intro"]}' if x.get('intro') else '') + '</div>'
    for n, pts, en, rta in x['q']:
        cuerpo += (f'<div class="q"><div class="qh"><span class="n">{n}</span><span class="pts">{pts}</span></div>'
                   f'<div class="en">{en}</div><div class="rs"><b class="rt">Resolución</b>{rta}</div></div>')
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css_f}{CSS}</style></head><body>{cuerpo}</body></html>')


def imprimir(doc, destino):
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess.run([CHROMIUM, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h], check=True, capture_output=True)


def armar_pdf(parte, titulo, bajada, examenes, destino, css_f, html_dir=None):
    """portada, y por cada examen: la hoja en papel (anotada) y su resolución. Pie y número solo en las hojas de resolución."""
    import pymupdf
    out, toc, pies = pymupdf.open(), [], []
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'portada.pdf'); imprimir(portada(titulo, bajada, examenes, css_f), p)
        out.insert_pdf(pymupdf.open(p)); pies += range(len(out))
        for i, x in enumerate(examenes):
            h = os.path.join(tmp, f'h{i}.pdf'); PAPEL.a_pdf(PAPEL.hoja(x, parte), h, CHROMIUM)
            r = os.path.join(tmp, f'r{i}.pdf'); imprimir(resolucion(x, css_f), r)
            if html_dir and i == 0:
                open(os.path.join(html_dir, os.path.basename(destino).replace('.pdf', '-hoja.html')), 'w').write(PAPEL.hoja(x, parte))
            n0 = len(out)
            out.insert_pdf(pymupdf.open(h)); n1 = len(out)
            out.insert_pdf(pymupdf.open(r)); pies += range(n1, len(out))
            toc += [[1, x['t'], n0 + 1], [2, 'El examen, como lo entregan', n0 + 1], [2, 'Resolución', n1 + 1]]
    pie = 'Sintaxis y Semántica de los Lenguajes · ' + titulo
    for i in pies:
        pag = out[i]; r = pag.rect
        pag.insert_text((40, r.height - 20), pie, fontsize=6.5, color=(.39, .45, .55))
        t = f'{i + 1} / {len(out)}'
        pag.insert_text((r.width - 40 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 20), t, fontsize=6.5, color=(.39, .45, .55))
    out.set_toc(toc)
    out.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    out.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    out.save(destino, garbage=4, deflate=True)
    return len(out)


SALIDAS = [
    ('p1', P1, os.path.join(MAT, 'p1', 'parciales', 'parciales-anteriores-resueltos.pdf'), 'Parciales anteriores resueltos · 1º parcial',
     'Los primeros parciales que pasaron por las fotos (2017 a 2024), teóricos y prácticos, con cada consigna resuelta.'),
    ('p2', P2, os.path.join(MAT, 'p2', 'parciales', 'parciales-anteriores-resueltos.pdf'), 'Parciales anteriores resueltos · 2º parcial',
     'Los segundos parciales y el simulacro (2022 a 2024): autómatas con pila, analizadores sintácticos, ALA, máquinas de Turing, complejidad y semántica.'),
    ('final', FIN, os.path.join(MAT, 'final', 'finales-anteriores-resueltos.pdf'), 'Finales anteriores resueltos',
     'Los finales de 2023 y 2024 que estaban en las fotos, con toda la materia: teoría, gramáticas, autómatas y máquinas.'),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fuente'); ap.add_argument('--html')
    a = ap.parse_args()
    if not CHROMIUM: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    css_f = fuentes(os.path.abspath(a.fuente) if a.fuente else None)
    for parte, mod, destino, titulo, bajada in SALIDAS:
        exs = mod.examenes()
        n = armar_pdf(parte, titulo, bajada, exs, destino, css_f, a.html)
        print(os.path.relpath(destino, RAIZ), n, 'páginas ·', len(exs), 'exámenes ·', sum(len(x['q']) for x in exs), 'consignas ·', len(mod.QUIZ), 'al quiz')


if __name__ == '__main__':
    main()
