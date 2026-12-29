#!/usr/bin/env python3
# Paradigmas de Programación (14): arma el material elegido de material/paradigmas-de-programacion/ a partir del ZIP del
# dueño (descomprimido en ORIGEN).
#  - Teórico: el apunte de la cátedra de cada unidad (más corto y claro que las filminas, que dicen lo mismo).
#  - Práctico del 1º parcial: el instructivo de Pharo (instalarlo, crear clases, guardar y cargar el .st).
#  - Enunciados de la cátedra (casos de estudio, modelos de 2º parcial y TP): van a herramientas/quiz/fuentes/ppr/, de donde
#    los toma ppr_parciales.py para armar cada uno resuelto.
# A todos se les borran los metadatos y se tapan los nombres del plantel: el bloque «EL PRESENTE CAPÍTULO HA SIDO
# ELABORADO… POR:» con la lista de docentes, los comentarios «"Autor: Ing. …"» de los ejemplos de la Unidad 3, la cita con
# los apellidos de los autores del apunte viejo (Unidad 6), el usuario de Windows que se ve en el título de las capturas del
# instructivo y el link a un video de autor desconocido (caso de estudio 2 del 2º parcial).
# Uso, desde la raíz:  python3 herramientas/quiz/ppr_material.py --origen CARPETA_DEL_ZIP
# Después: python3 herramientas/miniaturas.py
import argparse, glob, os, re
import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'paradigmas-de-programacion')
FUENTES = os.path.join(AQUI, 'fuentes', 'ppr')

MOD = 'PARCIALES/Modelos de Parciales - Para estudio/'
TEORICO = {
    'p1/teorico/unidad-1-lenguajes-y-paradigmas.pdf': ('TEORICO/unidad 1.pdf', 'Unidad 1 · Introducción a los lenguajes y paradigmas de programación'),
    'p1/teorico/unidad-2-paradigma-imperativo.pdf': ('TEORICO/Unidad 2.pdf', 'Unidad 2 · Paradigma imperativo'),
    'p1/teorico/unidad-3-paradigma-orientado-a-objetos.pdf': ('TEORICO/Unidad 3.pdf', 'Unidad 3 · Paradigma orientado a objetos (Smalltalk)'),
    'p2/teorico/unidad-4-paradigma-funcional.pdf': ('TEORICO/Unidad 4.pdf', 'Unidad 4 · Paradigma funcional (Haskell)'),
    'p2/teorico/unidad-5-paradigma-logico.pdf': ('TEORICO/Unidad 5.pdf', 'Unidad 5 · Paradigma lógico (Prolog)'),
    'p2/teorico/unidad-6-elementos-constitutivos.pdf': ('TEORICO/Unidad 6.pdf', 'Unidad 6 · Elementos constitutivos de los lenguajes'),
    'p1/practico/instructivo-pharo.pdf': ('InstructivoPharo8.0.pdf', 'Instructivo · Pharo Launcher y Pharo 8.0'),
}
ENUNCIADOS = {
    'p1-caso-1-examenes.pdf': MOD + '1°Parcial/1° Parcial - Caso Estudio 1/1°Parcial - Caso de estudio 01 - Enunciado.pdf',
    'p1-caso-3-aviones.pdf': MOD + '1°Parcial/1° Parcial - Caso Estudio 3/1° Parcial - Caso Estudio 3 - Enunciado.pdf',
    'p2-caso-1.pdf': MOD + '2° Parcial/2° Parcial - Caso Estudio 1/2° Parcial - Caso Estudio 1.pdf',
    'p2-caso-2-2021.pdf': MOD + '2° Parcial/2° Parcial - Caso Estudio 2/SEGUNDO PARCIAL PRACTICO 1-1 2021.pdf',
    'p2-modelo-2018-recuperatorio.pdf': MOD + '2° Parcial/2°Parcial - Modelo 01.pdf',
    'p2-modelo-2021-envios.pdf': MOD + '2° Parcial/2°Parcial - Modelo 02.pdf',      # el Modelo 05 es el mismo
    'p2-modelo-2022-cine.pdf': MOD + '2° Parcial/2°Parcial - Modelo 04.pdf',
    'tp1-objetos.pdf': 'TP´s/TP1 - (*)/TP1 - Enunciado en Word.pdf',
    'tp2-funcional.pdf': 'TP´s/TP2 - (*)/TP2 - programación funcional - 2024 - 1C.pdf',
    'tp3-logico.pdf': 'TP´s/TP3 - (*)/Trabajo práctico nro. 3 programación lógica.pdf',
}

# Lo que se tapa, por renglón (sin escribir los nombres acá: el repo es público)
AUTOR_EJEMPLO = re.compile(r'"Autor: Ing\.[^"]*"')                       # comentarios de los ejemplos de la Unidad 3
CITA_AUTORES = re.compile(r'[A-Z][a-z]+/[A-Z][a-z]+/[A-Z][a-z]+')       # «Apellido/Apellido/Apellido» en la bibliografía
LINK_VIDEO = re.compile(r'Link del video explicativo:.*')
CARGO = re.compile(r'^\s*(MGTR|ESP|DR|ING)\.')


def renglones(pg):
    """[(texto, [(char, bbox)…])] de cada renglón de la hoja, en orden"""
    out = []
    for b in pg.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            chars = [(c['c'], c['bbox']) for s in l['spans'] for c in s['chars']]
            if chars: out.append((''.join(c for c, _ in chars), chars))
    out.sort(key=lambda r: (round(r[1][0][1][1]), r[1][0][1][0]))
    return out


def fondo(pg, r):
    """el color del fondo justo a la derecha del texto (blanco, o el celeste de los recuadros de código)"""
    x = min(r.x1 + 3, pg.rect.x1 - 2)
    pix = pg.get_pixmap(dpi=72, clip=pymupdf.Rect(x, r.y0 + 1, x + 1, r.y0 + 2))
    return tuple(c / 255 for c in pix.pixel(0, 0)[:3])


def tapar(d, patrones):
    for pg in d:
        rects = []
        rr = renglones(pg)
        for i, (t, chars) in enumerate(rr):
            # el bloque de autores: el renglón «… HA SIDO ELABORADO …» y los cargos y nombres que le siguen
            if 'HA SIDO ELABORADO' in t.upper():
                rects.append(pymupdf.Rect(chars[0][1]) | pymupdf.Rect(chars[-1][1]))
                for t2, ch2 in rr[i + 1:]:
                    if not t2.strip(): continue
                    if not CARGO.match(t2): break
                    rects.append(pymupdf.Rect(ch2[0][1]) | pymupdf.Rect(ch2[-1][1]))
            for p in patrones:
                for m in p.finditer(t):
                    r = pymupdf.Rect(chars[m.start()][1])
                    for _, bb in chars[m.start():m.end()]: r |= pymupdf.Rect(bb)
                    rects.append(r)
        for r in rects:
            pg.add_redact_annot(r + (-1, -1, 1, 1), fill=fondo(pg, r))
        if rects:
            pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)


# En puntos de la hoja: la barra de título que asoma entre los globos (pág. 11), la de la captura de «New package» (pág. 12)
# y el «commentStamp:» con el nombre de la profesora en la captura del File Browser (pág. 17).
VIOLETA, FONDO_CODIGO = (116, 77, 168), (42, 42, 42)
FIJOS = {10: [((195, 301.5, 227, 310), VIOLETA), ((265, 301.5, 308, 310), VIOLETA), ((353, 301.5, 381, 310), VIOLETA)],
         11: [((152, 344, 446, 353), VIOLETA)],
         16: [((254, 679.5, 378, 689), FONDO_CODIGO)]}


def titulos_capturas(d):
    """el título de las ventanas de Pharo en las capturas muestra la carpeta del usuario de Windows: se busca la barra
    violeta del título (la que tiene abajo el menú oscuro de Pharo) y se pinta encima con el mismo violeta, dejando el ícono"""
    violeta = lambda c: 85 < c[0] < 150 and 50 < c[1] < 105 and 140 < c[2] < 210
    oscuro = lambda c: max(c[:3]) < 70
    for pg in d:
        rects = []
        for im in pg.get_image_info(xrefs=True):
            r = pymupdf.Rect(im['bbox'])
            if r.width < 200: continue
            pix = pg.get_pixmap(dpi=100, clip=r)
            W, H = pix.width, pix.height
            frac = lambda y, f: sum(f(pix.pixel(x, y)) for x in range(0, W, 3)) / len(range(0, W, 3))
            ex = r.width / W
            y = 0
            while y < H:                                                        # puede haber más de una ventana en la imagen
                if frac(y, violeta) < .45: y += 1; continue
                y0 = y
                while y < H and frac(y, violeta) >= .25: y += 1
                if y < H - 2 and frac(y + 1, oscuro) >= .5 and y - y0 >= 4:     # con el menú oscuro de Pharo abajo
                    xs = [x for x in range(W) if violeta(pix.pixel(x, y0 + 1))]
                    a, b = min(xs), max(xs)
                    rects.append((pymupdf.Rect(r.x0 + (a + (b - a) * .035) * ex, r.y0 + y0 * ex, r.x0 + (a + (b - a) * .86) * ex, r.y0 + y * ex),
                                  pix.pixel((a + b) // 2, y0 + 1)))
                y += 1
        for rr, c in FIJOS.get(pg.number, []):                                  # los que el barrido no encuentra
            rects.append((pymupdf.Rect(rr), c))
        for rr, c in rects:
            pg.add_redact_annot(rr, fill=tuple(v / 255 for v in c[:3]))
        if rects:
            pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)


def limpiar(d, titulo):
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    try: d.scrub(attached_files=True, clean_pages=False, embedded_files=True, hidden_text=False, javascript=True, metadata=True,
                 redactions=False, redact_images=0, remove_links=False, reset_fields=False, reset_responses=True, thumbnails=True, xml_metadata=True)
    except Exception: pass
    d.set_metadata({'title': titulo})


def guardar(d, ruta, titulo):
    limpiar(d, titulo)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    d.save(ruta, garbage=4, deflate=True)
    print(f'{os.path.relpath(ruta, RAIZ)}: {len(d)} págs., {os.path.getsize(ruta) // 1024} KB')



def ruta(origen, f):
    """algunas carpetas del ZIP llevan la nota en el nombre: acá van con «*» en su lugar y se buscan así"""
    m = glob.glob(os.path.join(glob.escape(origen), *[p if '*' in p else glob.escape(p) for p in f.split('/')]))
    assert len(m) == 1, f
    return m[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--origen', required=True)
    a = ap.parse_args()
    for dest, (f, titulo) in TEORICO.items():
        d = pymupdf.open(ruta(a.origen, f))
        tapar(d, [AUTOR_EJEMPLO] + ([CITA_AUTORES] if 'Unidad 6' in f else []))
        if 'Pharo' in f: titulos_capturas(d)
        guardar(d, os.path.join(MAT, dest), titulo)
    for dest, f in ENUNCIADOS.items():
        d = pymupdf.open(ruta(a.origen, f))
        tapar(d, [LINK_VIDEO])
        guardar(d, os.path.join(FUENTES, dest), os.path.splitext(dest)[0])


if __name__ == '__main__':
    main()
