# Sintaxis y Semántica · la hoja de cada examen «en papel», como la entrega la cátedra, con lo que escribiría a mano
# alguien que lo resolvió (letra Caveat en birome azul; en rojo, lo que marcó el docente). Después de la hoja va la
# resolución de siempre (ssl_parciales.py arma el PDF: hoja, resolución, hoja, resolución…).
#
# La hoja copia el formato de la cátedra: escudo de la UTN y facultad a la izquierda, el título del examen, la materia y el
# tema al centro, nota, curso, fecha y docente a la derecha, el renglón de «Apellido y Nombres / Legajo», la tabla de
# consignas con el puntaje en la segunda columna y el pie con el ciclo lectivo. Letra Calibri (Carlito, que mide igual).
# Lo escrito a mano sale de la misma resolución: la respuesta corta de cada consigna (lo que va resaltado en verde) y las
# notas de lo que marcó el docente en las hojas corregidas.
import base64, html, os, re, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
MANO = os.path.join(AQUI, 'fuentes-mano')
ESCUDO_DE = os.path.join(AQUI, 'fuentes', 'dsi3', 'recuperatorio-2025-11-29-fia.pdf')

CSS = """
@font-face { font-family: Mano; src: url('file://%(m)s/caveat-latin-500-normal.woff2'); font-weight: 400 600; }
@font-face { font-family: Mano; src: url('file://%(m)s/caveat-latin-700-normal.woff2'); font-weight: 700; }
@page { size: A4; margin: 12mm 13mm 14mm 13mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Carlito, Calibri, 'DejaVu Sans', sans-serif; font-size: 10.6pt; line-height: 1.25; color: #111; }
.cab { display: grid; grid-template-columns: 30% 40% 30%; align-items: center; border-bottom: .8pt solid #000; padding-bottom: 4pt; }
.uni { text-align: center; font-size: 6.4pt; line-height: 1.25; color: #333; }
.uni img { width: 17pt; display: block; margin: 0 auto 2pt; }
.tit { text-align: center; }
.tit .t1 { font-size: 14pt; font-weight: 700; }
.tit .t2 { font-size: 9.5pt; font-weight: 700; letter-spacing: .02em; margin-top: 1pt; }
.tit .t3 { font-size: 11pt; font-weight: 700; margin-top: 2pt; }
.datos { font-size: 9.6pt; line-height: 1.75; padding-left: 8pt; }
.alu { display: flex; justify-content: space-between; font-size: 11pt; margin: 7pt 2pt 5pt; }
table.cons { width: 100%; border-collapse: collapse; }
table.cons td { border: .7pt solid #000; padding: 4pt 6pt; vertical-align: top; }
table.cons td.n { width: 16pt; text-align: center; font-weight: 700; }
table.cons td.pt { width: 30pt; text-align: center; font-size: 9.5pt; }
table.cons tr { break-inside: avoid; }
.en p { margin: 0 0 3pt; } .en ul, .en ol { margin: 1pt 0 3pt 15pt; padding: 0; } .en li { margin: 1pt 0; }
.en .res { font-weight: 400; background: none; color: inherit; padding: 0; }
.en table.t { border-collapse: collapse; margin: 4pt 0; font-size: 9.5pt; }
.en table.t td, .en table.t th { border: .6pt solid #000; padding: 1pt 6pt; text-align: center; background: #fff; }
.en table.t th { font-weight: 700; }
.en .fig svg { max-width: 60%; }
.en .tip, .en .pie { display: none; }
.mano { font-family: Mano; color: #1d4ed8; font-size: 13.5pt; line-height: 1.06; margin: 5pt 0 2pt 4pt; transform: rotate(-.5deg); transform-origin: 0 0; }
.mano sup, .mano sub { font-size: .7em; }
.mano.rojo { color: #c81e1e; font-size: 12.5pt; transform: rotate(.4deg); }
.mano .tilde { font-weight: 700; }
.arriba { font-family: Mano; color: #15803d; font-size: 13pt; text-align: right; margin: -2pt 0 2pt; transform: rotate(-.8deg); }
.pie2 { display: flex; justify-content: space-between; font-size: 8.2pt; color: #333; margin-top: 6pt; }
sub, sup { font-size: .72em; line-height: 0; }
"""


def escudo_uri():
    import pymupdf
    d = pymupdf.open(ESCUDO_DE)
    info = min(d[0].get_image_info(xrefs=True), key=lambda i: i['width'] * i['height'])     # el escudo es la imagen chica
    return 'data:image/png;base64,' + base64.b64encode(d.extract_image(info['xref'])['image']).decode()


def _texto(h):
    return html.unescape(re.sub(r'<(?!/?su[bp]\b)[^>]+>', '', h)).strip()


def _corto(t, n):
    t = re.sub(r'\s+', ' ', t)
    if len(re.sub('<[^>]+>', '', t)) <= n: return t
    corte = t[:n]
    fin = max(corte.rfind('. '), corte.rfind(': '))         # mejor cortar donde termina una idea
    if fin > n * .45:
        return corte[:fin + 1]
    corte = corte[:max(corte.rfind(' '), n * 2 // 3)]
    return corte.rstrip(' ,;:·') + '…'


def _desde_ok(t, n):
    """el texto de un renglón, desde un poco antes de lo resaltado, recortado a n"""
    txt = _texto(t)
    if len(txt) <= n: return txt
    ok = _texto(re.search(r'<span class="res">(.*?)</span>', t, flags=re.S).group(1))
    i = txt.find(ok)
    if i > 25: txt = '…' + txt[i - 20:]
    return _corto(txt, n)


def a_mano(rta):
    """lo que alguien escribiría en la hoja: los renglones de la resolución que tienen la respuesta resaltada, recortados.
    Si la consigna tiene varios ítems (una lista con respuesta en cada uno), una línea corta por ítem, numerada."""
    items = re.findall(r'<li>(.*?)</li>', rta, flags=re.S)
    con_ok = [(i, t) for i, t in enumerate(items, 1) if '<span class="res">' in t]
    if len(con_ok) >= 3:
        return '<br>'.join(f'{i}) {_desde_ok(t, 78)}' for i, t in con_ok[:9])
    trozos = [t for t in re.split(r'</p>|</li>|</div>|<br\s*/?>', rta) if '<span class="res">' in t]
    partes, largo = [], 0
    for t in trozos:
        txt = _desde_ok(t, 150)
        if partes and largo + len(txt) > 240: break
        partes.append(txt); largo += len(txt)
    if not partes and '<table' in rta:                      # la respuesta es una tabla: una línea por fila
        filas = re.findall(r'<tr>(.*?)</tr>', rta, flags=re.S)[1:]
        lineas = []
        for f in filas[:8]:
            c = [_texto(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', f, flags=re.S)]
            if len(c) >= 2: lineas.append(f'{_corto(c[0], 30)} → {_corto(c[-1], 46)}')
        if lineas: return '<br>'.join(lineas)
    if not partes:
        primero = re.search(r'<p>(.*?)</p>', rta, flags=re.S)
        t = _texto(primero.group(1)) if primero else _texto(rta)
        partes = [_corto(t, 150)]
    return '→ ' + ' <br>→ '.join(partes)


def ojo(rta):
    """lo que marcó el docente (las notas amarillas de la resolución), en rojo"""
    out = []
    for x in re.findall(r'<div class="tip">(.*?)</div>', rta, flags=re.S):
        t = _texto(x)
        if 'docente' in t or 'corregida' in t or 'marc' in t:
            out.append('ojo: ' + _corto(re.sub(r'^En (la|una) hoja corregida,?\s*', '', t), 150))
    return out


def datos(x, parte):
    t = x['t']
    fecha = (re.search(r'\d{2}/\d{2}/\d{4}', t) or [None])[0]
    if 'Simulacro' in t:
        t1 = 'Simulacro ' + ('Primera' if parte == 'p1' else 'Segunda') + ' Evaluación Parcial'
    elif parte == 'final':
        t1 = 'Examen Final'
    else:
        t1 = ('Primera' if parte == 'p1' else 'Segunda') + ' Evaluación Parcial'
    tema = re.search(r'Temas? [AB](?: y [AB])?', t)
    extra = [s for s in ('Teórico', 'Práctico') if s in t]
    t3 = ' · '.join(([tema.group(0).upper()] if tema else []) + [e.upper() for e in extra]) or ('TEMA ÚNICO' if parte != 'final' else '')
    anio = fecha[-4:] if fecha else (re.search(r'(20\d\d)', t + x['sub']) or [None, ''])[1]
    return t1, t3, fecha or '…… / …… / ……', anio


def hoja(x, parte):
    """el cuerpo HTML de la hoja del examen, con lo escrito a mano"""
    t1, t3, fecha, anio = datos(x, parte)
    filas = ''
    for n, pts, en, rta in x['q']:
        notas = f'<div class="mano">{a_mano(rta)}</div>' + ''.join(f'<div class="mano rojo">{o}</div>' for o in ojo(rta))
        filas += f'<tr><td class="n">{html.escape(n.split(" ")[0])}</td><td class="pt">{html.escape(pts.replace(" puntos", "").replace("puntos", ""))}</td><td><div class="en">{en}</div>{notas}</td></tr>'
    return (f'<div class="arriba">así lo entregan · a mano, la respuesta corta · la resolución completa sigue después del examen</div>'
            f'<div class="cab"><div class="uni"><img src="{escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>Ing. en Sistemas de Información</div>'
            f'<div class="tit"><div class="t1">{t1}</div><div class="t2">SINTAXIS Y SEMÁNTICA DE LOS LENGUAJES</div><div class="t3">{t3}</div></div>'
            f'<div class="datos">Nota: ……… (………………)<br>Curso: 2K…… Fecha: {fecha}<br>Docente: ………………………</div></div>'
            f'<div class="alu"><span>Apellido y Nombres: …………………………………………………………</span><span>Legajo: ………………</span></div>'
            f'<table class="cons">{filas}</table>'
            f'<div class="pie2"><span>↑ La segunda columna indica el puntaje de cada consigna.</span><span>Ciclo lectivo: {anio or "……"}</span></div>')


def a_pdf(cuerpo, destino, chromium):
    doc = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS.replace("%(m)s", MANO)}</style></head><body>{cuerpo}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'hoja.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h], check=True, capture_output=True)
