#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): las guías de ejercicios 2023 de la cátedra, con la solución de cada uno.
Fuente: herramientas/quiz/fuentes/aed/guias-2023/ (enunciados en Markdown y soluciones en Python, tal como los publicó la
cátedra; en la Guía 04 el ejemplo con el nombre y el mail de un docente se cambió por uno inventado).
Arma un PDF por parcial (enunciado y solución de cada ejercicio, agrupados por guía) y un ZIP con el código y los datos:
  material/algoritmos-y-estructuras-de-datos/pN/practico/guias-de-ejercicios-resueltos.pdf y guias-codigo.zip
Desde la raíz:  python3 herramientas/quiz/aed_guias.py
"""
import glob, html, os, re, subprocess, sys, tempfile, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A  # noqa: E402  (para encontrar Chromium)

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
FUENTE = os.path.join(AQUI, 'fuentes', 'aed', 'guias-2023')
MAT = os.path.join(RAIZ, 'material', 'algoritmos-y-estructuras-de-datos')
E = lambda s: html.escape(s, quote=False)

# Las guías de cada parcial, con el título de la lista de la cátedra
PARTES = {
    'p1': ('fichas 01 a 09', [('Guia 01', 'Fundamentos de programación'), ('Guia 02', 'Estructuras secuenciales'),
                              ('Guia 03', 'Tipos estructurados básicos'), ('Guia 04', 'Estructuras condicionales'),
                              ('Guia 05', 'Estructuras condicionales: variantes'), ('Guia 06', 'Ciclo while'),
                              ('Guia 07', 'Ciclo for'), ('Guia 08', 'Ciclo for y ejercicios del 1º parcial'),
                              ('Guia 09', 'Ciclos: variantes y ejercicios del 1º parcial'),
                              ('Guia 10', 'Procesamiento de secuencias de caracteres')]),
    'p2': ('fichas 10 a 14', [('Guia 11', 'Secuencias de caracteres 2 (con funciones y archivos)'),
                              ('Guia 12', 'Programación modular'), ('Guia 13', 'Módulos y paquetes'),
                              ('Guia 14', 'Recursividad y simulacros del 2º parcial'),
                              ('Guia Repaso Parcial 2', 'Repaso para el 2º parcial')]),
    'p3': ('fichas 15 a 22', [('Guia 15', 'Arreglos unidimensionales'), ('Guia 16', 'Ordenamiento y búsqueda'),
                              ('Guia 17', 'Arreglos: casos de estudio I'), ('Guia 18', 'Arreglos: casos de estudio II'),
                              ('Guia 19', 'Registros y objetos'), ('Guia 20', 'Arreglos de objetos'),
                              ('Guia 21', 'Arreglos bidimensionales'), ('Guia 22', 'Ordenamiento'),
                              ('Guia Repaso Parcial 3', 'Repaso para el 3º parcial')]),
    'p4': ('fichas 23 a 27', [('Guia 23', 'Archivos binarios'), ('Guia 24', 'Archivos de texto y CSV')]),
}

CSS = """
@page { size: A4; margin: 14mm 14mm 15mm; }
body { font-family: Carlito, Calibri, 'DejaVu Sans', sans-serif; font-size: 10.6pt; line-height: 1.36; color: #111; margin: 0; }
h1 { font-size: 18pt; margin: 0 0 2pt; } .sub { color: #555; font-size: 10pt; margin-bottom: 8pt; border-bottom: .8pt solid #000; padding-bottom: 5pt; }
.indice { columns: 2; font-size: 9.6pt; margin: 4pt 0 0; } .indice p { margin: 0 0 2pt; break-inside: avoid; }
h2 { font-size: 14pt; margin: 0 0 6pt; color: #1e3a8a; border-bottom: 1.2pt solid #1e3a8a; padding-bottom: 2pt; break-before: page; }
.ej { margin: 10pt 0 4pt; }
h3 { font-size: 11.6pt; margin: 0 0 3pt; break-after: avoid; } h3 .n { color: #1e3a8a; }
h4 { font-size: 10.6pt; margin: 6pt 0 2pt; break-after: avoid; }
p { margin: 0 0 4pt; } ul, ol { margin: 1pt 0 5pt 15pt; padding: 0; } li { margin: 1pt 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.8pt; }
.sol { font-size: 9pt; color: #166534; font-weight: bold; margin: 5pt 0 1pt; letter-spacing: .3pt; break-after: avoid; }
.arch { font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt; color: #475569; margin: 3pt 0 0; break-after: avoid; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; line-height: 1.28; background: #f8fafc; border: .6pt solid #cbd5e1;
      padding: 4pt 6pt; white-space: pre-wrap; margin: 1pt 0 6pt; }
.datos { font-size: 9pt; color: #555; margin: 0 0 4pt; }
table { border-collapse: collapse; margin: 3pt 0 6pt; font-size: 9.6pt; } td, th { border: .6pt solid #666; padding: 2pt 7pt; } th { background: #f1f5f9; }
img { max-width: 70%; max-height: 220pt; display: block; margin: 4pt 0; }
"""


def inline(t, base):
    """Negrita, cursiva, código, imágenes y enlaces de una línea de Markdown (lo demás se escapa)."""
    guardado = []
    def guardar(h):
        guardado.append(h); return f'\x00{len(guardado) - 1}\x00'
    t = re.sub(r'`([^`]+)`', lambda m: guardar(f'<code>{E(m.group(1))}</code>'), t)
    t = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', lambda m: guardar(
        f'<img src="file://{os.path.normpath(os.path.join(base, m.group(2).replace("%20", " ")))}" alt="{E(m.group(1))}">'), t)
    t = re.sub(r'\[([^\]]*)\]\(([^)]+)\)', lambda m: m.group(1), t)
    t = re.sub(r'</?(strong|b|br|em|i|sub|sup)\s*/?>', lambda m: guardar(m.group(0)), t)
    t = re.sub(r'<span[^>]*>|</span>', '', t)
    t = E(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = re.sub(r'(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)', r'<i>\1</i>', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: guardado[int(m.group(1))], t)


def markdown(texto, base, saltar_titulo=True):
    """Markdown simple de las guías: títulos, párrafos, listas anidadas, tablas e imágenes."""
    lineas = texto.replace('\r', '').split('\n')
    if saltar_titulo:   # el título del ejercicio ya va arriba
        while lineas and not lineas[0].strip(): lineas.pop(0)
        if lineas and lineas[0].lstrip().startswith('#'): lineas.pop(0)
    out, parrafo, pila = [], [], []   # pila de listas abiertas: (sangría, 'ul'|'ol')

    def cerrar_parrafo():
        if parrafo: out.append('<p>' + '<br>'.join(inline(x, base) for x in parrafo) + '</p>'); parrafo.clear()

    def cerrar_listas(hasta=-1):
        while pila and pila[-1][0] > hasta:
            out.append(f'</li></{pila.pop()[1]}>')

    i = 0
    while i < len(lineas):
        l = lineas[i]; s = l.strip(); sang = len(l) - len(l.lstrip(' ')) + 4 * (len(l) - len(l.lstrip('\t')))
        if not s:
            cerrar_parrafo(); i += 1; continue
        m = re.match(r'^(#{1,6})\s*(.*)$', s)
        if m:
            cerrar_parrafo(); cerrar_listas()
            out.append(f'<h4>{inline(m.group(2).strip(), base)}</h4>'); i += 1; continue
        if s.startswith('|'):
            cerrar_parrafo(); cerrar_listas()
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith('|'):
                celdas = [c.strip() for c in lineas[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in celdas if c): filas.append(celdas)
                i += 1
            out.append('<table>' + ''.join('<tr>' + ''.join(f'<{"th" if k == 0 else "td"}>{inline(c, base)}</{"th" if k == 0 else "td"}>'
                                                            for c in f) + '</tr>' for k, f in enumerate(filas)) + '</table>')
            continue
        m = re.match(r'^([-*+]|\d+[.)])\s+(.*)$', s)
        if m:
            cerrar_parrafo()
            tipo = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if pila and sang < pila[-1][0]: cerrar_listas(sang)
            if pila and pila[-1][0] == sang and pila[-1][1] == tipo:
                out.append('</li><li>')
            else:
                if pila and pila[-1][0] == sang: cerrar_listas(sang - 1)
                inicio = f' start="{int(m.group(1)[:-1])}"' if tipo == 'ol' and m.group(1)[:-1] != '1' else ''
                out.append(f'<{tipo}{inicio}><li>'); pila.append((sang, tipo))
            out.append(inline(m.group(2), base)); i += 1; continue
        if pila and sang > 0:      # sigue el ítem anterior
            out.append(' ' + inline(s, base)); i += 1; continue
        cerrar_listas()
        parrafo.append(s.rstrip()); i += 1
    cerrar_parrafo(); cerrar_listas()
    return '\n'.join(out)


def ejercicios(carpeta):
    """Los ejercicios de una guía en el orden de su lista: (título, md, [soluciones .py], [datos])."""
    dirg = os.path.join(FUENTE, carpeta)
    lista = open(os.path.join(dirg, 'readme.md'), encoding='utf-8').read()
    orden = []
    for l in lista.split('\n'):
        m = re.match(r'^\s*\d+[.)]\s*\[(.*)\]\(([^)]+\.md)\)\s*$', l.strip())
        if m: orden.append((m.group(1).strip(), os.path.normpath(os.path.join(dirg, m.group(2).replace('%20', ' ')))))
    vistos = {md for _, md in orden}
    for md in sorted(glob.glob(dirg + '/**/*.md', recursive=True)):
        if not md.endswith('readme.md') and md not in vistos: orden.append(('', md))
    usados, res = set(), []
    for titulo, md in orden:
        b = os.path.splitext(os.path.basename(md))[0]; dmd = os.path.dirname(md)
        patron = re.compile(re.escape(b) + r'(?![0-9])')
        if os.path.basename(dmd) == b:
            arch = [os.path.join(r, a) for r, _, fs in os.walk(dmd) for a in fs]
        else:
            arch = [os.path.join(dmd, a) for a in os.listdir(dmd) if patron.match(a) and os.path.isfile(os.path.join(dmd, a))]
            for sub in os.listdir(dmd):
                if patron.match(sub) and os.path.isdir(os.path.join(dmd, sub)):
                    arch += [os.path.join(r, a) for r, _, fs in os.walk(os.path.join(dmd, sub)) for a in fs]
        py = sorted((a for a in arch if a.endswith('.py')), key=lambda a: (os.path.basename(a) in ('main.py', 'principal.py'), a))
        datos = sorted(a for a in arch if a.endswith(('.txt', '.csv')))
        usados.update(py)
        if not titulo:
            t = open(md, encoding='utf-8').read().strip().split('\n')[0]
            titulo = t.lstrip('#').strip() if t.startswith('#') else f'Ejercicio {len(res) + 1}'
        res.append((titulo, md, py, datos))
    sueltos = [p for p in glob.glob(dirg + '/**/*.py', recursive=True) if p not in usados]
    return res, sueltos


def limpiar(codigo):
    return re.sub(r"^_?_author__\s*=.*\n+", '', codigo.replace('\t', '    ')).rstrip() + '\n'


def armar(parte, ch, tmp):
    rango, guias = PARTES[parte]
    cuerpo, indice, total, todos = [], [], 0, []
    for carpeta, nombre in guias:
        ejs, sueltos = ejercicios(carpeta)
        if sueltos: print('  sin enunciado en', carpeta, [os.path.relpath(s, FUENTE) for s in sueltos])
        etiqueta = carpeta.replace('Guia ', 'Guía ').replace('Guía Repaso Parcial', 'Repaso del parcial')
        cab = f'{etiqueta} · {nombre}' if not carpeta.startswith('Guia Repaso') else nombre
        indice.append(f'<p><b>{E(cab)}</b> · {len(ejs)} ejercicios</p>')
        cuerpo.append(f'<h2>{E(cab)}</h2>')
        for k, (titulo, md, py, datos) in enumerate(ejs, 1):
            total += 1
            h = [f'<div class="ej"><h3><span class="n">{k}.</span> {E(titulo)}</h3>',
                 markdown(open(md, encoding='utf-8').read(), os.path.dirname(md))]
            if datos:
                h.append('<p class="datos">Datos: ' + ', '.join(f'<code>{E(os.path.basename(d))}</code>' for d in datos) + ' (en el ZIP).</p>')
            if py:
                h.append('<div class="sol">SOLUCIÓN</div>')
                for p in py:
                    if len(py) > 1: h.append(f'<div class="arch">{E(os.path.relpath(p, os.path.dirname(md)))}</div>')
                    h.append(f'<pre>{E(limpiar(open(p, encoding="utf-8").read()))}</pre>')
            h.append('</div>')
            cuerpo.append(''.join(h))
            todos += py + datos + [md]
    titulo = f'Guías de ejercicios resueltos · {rango}'
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
           f'<h1>{titulo}</h1><div class="sub">Las guías de la cátedra 2023: cada ejercicio con su enunciado y la solución '
           f'de la cátedra · {total} ejercicios · el código y los archivos de datos están en el ZIP de al lado</div>'
           f'<div class="indice">{"".join(indice)}</div>{"".join(cuerpo)}</body></html>')
    hpath = os.path.join(tmp, parte + '.html'); open(hpath, 'w', encoding='utf-8').write(doc)
    crudo = os.path.join(tmp, parte + '.pdf')
    subprocess.run([ch, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                    '--no-first-run', '--allow-file-access-from-files', f'--print-to-pdf={crudo}', 'file://' + hpath], check=True, capture_output=True)
    import pymupdf
    d = pymupdf.open(crudo)
    # marcadores: una entrada por guía
    toc = []
    for i, pg in enumerate(d):
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                t = ''.join(s['text'] for s in l['spans']).strip()
                if l['spans'] and l['spans'][0]['size'] > 13 and any(t.startswith(x) for x in ('Guía ', 'Repaso ')):
                    toc.append([1, t, i + 1])
    d.set_toc(toc)
    d.set_metadata({'title': f'AED · {titulo}', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    dest = os.path.join(MAT, parte, 'practico')
    os.makedirs(dest, exist_ok=True)
    salida = os.path.join(dest, 'guias-de-ejercicios-resueltos.pdf')
    d.save(salida, garbage=4, deflate=True)
    z = os.path.join(dest, 'guias-codigo.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for a in sorted(set(todos)):
            rel = os.path.relpath(a, FUENTE).replace('Guia ', 'Guia-')
            zf.writestr(zipfile.ZipInfo(rel, (2023, 1, 1, 0, 0, 0)),
                        limpiar(open(a, encoding='utf-8').read()) if a.endswith('.py') else open(a, 'rb').read(),
                        compress_type=zipfile.ZIP_DEFLATED)
    print(os.path.relpath(salida, RAIZ), len(d), 'hojas,', total, 'ejercicios ·', os.path.getsize(z) // 1024, 'KB de ZIP')
    return total, len(d)


if __name__ == '__main__':
    ch = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte in (sys.argv[1:] or PARTES):
            armar(parte, ch, tmp)
