#!/usr/bin/env python3
# Sistemas Operativos (15): arma el material elegido de material/sistemas-operativos/ a partir del ZIP del dueño
# (descomprimido en ORIGEN).
#  - Teórico: el resumen completo (109 págs., las 7 unidades), partido por parcial: U1 a U3 hasta el cambio de proceso
#    (1º), U3 desde hilos y U4 (2º), U5 a U7 (3º). Las filminas de la cátedra dicen lo mismo en unas 600 hojas.
#  - Práctico: las guías de repaso de la cátedra, resueltas: integral de U1 y U2 + último repaso (1º), procesos +
#    memoria (2º) y la guía general del 3º (shell scripts, usuarios y grupos, discos, impresión).
# A todos se les borran los metadatos y se tapan los nombres (sin escribirlos acá: el repo es público): el encabezado
# del resumen con el nombre del autor y los números de página rotos de Word; en las guías, «Autor…», «Elaborado por…»,
# «Resolución: …» y los comentarios con el nombre del docente, y el usuario de las rutas (/home/…, «Usuario: …», -U …),
# que se reemplaza por «user».
# Uso, desde la raíz:  python3 herramientas/quiz/sop_material.py --origen CARPETA_DEL_ZIP
# Después: python3 herramientas/miniaturas.py
import argparse, glob, os, re
import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'sistemas-operativos')

RESUMEN = 'SOP - RESUMEN COMPLETO 01 TEORICO.pdf'
PARTES = {   # páginas (desde 1) del resumen
    'p1/teorico/resumen-u1-u2-u3-procesos.pdf': (1, 38, 'Resumen · U1 Introducción, U2 Archivos y U3 Procesos (estados, PCB, cambio de proceso)'),
    'p2/teorico/resumen-u3-hilos-planificacion-u4-memoria.pdf': (39, 77, 'Resumen · U3 Hilos, SMP, concurrencia, planificación e interbloqueo · U4 Memoria'),
    'p3/teorico/resumen-u5-es-u6-seguridad-u7-distribuido.pdf': (78, 109, 'Resumen · U5 Entrada/Salida, U6 Seguridad y U7 Procesamiento distribuido'),
}
P1 = '1° Parcial*/PRACTICO/'
P2 = '2° Parcial*/PRACTICO/'
GUIAS = {
    'p1/practico/guias-de-repaso-resueltas.pdf': ([P1 + 'REPASO 01.pdf', P1 + 'REPASO 02.PDF'],
                                                  'Guías de repaso resueltas · integral U1 y U2 + último repaso del 1º parcial'),
    'p2/practico/guias-de-repaso-resueltas.pdf': ([P2 + 'REPASO 01.pdf', P2 + 'REPASO 03.pdf'],
                                                  'Guías de repaso resueltas · procesos y memoria (2º parcial)'),
    'p3/practico/guia-de-repaso-resuelta.pdf': (['3° Parcial/PRACTICO/REPASO/RESUELTO/SOP 2k10 - 2022 - RESOLUCIÓN - Guía de repaso general para el tercer parcial práctico.pdf'],
                                                'Guía de repaso general resuelta · 3º parcial práctico'),
}

# Los nombres no se escriben acá (el repo es público): se sacan del material mismo, de los renglones que los presentan
# («Resumen SOP – …», «Autor…:», «Elaborado por …», «Resolución: …») y del usuario de la máquina («X@X-VirtualBox»,
# «Usuario: X»), que también se cambia en las rutas /home/X. Después se tapan
# donde aparezcan, con el apellido solo o con hasta dos nombres o un «Ing.»/«Esp.» delante.
NOMBRE = r'[A-ZÁÉÍÓÚ][a-záéíóúñ]+(?:[ \t]+[A-ZÁÉÍÓÚ][a-záéíóúñ]+)+'
PRESENTA = [re.compile(r'Resumen SOP\s*[–-]\s*(' + NOMBRE + ')'),
            re.compile(r'(?:Autor[^:]{0,60}|Elaborado por|Resolución):?\s*(?:Esp\.\s*)?(?:Ing\.\s*)?(' + NOMBRE + ')')]
USUARIO_MAQ = re.compile(r'\b([a-z][a-z0-9_]*)@\1-|Usuario:[ \t]*([a-z][a-z0-9_]*)')   # «X@X-VirtualBox», «Usuario: X»
DEJAVU = '/usr/share/fonts/truetype/dejavu'
NUM_PAGINA = r'^\s*\d+\s*/\s*\d*\s*$'                                     # «29 / 16»: números de página rotos de Word
TAPAR, USUARIO = [re.compile(NUM_PAGINA)], None


def preparar(origen, archivos):
    """arma TAPAR y USUARIO con los nombres y el usuario que aparecen en el material"""
    global TAPAR, USUARIO
    apellidos, usuarios = set(), set()
    for f in archivos:
        for pg in pymupdf.open(os.path.join(origen, f)):
            t = pg.get_text()
            for p in PRESENTA:
                apellidos |= {m.group(1).split()[-1] for m in p.finditer(t)}
            usuarios |= {a or b for a, b in USUARIO_MAQ.findall(t)}
    usuarios -= {'user'}
    alguno = '|'.join(sorted(map(re.escape, apellidos)))
    persona = r'(?:Esp\.\s*)?(?:Ing\.\s*)?(?:[A-ZÁÉÍÓÚ][a-záéíóúñ]+\s+){0,2}(?:' + alguno + r')\b\.?'
    TAPAR = [re.compile(NUM_PAGINA)] + ([re.compile(p) for p in (
        r'\s*[–-]\s*(?:Resolución:\s*)?' + persona,
        r'#\s*(?:Resolución:\s*)?' + persona,
        r'(?:Autor[^:]{0,60}|Elaborado por|Resolución):\s*' + persona,
        r'\s*[-:–]\s*' + persona,
        persona)] if apellidos else [])
    USUARIO = re.compile(r'\b(?:' + '|'.join(sorted(map(re.escape, usuarios))) + r')\b') if usuarios else None
    print(f'Se tapan {len(apellidos)} apellidos y {len(usuarios)} usuarios (sacados del material).')


def renglones(pg):
    out = []
    for b in pg.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            chars = [(c['c'], c['bbox'], c['origin'], s['size'], (s['font'], s['flags']), s['color']) for s in l['spans'] for c in s['chars']]
            if chars: out.append((''.join(c[0] for c in chars), chars))
    return out


def fondo(pg, r):
    x = min(r.x1 + 2, pg.rect.x1 - 2)
    pix = pg.get_pixmap(dpi=72, clip=pymupdf.Rect(x, r.y0 + 1, x + 1, r.y0 + 2))
    return tuple(c / 255 for c in pix.pixel(0, 0)[:3])


def caja(chars, a, b):
    r = pymupdf.Rect(chars[a][1])
    for c in chars[a:b]: r |= pymupdf.Rect(c[1])
    return r


def limpiar_pagina(pg):
    tapar, cambiar = [], []
    for t, chars in renglones(pg):
        usados = []
        for p in TAPAR:
            for m in p.finditer(t):
                if m.end() <= m.start() or any(m.start() < b and a < m.end() for a, b in usados): continue
                usados.append((m.start(), m.end()))
                tapar.append(caja(chars, m.start(), m.end()))
        for m in (USUARIO.finditer(t) if USUARIO else ()):
            c = chars[m.start()]
            cambiar.append((caja(chars, m.start(), m.end()), c[2], c[3], c[4], c[5]))
    for r in tapar:
        pg.add_redact_annot(r + (.3, -.5, -.3, .5), fill=fondo(pg, r))
    for r, *_ in cambiar:
        pg.add_redact_annot(r + (0, -.3, 0, .3), fill=fondo(pg, r))
    if tapar or cambiar:
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    for r, origen, size, (font, flags), color in cambiar:      # «user» en el lugar del usuario, del mismo ancho
        mono = bool(flags & 8) or re.search('Courier|Mono|Consol', font)
        negrita = bool(flags & 16) or 'Bold' in font
        cursiva = bool(flags & 2) or re.search('Italic|Oblique', font)
        nombre = 'DejaVuSans' + ('Mono' if mono else '') + ('-' if negrita or cursiva else '') + ('Bold' if negrita else '') + ('Oblique' if cursiva else '')
        archivo = os.path.join(DEJAVU, nombre + '.ttf')
        if not os.path.exists(archivo):        # no hay DejaVu Sans cursiva: va la recta
            nombre = nombre.replace('Oblique', '').rstrip('-'); archivo = os.path.join(DEJAVU, nombre + '.ttf')
        fuente = pymupdf.Font(fontfile=archivo)
        tam = min(size * 1.05, size * r.width / fuente.text_length('user', fontsize=size))
        rgb = ((color >> 16) & 255, (color >> 8) & 255, color & 255)
        pg.insert_text(origen, 'user', fontsize=tam, fontname=nombre.replace('-', ''), fontfile=archivo, color=tuple(v / 255 for v in rgb))
    return len(tapar), len(cambiar)


def limpiar(d, titulo):
    cat = d.pdf_catalog()                     # el árbol de etiquetas de Word apunta a todas las hojas: sin él, cada parte
    for k in ('StructTreeRoot', 'MarkInfo'):  # se queda solo con sus imágenes
        d.xref_set_key(cat, k, 'null')
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    try: d.scrub(attached_files=True, clean_pages=False, embedded_files=True, hidden_text=False, javascript=True, metadata=True,
                 redactions=False, redact_images=0, remove_links=False, reset_fields=False, reset_responses=True, thumbnails=True, xml_metadata=True)
    except Exception: pass
    d.set_metadata({'title': titulo})


def guardar(d, ruta, titulo):
    limpiar(d, titulo)
    d.subset_fonts()
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    d.save(ruta, garbage=4, deflate=True)
    print(f'{os.path.relpath(ruta, RAIZ)}: {len(d)} págs., {os.path.getsize(ruta) // 1024} KB')


def ruta(origen, f):
    """la carpeta de cada parcial lleva la nota en el nombre: se busca por cómo empieza («1° Parcial*»)"""
    m = glob.glob(os.path.join(glob.escape(origen), *[p if '*' in p else glob.escape(p) for p in f.split('/')]))
    assert len(m) == 1, f
    return m[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--origen', required=True)
    a = ap.parse_args()
    fuentes = [RESUMEN] + [f for fs, _ in GUIAS.values() for f in fs]
    preparar(a.origen, [os.path.relpath(ruta(a.origen, f), a.origen) for f in fuentes])
    for dest, (desde, hasta, titulo) in PARTES.items():
        d = pymupdf.open(ruta(a.origen, RESUMEN))
        d.select(list(range(desde - 1, hasta)))
        for pg in d: limpiar_pagina(pg)
        guardar(d, os.path.join(MAT, dest), titulo)
    for dest, (fuentes, titulo) in GUIAS.items():
        d = pymupdf.open()
        for f in fuentes: d.insert_pdf(pymupdf.open(ruta(a.origen, f)))
        for pg in d: limpiar_pagina(pg)
        guardar(d, os.path.join(MAT, dest), titulo)


if __name__ == '__main__':
    main()
