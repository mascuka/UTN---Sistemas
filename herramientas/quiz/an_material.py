#!/usr/bin/env python3
# Análisis Numérico (22): arma el material elegido de material/analisis-numerico/ a partir del ZIP del dueño
# (descomprimido en ORIGEN). Las carpetas del ZIP llevan la nota en el nombre: acá se buscan con comodines.
#  - 1º parcial: el resumen teórico de U1 a U3 (señales, convolución, serie y transformada de Fourier), las
#    demostraciones que se toman en el teórico, las tablas de Fourier, las guías de TP de la cátedra, el repaso de
#    práctico con ejemplos, cómo se resuelve la integral de convolución y las guías resueltas.
#  - 2º parcial (cuestionario): el resumen de Fourier en tiempo discreto, muestreo y filtros FIR, y los ejercicios clave.
#  - 3º parcial: el resumen de mínimos cuadrados, ecuaciones no lineales y ecuaciones diferenciales, las demostraciones,
#    los paso a paso con ejemplos y las guías de la cátedra con su resolución.
#  - Trabajos prácticos: la guía del laboratorio de Octave, la explicación de los cuatro ejercicios y los .m.
# Se descartan las filminas (el resumen dice lo mismo, más corto), los apuntes por semana (89 hojas), los capítulos de
# libros escaneados, el resumen para el final bajado de un sitio de apuntes y el laboratorio con los nombres del grupo.
# A todos se les borran los metadatos (autor, programa) y las imágenes muy pesadas se recomprimen.
# Uso, desde la raíz:  python3 herramientas/quiz/an_material.py --origen CARPETA_DEL_ZIP
# Después: python3 herramientas/miniaturas.py
import argparse, glob, os, shutil, zipfile
import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'analisis-numerico')

P1, P2, P3 = '01 - 1*Parcial*/', '02 - 2*Parcial*/', '03 - 3*Parcial*/'
RES = 'AN - [!0-9]*/'   # la carpeta de los resúmenes (lleva el nombre de quien los hizo)
ED = P3 + '03 - U7*/'
ARMADO = {
    'p1/teorico/resumen-teorico-1er-parcial.pdf': [RES + 'Resumen Teorico 1P.pdf'],
    'p1/teorico/demostraciones-1er-parcial.pdf': [P1 + 'AN - Demostraciones 1.pdf', P1 + 'AN - Demostraciones 2.pdf', P1 + 'AN - Demostraciones 3.pdf'],
    'p1/teorico/tablas-de-fourier.pdf': ['FOURIER TABLA - CET.pdf', P1 + 'Resumen de transformadas.pdf'],
    'p1/practico/guias-de-tp.pdf': [P1 + 'U1 - *SE*/Practica/Gu*Clase 1*.pdf', P1 + 'U2 - *CONVOLUCI*/Practica/Gu*Clase 2*.pdf',
                                    P1 + 'U3 - *FOURIER*/Gu*Clase 3*.pdf', P1 + 'Gu*Repaso Primer Parcial.pdf'],
    'p1/practico/repaso-practico-con-ejemplos.pdf': [P1 + 'Repaso_temas_de_practico_primer_parcial*.pdf'],
    'p1/practico/integral-de-convolucion.pdf': [P1 + 'U2 - *CONVOLUCI*/Resoluci*n integral de convoluci*n..pdf'],
    'p1/practico/convolucion-integrador-resuelto.pdf': [P1 + 'U2 - *CONVOLUCI*/Practica/02 - Practica - Problemas y soluciones.pdf'],
    'p1/practico/repaso-1er-parcial-resuelto.pdf': [P1 + 'U1 - *SE*/Practica/AN - Ejercicios 1.pdf'],
    'p1/practico/guia-3-resuelta.pdf': [P1 + 'U3 - *FOURIER*/AN - Resoluci*n Guia TP 3 v1.1.pdf'],
    'p2/teorico/resumen-fourier-discreto-muestreo-filtros.pdf': [P2 + 'Cuestionarios/Resumen AN - CUESTIONARIO.pdf'],
    'p2/practico/ejercicios-clave.pdf': [P2 + 'Cuestionarios/Ejercicios clave.pdf'],
    'p3/teorico/resumen-teorico-3er-parcial.pdf': [RES + 'Resumen Teorico 2P.pdf'],
    'p3/teorico/demostraciones-3er-parcial.pdf': [P3 + 'AN - M*todo de Punto Fijo y Newton-Rawson.pdf', P3 + 'AN - M*todo de Euler y Euler Mejorado.pdf'],
    'p3/practico/minimos-cuadrados-paso-a-paso.pdf': [P3 + 'U5 - Lineales.pdf'],
    'p3/practico/ecuaciones-no-lineales-paso-a-paso.pdf': [P3 + 'U6.pdf'],
    'p3/practico/ecuaciones-diferenciales-paso-a-paso.pdf': [P3 + 'U7.pdf'],
    'p3/practico/guia-minimos-cuadrados-resuelta.pdf': [P3 + '01 - U5*/03 - Practico - Guia resuelta*.pdf'],
    'p3/practico/ecuaciones-no-lineales-clase-practica.pdf': [P3 + '02 - U6*/2- Clase pr*ctica Ecuaciones No Lineales.pdf',
                                                              P3 + '02 - U6*/Gu*a de Ejercitaci*n Ecuaciones No Lineales.pdf'],
    'p3/practico/guias-ecuaciones-diferenciales-resueltas.pdf': [
        ED + '2- a-*.pdf', ED + '2- b-*.pdf', ED + '3- a-*.pdf', ED + '3- b-*.pdf', ED + '3- c-*.pdf', ED + '4- a-*.pdf', ED + '4- b-*.pdf',
        ED + 'Ejercicios de ED de orden superior*.pdf', ED + 'Resolucion Ejercicios de ED de orden superior*.pdf'],
    'tp/guia-laboratorio-octave.pdf': ['04 - Laboratorio*/TP - Octave 2026/G*a de trabajos de Laboratorio*.pdf'],
    'tp/laboratorio-octave-explicado.pdf': ['04 - Laboratorio*/TP - Octave 2026/Explicacion del Trabajo.pdf'],
}
LAB_M = {   # el .m del ZIP → el nombre que se publica
    'ej1_color_titulos.m': 'ejercicio1_convolucion.m', 'ej2_discreto_palitos_visibles.m': 'ejercicio2_filtro_sinc.m',
    'ej3_fft_6_graficos_correcto.m': 'ejercicio3_convolucion_fft.m', 'ej4_hamming_8_graficos_espectro_completo (1).m': 'ejercicio4_hamming.m',
}
# notas de tableta (trazos vectoriales muy pesados): cada hoja se pasa a imagen a 130 dpi
RASTER = {'p1/teorico/demostraciones-1er-parcial.pdf', 'p1/teorico/tablas-de-fourier.pdf', 'p2/practico/ejercicios-clave.pdf',
          'p1/practico/repaso-1er-parcial-resuelto.pdf', 'p1/practico/guia-3-resuelta.pdf', 'p3/teorico/demostraciones-3er-parcial.pdf',
          'p3/practico/minimos-cuadrados-paso-a-paso.pdf', 'p3/practico/ecuaciones-no-lineales-paso-a-paso.pdf',
          'p3/practico/ecuaciones-diferenciales-paso-a-paso.pdf', 'p3/practico/guias-ecuaciones-diferenciales-resueltas.pdf',
          'p1/practico/convolucion-integrador-resuelto.pdf'}
VACIO = {k: '' for k in ('title', 'author', 'subject', 'keywords', 'creator', 'producer', 'creationDate', 'modDate')}


def uno(origen, patron):
    r = sorted(glob.glob(os.path.join(origen, patron)))
    assert len(r) == 1, f'{patron}: {len(r)} archivos'
    return r[0]


def a_imagen(d, dpi=130):
    r = pymupdf.open()
    for pg in d:
        pix = pg.get_pixmap(dpi=dpi)
        nueva = r.new_page(width=pg.rect.width, height=pg.rect.height)
        nueva.insert_image(nueva.rect, stream=pix.tobytes('jpeg', jpg_quality=72))
    return r


def armar(origen, destino, patrones, raster=False):
    d = pymupdf.open()
    for p in patrones:
        d.insert_pdf(pymupdf.open(uno(origen, p)))
    if raster: d = a_imagen(d)
    # imágenes pesadas (fotos y capturas de celular): a 150 dpi y JPEG
    d.rewrite_images(dpi_threshold=170, dpi_target=150, quality=78, lossy=True, lossless=True, bitonal=True, color=True, gray=True)
    d.set_metadata(VACIO); d.del_xml_metadata()
    for pg in d:                       # sin anotaciones ni enlaces viejos
        for a in list(pg.annots() or []): pg.delete_annot(a)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    d.save(destino, garbage=4, deflate=True, clean=True)
    return len(d)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--origen', required=True); a = ap.parse_args()
    for rel, pats in ARMADO.items():
        n = armar(a.origen, os.path.join(MAT, rel), pats, rel in RASTER)
        print(f'{rel}: {n} págs., {os.path.getsize(os.path.join(MAT, rel)) // 1024} KB')
    z = os.path.join(MAT, 'tp', 'laboratorio-octave.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for orig, nuevo in LAB_M.items():
            texto = open(uno(a.origen, '04 - Laboratorio*/TP - Octave 2026/' + glob.escape(orig)), encoding='utf-8', errors='replace').read()
            zi = zipfile.ZipInfo('laboratorio-octave/' + nuevo, date_time=(2026, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(zi, texto)
    print('tp/laboratorio-octave.zip', os.path.getsize(z) // 1024, 'KB')


if __name__ == '__main__':
    main()
