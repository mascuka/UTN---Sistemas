#!/usr/bin/env python3
# Bases de Datos (19): arma el material elegido de material/bases-de-datos/ a partir del ZIP del dueño
# (descomprimido en ORIGEN).
#  - 1º parcial (DBMS, U1 y U2): las filminas de la cátedra (conceptos, nivel físico e índices, modelos de datos,
#    bases distribuidas, modelo relacional y álgebra) en un solo PDF con marcadores, y la guía de estudio de álgebra.
#  - 2º parcial (Normalización, U3): las filminas de normalización (el ejemplo de la factura paso a paso), las
#    estructuras típicas y los principios de buenas prácticas; los ejercicios de normalización de la guía de la
#    cátedra y sus soluciones.
#  - 3º parcial (SQL, U4): las diez filminas de SQL en un PDF con marcadores; los ejercicios de SQL de la guía con
#    las soluciones, el modelo del laboratorio y el anexo de funciones de fecha.
#  - Final: los ejemplos de exámenes finales y los ejercicios de exámenes resueltos de la guía.
# Se descartan el resumen completo hecho por otra persona (101 hojas, dice lo mismo que las filminas, más largo),
# el complemento de normalización (repite las filminas), el apunte de subconsultas (repite la filmina 6), la hoja de
# comandos en inglés y la parte administrativa de la guía y de la presentación (cursos, horarios y docentes).
# A todos se les borran los metadatos; los nombres de docentes que aparecen en tapas, créditos y tablas de ejemplo
# se tapan o se cambian por apellidos genéricos. Las imágenes pesadas se recomprimen.
# Uso, desde la raíz:  python3 herramientas/quiz/bdd_material.py --origen CARPETA_DEL_ZIP
# Después: python3 herramientas/miniaturas.py
import argparse, glob, hashlib, os, re
import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'bases-de-datos')

P1, P2, P3 = '1* Parcial - U1 y U2/', '2*Parcial - Normalizacion U3/', '3* Parcial - U4/'
GUIA = 'BDD -Guia de ejercicios.pdf'
RASTER = {'p2/teorico/filminas-normalizacion.pdf'}   # miles de imágenes chicas (sombras de títulos): en una imagen por hoja
VACIO = {k: '' for k in ('title', 'author', 'subject', 'keywords', 'creator', 'producer', 'creationDate', 'modDate')}

# (destino, [(título del marcador, archivo, páginas o None = todas)])
ARMADO = {
    'p1/teorico/filminas-u1-u2.pdf': [
        ('Bases de datos, DBMS y usuarios', P1 + 'BD - 1 Presentaci*2024.pdf', range(9, 20)),
        ('Nivel físico e índices', P1 + 'BD- 2. Nivel F*sico-*ndices 2024.pdf', range(0, 16)),
        ('Modelos de datos', P1 + 'BD- 3. Modelos de Datos_2024.pdf', None),
        ('Bases de datos distribuidas', P1 + 'BD- 4. Bases de Datos Distribuidas- 2025.pdf', None),
        ('Modelo relacional y álgebra', P1 + 'BD-5. Modelo Relacional-*lgebra 2025.pdf', None)],
    'p1/practico/guia-de-estudio-algebra.pdf': [('Guía de estudio de álgebra relacional', P1 + 'BD-6.Gu*a de Estudio*.pdf', None)],
    'p2/teorico/filminas-normalizacion.pdf': [('Normalización', P2 + 'BD - 1.1 NORMALIZACION.pdf', None)],
    'p2/teorico/estructuras-tipicas.pdf': [('Estructuras típicas', P2 + 'NORMALIZACION - GUIA DE EJERCICIOS/ESTRUCTURAS_TIPICAS*.pdf', None)],
    'p2/teorico/principios-buenas-practicas.pdf': [('Principios para las buenas prácticas', P2 + 'PRINCIPIOS PARA LAS BUENAS PRACTICAS.pdf', None)],
    'p2/practico/guia-normalizacion.pdf': [('Prácticos de normalización', GUIA, range(15, 89))],
    'p2/practico/soluciones-normalizacion.pdf': [('Soluciones propuestas', GUIA, range(112, 118))],
    'p3/teorico/filminas-sql.pdf': [
        ('1. Introducción a SQL', P3 + 'BD- SQL 1 2024.pdf', None),
        ('2. Consultas simples', P3 + 'BD- SQL 2-C.Simples 2024.pdf', None),
        ('3. DML: insertar, modificar y borrar', P3 + 'BD- SQL 3- DML 2024.pdf', None),
        ('4. Consultas multitabla', P3 + 'BD- SQL 4-CMultitabla 2024.pdf', None),
        ('5. Consultas sumarias', P3 + 'BD- SQL 5 C.Sumarias 2024.pdf', None),
        ('6. Subconsultas', P3 + 'BD- SQL 6-SubConsultas 2024.pdf', None),
        ('7. Integridad', P3 + 'BD- SQL 7-integridad 2024.pdf', None),
        ('8. Transacciones', P3 + 'BD- SQL 8-transacciones 2025.pdf', None),
        ('9. Vistas y seguridad', P3 + 'BD- SQL 9-vistas seguridad 2025.pdf', None),
        ('10. Diccionario de datos', P3 + 'BD- SQL 10 Diccionario 2025.pdf', None)],
    'p3/practico/guia-sql.pdf': [
        ('Prácticos de SQL', GUIA, range(89, 112)),
        ('Soluciones de autoevaluación', GUIA, range(118, 120)),
        ('Modelo de datos del laboratorio', GUIA, range(159, 160)),
        ('Anexo: funciones de fecha en SQL Server', GUIA, range(160, 167))],
    'final/practico/ejemplos-de-finales.pdf': [('Ejemplos de exámenes finales', GUIA, range(120, 148))],
    'final/practico/examenes-resueltos.pdf': [('Ejercicios de exámenes resueltos', GUIA, range(148, 159))],
}

# Nombres de docentes y autores: el renglón entero se tapa (None) o se cambia por un apellido genérico. Para no escribir
# los nombres en el repo, cada renglón va por su huella (_huella del texto del renglón, en minúsculas y sin espacios de más).
# Los mails de la guía se buscan con MAIL y se cambian por usuario1@correo.com, usuario2@correo.com…
TAPAR = {
    'BD- SQL 1 2024.pdf': {'7dc3bb6cc762df2c': None, '532cf6b0d9fd4336': None},
    'PRINCIPIOS PARA LAS BUENAS PRACTICAS.pdf': {'357e2b133c22e780': 'Gómez', '297839fea58cd1e3': 'López', '6518e9213ceebb75': 'Díaz', '12177d721260a28c': 'Sosa', 'ccb3838e49be3eca': 'Vega', '3ea7bee855d5416d': 'Torres', 'f3d8f6ef539025ac': 'Molina'},
    GUIA: {'8d769e2284de68b2': None, '7267ed1a6765fd35': None},
}
MAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
CON_MAILS = {GUIA}


def _huella(t):
    t = ''.join(c for c in t if not '\ue000' <= c <= '\uf8ff')        # sin los íconos de las viñetas
    return hashlib.sha256(' '.join(t.split()).lower().encode()).hexdigest()[:16]


# (página, rectángulo) de la tapa de los principios: los tres autores son imágenes
TAPAR_ZONA = {'PRINCIPIOS PARA LAS BUENAS PRACTICAS.pdf': [(0, (330, 300, 640, 420))]}


def uno(origen, patron):
    r = sorted(glob.glob(os.path.join(origen, patron)))
    assert len(r) == 1, f'{patron}: {len(r)} archivos'
    return r[0]


def linea(pg, r):
    """Tamaño de letra y altura de la línea base del texto que está en r (para que el reemplazo quede igual)."""
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for sp in l['spans']:
                if pymupdf.Rect(sp['bbox']).intersects(r): return sp['size'], sp['origin'][1]
    return r.height * .8, r.y1 - r.height * .2


def tapar(d, nombre):
    huellas, mails = TAPAR.get(nombre, {}), {}
    for i, pg in enumerate(d):
        poner = []
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                texto = ''.join(sp['text'] for sp in l['spans'])
                hu = _huella(texto)
                if hu in huellas:
                    r = pymupdf.Rect(l['bbox']); nuevo = huellas[hu]
                    if nuevo is None:
                        pg.add_redact_annot(r, fill=(1, 1, 1)); poner.append(None)
                    else:
                        pg.add_redact_annot(r, fill=False)
                        poner.append((r, nuevo, l['spans'][0]['size'], l['spans'][0]['origin'][1]))
                if nombre in CON_MAILS:
                    for m in MAIL.findall(texto):
                        mails.setdefault(m, f'usuario{len(mails) + 1}@correo.com')
                        for r in pg.search_for(m):
                            pg.add_redact_annot(r, fill=False)
                            poner.append((r, mails[m]) + linea(pg, r))
        for j, r in TAPAR_ZONA.get(nombre, []):    # nombres que están dibujados como imagen
            if j == i: pg.add_redact_annot(pymupdf.Rect(r), fill=(1, 1, 1)); poner.append(None)
        if poner:
            pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE)
            for x in poner:
                if x: pg.insert_text((x[0].x0, x[3]), x[1], fontname='helv', fontsize=x[2] * .92)


def a_imagen(d, dpi=110):
    r = pymupdf.open()
    for pg in d:
        pix = pg.get_pixmap(dpi=dpi)
        nueva = r.new_page(width=pg.rect.width, height=pg.rect.height)
        nueva.insert_image(nueva.rect, stream=pix.tobytes('jpeg', jpg_quality=70))
    return r


def armar(origen, destino, partes, raster=False):
    d, toc = pymupdf.open(), []
    for titulo, patron, pags in partes:
        f = uno(origen, patron)
        src = pymupdf.open(f)
        tapar(src, os.path.basename(f))
        pags = list(pags) if pags is not None else list(range(len(src)))
        toc.append([1, titulo, len(d) + 1])
        for i in pags:
            d.insert_pdf(src, from_page=i, to_page=i)
    if raster: d = a_imagen(d)
    # filminas con fondos e imágenes pesadas: a 120 dpi y JPEG
    d.rewrite_images(dpi_threshold=140, dpi_target=120, quality=72, lossy=True, lossless=True, bitonal=True, color=True, gray=True)
    d.set_metadata(VACIO); d.del_xml_metadata()
    for pg in d:                       # sin anotaciones ni enlaces viejos
        for a in list(pg.annots() or []): pg.delete_annot(a)
        for l in pg.get_links(): pg.delete_link(l)
    if len(partes) > 1: d.set_toc(toc)
    try: d.subset_fonts()
    except Exception: pass
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    d.save(destino, garbage=4, deflate=True, clean=True)
    return len(d)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--origen', required=True); a = ap.parse_args()
    for rel, partes in ARMADO.items():
        n = armar(a.origen, os.path.join(MAT, rel), partes, rel in RASTER)
        print(f'{rel}: {n} págs., {os.path.getsize(os.path.join(MAT, rel)) // 1024} KB')


if __name__ == '__main__':
    main()
