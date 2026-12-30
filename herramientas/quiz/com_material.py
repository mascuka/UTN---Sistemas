#!/usr/bin/env python3
# Comunicación de Datos (21): arma el material elegido de material/comunicacion-de-datos/ a partir del ZIP del dueño
# (descomprimido en ORIGEN).
#  - Teórico: el resumen de 2023 hecho por alumnos («El mejor resumen de COM para aprobar directo», 328 hojas,
#    ordenado por clase) partido según los parciales de 2025: 1º = física, señales, teoría de la información,
#    capacidad, códigos de línea y modulación; 2º = PCM, sincronismo, multiplexación, serie y paralelo, RS-232,
#    IEEE 1284, USB, fibra, radioenlaces, antenas, satélites, inalámbricos y cableado estructurado; 3º = ISI, EMI,
#    jitter, latencia y diagrama de ojo, modelo OSI y última milla (dial-up, xDSL y cable módem). Lo que el resumen
#    no trae del 3º (control de errores y certificación del cableado) va con las filminas de la cátedra.
#  - Práctico: las heurísticas de la cátedra (guías de ejercicios con las respuestas), I a VII en el 1º, VIII y IX
#    en el 2º y X en el 3º.
# Se descartan la hoja 2 del resumen (enlaces a carpetas de Drive), el resumen para el final de 2021 (381 hojas,
# dice lo mismo y copia partes de un libro), el libro, las filminas que el resumen ya explica, el «paracaídas de
# emergencia» (lista de videos de otros canales), las hojas de fórmulas y las respuestas escaneadas de otra persona.
# A todos se les borran los metadatos y los enlaces; los nombres de docentes y del autor del resumen (pies de página
# y comentarios) se tapan o se cambian por «el profe» / «otro profe», y de los enlaces de YouTube se saca la lista.
# Las imágenes pesadas se recomprimen.
# Uso, desde la raíz:  python3 herramientas/quiz/com_material.py --origen CARPETA_DEL_ZIP
# Después: python3 herramientas/miniaturas.py
import argparse, glob, hashlib, os, re
import pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)   # avisos de funciones de sombreado de algunas filminas

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'comunicacion-de-datos')

RES = 'EL MEJOR RESUMEN DE COM*.pdf'
H = 'HEUR*STICA*/'
U4 = '3* Parcial/U4 - */U4_*'
VACIO = {k: '' for k in ('title', 'author', 'subject', 'keywords', 'creator', 'producer', 'creationDate', 'modDate')}


def pags(a, b):
    """Hojas a..b contadas desde 1, como se ven en el visor."""
    return range(a - 1, b)


# (destino, [(título del marcador, archivo, páginas o None = todas)])
ARMADO = {
    'p1/teorico/resumen-1er-parcial.pdf': [
        ('Física de las comunicaciones y decibeles', RES, pags(3, 16)),
        ('Señales, Fourier y ancho de banda', RES, pags(17, 33)),
        ('Velocidades, capacidad de canal y teoría de la información', RES, pags(34, 49)),
        ('Códigos de línea en banda base', RES, pags(62, 78)),
        ('Modulación analógica', RES, pags(79, 86)),
        ('Modulación digital', RES, pags(87, 95))],
    'p2/teorico/resumen-2do-parcial.pdf': [
        ('Digitalización (PCM)', RES, pags(50, 54)),
        ('Sincronismo', RES, pags(55, 61)),
        ('Multiplexación (FDM, TDM, E1 y T1, OFDM, WDM)', RES, pags(96, 102)),
        ('Transmisión serie y paralela', RES, pags(103, 105)),
        ('RS-232', RES, pags(106, 119)),
        ('IEEE 1284 (puerto paralelo)', RES, pags(120, 127)),
        ('USB', RES, pags(128, 143)),
        ('Fibra óptica', RES, pags(144, 161)),
        ('Radioenlaces', RES, pags(162, 171)),
        ('Propagación de ondas electromagnéticas', RES, pags(172, 185)),
        ('Problemas de propagación y antenas', RES, pags(186, 205)),
        ('Satélites', RES, pags(206, 213)),
        ('Tecnologías de acceso inalámbrico', RES, pags(214, 224)),
        ('Cableado estructurado', RES, pags(310, 328))],
    'p3/teorico/resumen-3er-parcial.pdf': [
        ('ISI y EMI', RES, pags(225, 233)),
        ('Jitter, latencia y diagrama de ojo', RES, pags(234, 246)),
        ('Modelo OSI y redes', RES, pags(247, 258)),
        ('Dial-up y hardware de última milla', RES, pags(259, 273)),
        ('xDSL', RES, pags(274, 296)),
        ('Cable módem', RES, pags(297, 309))],
    'p3/teorico/filminas-control-de-errores-y-certificacion.pdf': [
        ('Control de errores', U4 + 'Control de errores.pdf', pags(1, 26)),
        ('Certificación del cableado estructurado', U4 + 'Normalizaci*n y Certificaci*n*.pdf', pags(1, 27))],
    'p1/practico/heuristicas-1-a-7.pdf': [
        ('I. Atenuación y ganancia', H + '01 - *.pdf', None),
        ('II. Cálculo de atenuación de señales', H + '02 - *.pdf', None),
        ('III. Análisis de señales', H + '03 - *.pdf', None),
        ('IV. Teoría de la información', H + '04 - *.pdf', None),
        ('V. Capacidad de canal', H + '05 - *.pdf', None),
        ('VI. Velocidad de transmisión y códigos de línea', H + '06 - *.pdf', None),
        ('VII. Modulación', H + '07 - *.pdf', None)],
    'p2/practico/heuristicas-8-y-9.pdf': [
        ('VIII. PCM y multiplexación', H + '08 - *.pdf', None),
        ('IX. Enlace inalámbrico', H + '09 - *.pdf', None)],
    'p3/practico/heuristica-10.pdf': [
        ('X. Perturbaciones y control de errores', H + '10 -*.pdf', None)],
}

# Nombres de docentes y del autor del resumen. Para no escribirlos en el repo van por su huella (_huella del texto,
# en minúsculas). LINEA: el renglón entero se tapa (pies de página). FRASE: una o dos palabras se cambian por el
# texto que se indica ('' = se tapan; hasta cuatro palabras); se conservan los signos que tengan pegados (paréntesis, comas, puntos).
LINEA = {'7d95c34fdaea376f', 'a65c702b09e88254', '6be6a939962098bf', '0ab7976d2a2854e1', '0aa01e5a8bbb0656', 'a9b0a7a88e68b402'}
FRASE = {
    '1f45dfadf807c419': '', 'f18318b99284159b': '',
    'eb667ebbda902c8a': 'del profe', '73ba4b00bc2091a1': 'al profe', '19b5682928978a04': 'con el profe',
    '129250065aa035f0': 'el profe', 'b4a53bd82f8c8d4d': 'otro profe', '5a5ad3c9a74843ac': 'otro profe',
    '17da224b322f51f3': 'otro profe', '7d95c34fdaea376f': '', '076a89c23179cedf': '', '7fac0d0407d16331': '',
    'f1b4864f64ca8fdf': '', 'f522ac1a1a0b7af1': '',
}
# Nombres dibujados dentro de las capturas de filminas de las heurísticas (el pie «Lic. … » de cada filmina): (página
# del archivo de origen, rectángulo). Se tapan en la imagen y se pintan del color de la franja.
TAPAR_IMAGEN = {
    H + '03 - *.pdf': [(6, (94.6, 464.7, 131.6, 472.1))],
    H + '04 - *.pdf': [(5, (87.3, 299.3, 154.4, 307.6)), (5, (84.9, 651.6, 152.0, 660.9)), (6, (84.9, 359.5, 152.0, 368.8)),
                       (6, (85.8, 711.4, 153.3, 720.2)), (7, (89.0, 327.0, 156.1, 335.8)), (7, (84.9, 674.7, 152.0, 683.5)),
                       (8, (84.9, 317.5, 152.0, 325.6)), (8, (84.9, 610.3, 152.0, 618.6)), (9, (71.5, 313.3, 139.0, 321.6)),
                       (9, (71.9, 612.3, 139.0, 620.6)), (10, (84.9, 307.3, 152.0, 315.6)), (10, (86.1, 604.8, 153.2, 612.9)),
                       (11, (85.1, 340.3, 152.2, 348.6)), (11, (86.1, 632.6, 153.2, 641.0)), (12, (86.1, 314.2, 153.2, 322.2)),
                       (12, (85.4, 576.4, 152.5, 584.5)), (13, (87.0, 301.7, 154.2, 310.0)), (13, (86.1, 605.8, 153.2, 614.1)),
                       (14, (80.8, 317.3, 148.0, 325.6)), (14, (89.3, 612.6, 156.8, 620.6)), (15, (86.1, 304.0, 153.2, 312.1)),
                       (16, (78.8, 605.8, 146.0, 614.1)), (17, (86.1, 317.0, 153.2, 325.3)), (17, (152.2, 595.0, 211.2, 602.5)),
                       (17, (86.1, 621.0, 153.2, 629.3)), (18, (86.1, 312.0, 153.2, 320.3)), (18, (86.1, 619.0, 153.2, 627.3)),
                       (19, (81.5, 297.5, 167.2, 305.8))],
    H + '06 - *.pdf': [(5, (94.9, 292.2, 129.5, 299.8))],
    H + '09 - *.pdf': [(22, (58.9, 397.8, 129.5, 405.4))],
}
SIGNOS = '()[]¿?¡!.,;:«»"\'“”'
LISTA = re.compile(r'&(?:list|index|ab_channel)=[^&\s)]*')


def _huella(t):
    return hashlib.sha256(' '.join(t.split()).lower().encode()).hexdigest()[:16]


def _nucleo(w):
    """('(', 'nombre', ')') para '(Nombre)'."""
    i, j = 0, len(w)
    while i < j and w[i] in SIGNOS: i += 1
    while j > i and w[j - 1] in SIGNOS: j -= 1
    return w[:i], w[i:j], w[j:]


def uno(origen, patron):
    r = sorted(glob.glob(os.path.join(origen, patron)))
    assert len(r) == 1, f'{patron}: {len(r)} archivos'
    return r[0]


def letra(pg, r):
    """Tamaño de letra y altura de la línea base del texto que está en r (para que el reemplazo quede igual)."""
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for sp in l['spans']:
                if pymupdf.Rect(sp['bbox']).intersects(r): return sp['size'], sp['origin'][1]
    return r.height * .8, r.y1 - r.height * .2


def tapar(pg):
    renglones = {}
    for w in pg.get_text('words'):
        renglones.setdefault((w[5], w[6]), []).append(w)
    poner = []
    for ws in renglones.values():
        ws.sort(key=lambda w: w[7])
        if _huella(' '.join(w[4] for w in ws)) in LINEA:
            pg.add_redact_annot(pymupdf.Rect(ws[0][:4]) | pymupdf.Rect(ws[-1][:4]), fill=(1, 1, 1))
            continue
        i = 0
        while i < len(ws):
            hecho = False
            for n in (4, 3, 2, 1):
                if i + n > len(ws): continue
                pre, _, _ = _nucleo(ws[i][4]); _, _, suf = _nucleo(ws[i + n - 1][4])
                clave = ' '.join(_nucleo(w[4])[1] for w in ws[i:i + n])
                hu = _huella(clave)
                if hu in FRASE:
                    r = pymupdf.Rect(ws[i][:4]) | pymupdf.Rect(ws[i + n - 1][:4])
                    nuevo = FRASE[hu]
                    pg.add_redact_annot(r, fill=(1, 1, 1))
                    if nuevo: poner.append((r, pre + nuevo + suf) + letra(pg, r))
                    i += n; hecho = True; break
            if hecho: continue
            if LISTA.search(ws[i][4]):                 # enlaces de YouTube: sin la lista de reproducción
                r = pymupdf.Rect(ws[i][:4])
                pg.add_redact_annot(r, fill=(1, 1, 1))
                poner.append((r, LISTA.sub('', ws[i][4])) + letra(pg, r))
            i += 1
    if pg.first_annot is not None or poner:
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
        for r, texto, tam, base in poner:      # que entre en el hueco que dejó la palabra tapada
            tam = min(tam * .9, tam * .9 * r.width / max(pymupdf.get_text_length(texto, 'helv', tam * .9), 1))
            pg.insert_text((r.x0, base), texto, fontname='helv', fontsize=tam)


def tapar_imagen(src, zonas):
    por_hoja = {}
    for i, r in zonas: por_hoja.setdefault(i, []).append(pymupdf.Rect(r))
    for i, rs in por_hoja.items():
        pg = src[i]
        cajas = [pymupdf.Rect(x['bbox']) for x in pg.get_image_info()]
        for r in rs:                    # sin salirse de la captura; el color, el de la franja a la derecha del nombre
            for b in cajas:
                if b.contains((r.tl + r.br) / 2): r &= b; break
            pix = pg.get_pixmap(dpi=72, clip=pymupdf.Rect(r.x1 + 1, r.y0 + 2, r.x1 + 5, r.y1 - 2))
            color = tuple(c / 255 for c in pix.pixel(pix.width // 2, pix.height // 2)[:3])
            pg.add_redact_annot(r, fill=color)
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_PIXELS, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)


def armar(origen, destino, partes):
    d, toc = pymupdf.open(), []
    for titulo, patron, hojas in partes:
        src = pymupdf.open(uno(origen, patron))
        if patron in TAPAR_IMAGEN: tapar_imagen(src, TAPAR_IMAGEN[patron])
        hojas = list(hojas) if hojas is not None else list(range(len(src)))
        toc.append([1, titulo, len(d) + 1])
        for i in hojas:
            d.insert_pdf(src, from_page=i, to_page=i)
    for pg in d:                       # sin anotaciones ni enlaces viejos; después, los nombres
        for a in list(pg.annots() or []): pg.delete_annot(a)
        for l in pg.get_links(): pg.delete_link(l)
        tapar(pg)
    d.rewrite_images(dpi_threshold=150, dpi_target=130, quality=72, lossy=True, lossless=True, bitonal=True, color=True, gray=True)
    d.set_metadata(VACIO); d.del_xml_metadata()
    if len(partes) > 1: d.set_toc(toc)
    try: d.subset_fonts()
    except Exception: pass
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    d.save(destino, garbage=4, deflate=True, clean=True)
    return len(d)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--origen', required=True); a = ap.parse_args()
    for rel, partes in ARMADO.items():
        n = armar(a.origen, os.path.join(MAT, rel), partes)
        print(f'{rel}: {n} págs., {os.path.getsize(os.path.join(MAT, rel)) // 1024} KB')


if __name__ == '__main__':
    main()
