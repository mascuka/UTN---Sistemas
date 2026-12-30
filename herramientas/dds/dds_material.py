#!/usr/bin/env python3
"""Desarrollo de Software (20): arma el material de la materia a partir del ZIP del dueño.

Qué sale (en material/desarrollo-de-software/):
  p1/teorico/   los apuntes 01 a 18 y el SQL básico (los cuatro encuentros de base de datos en un solo PDF).
  p1/parcial/   el recuperatorio 3K5 (autos), el parcial 3K4 (libros) y los simulacros Canchas, Starbucks y
                Veterinaria: el enunciado, el proyecto inicial tal cual lo da la cátedra y la solución propuesta.
  p2/teorico/   el paso a paso del frontend en React (el de las clases intensivas) y los apuntes 19 a 24.
  p2/parcial/   el 2º parcial 3K5, temas 1 (ciudades) y 2 (pinacoteca): enunciado, proyecto inicial y solución.
  tp/           el TP paso a paso de la cátedra (parte 1, backend; parte 2, frontend) y los Desafíos 1 y 2 (consigna, lo
                que se cargaba en el aula virtual y la solución) con su código.

Limpieza: los PDF salen sin metadatos; se tapan el nombre del docente (parcial 3K4 y Veterinaria), el mail de una
docente (Apunte 02), el nombre de otro en un package.json de ejemplo (Apunte 09) y un link a un Google Doc (Apunte 19). Los ZIP no llevan node_modules, bases generadas ni copias .bak, y el JWT_SECRET de los .env del
2º parcial queda como texto de ejemplo. Los enunciados con errores van corregidos (en herramientas/dds/enunciados/):
el T1 traía los puntos 2 y 3 de otro parcial (utilitarios) y el campo «ciudad» en vez de «nombre»; el recuperatorio
decía que categorias.descripcion era int.

Las soluciones (herramientas/dds/soluciones/) son nuestras y solo traen lo que cambia: se copian encima del proyecto
inicial. En libros y veterinaria, rutas.js se inserta en el index.js de la cátedra antes de «// Sincronizar el modelo».

Uso, desde la raíz:  python3 herramientas/dds/dds_material.py /ruta/al/dds.zip
Necesita pymupdf, pandoc y Chromium (lo busca herramientas/quiz/anotar.py).
"""
import html, io, os, re, subprocess, sys, tempfile, zipfile

import pymupdf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas', 'quiz'))
import anotar as A  # noqa: E402  (para encontrar Chromium)

MAT = os.path.join(RAIZ, 'material', 'desarrollo-de-software')
SOL = os.path.join(AQUI, 'soluciones')
ENU = os.path.join(AQUI, 'enunciados')
DES = os.path.join(AQUI, 'desafios')
FECHA = (2025, 1, 1, 0, 0, 0)
E = lambda s: html.escape(s, quote=False)
pymupdf.TOOLS.mupdf_display_errors(False)

Z = None          # el ZIP del dueño
CHROMIUM = None
TMP = None


# ------------------------------------------------------------------ lectura del ZIP
def miembro(sufijo):
    r = [n for n in Z.namelist() if n.endswith(sufijo) and 'node_modules' not in n]
    assert len(r) == 1, (sufijo, r)
    return r[0]


def leer(sufijo):
    return Z.read(miembro(sufijo))


def carpeta(sufijo_dir, sacar=()):
    """Los archivos de una carpeta del ZIP del dueño: {ruta relativa: bytes}."""
    pre = [n for n in Z.namelist() if n.endswith(sufijo_dir.rstrip('/') + '/')]
    assert len(pre) == 1, (sufijo_dir, pre)
    pre = pre[0]
    out = {}
    for i in Z.infolist():
        if i.filename.startswith(pre) and not i.is_dir() and 'node_modules' not in i.filename:
            rel = i.filename[len(pre):]
            if not any(re.search(s, rel) for s in sacar):
                out[rel] = Z.read(i)
    return out


def zip_interno(sufijo, sacar=()):
    zz = zipfile.ZipFile(io.BytesIO(leer(sufijo)))
    return {i.filename: zz.read(i) for i in zz.infolist()
            if not i.is_dir() and 'node_modules' not in i.filename and not any(re.search(s, i.filename) for s in sacar)}


def de_disco(base, prefijo=''):
    out = {}
    for r, _, fs in os.walk(base):
        for f in fs:
            if f.endswith('.pyc'):
                continue
            p = os.path.join(r, f)
            out[prefijo + os.path.relpath(p, base).replace(os.sep, '/')] = open(p, 'rb').read()
    return out


# ------------------------------------------------------------------ salida
def guardar(destino, datos):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, 'wb').write(datos)
    print(f'{os.path.relpath(destino, RAIZ)}  ({len(datos) // 1024} KB)')


def a_zip(destino, archivos):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nombre in sorted(archivos):
            zi = zipfile.ZipInfo(nombre, FECHA)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, archivos[nombre])
    guardar(destino, b.getvalue())


def fondo(pag, r):
    """El color más común justo arriba del texto (para que lo tapado no quede blanco sobre un recuadro gris)."""
    px = pag.get_pixmap(clip=pymupdf.Rect(r.x0, r.y0 - 1.5, r.x1, r.y0 - 0.5), dpi=72)
    colores = [px.pixel(x, 0) for x in range(px.width)]
    c = max(set(colores), key=colores.count)
    return tuple(v / 255 for v in c[:3])


def pdf_limpio(datos, titulo, tapar=(), cambiar=()):
    """Saca los metadatos. tapar: textos cuya línea entera se borra. cambiar: (patrón, reemplazo, tamaño de letra); el
    patrón es una expresión regular (si tiene un grupo, se cambia solo el grupo), así los datos que se tapan no quedan
    escritos acá."""
    d = pymupdf.open(stream=datos, filetype='pdf')
    for pag in d:
        hubo = False
        for t in tapar:
            for bloque in pag.get_text('dict')['blocks']:
                for linea in bloque.get('lines', []):
                    txt = ''.join(s['text'] for s in linea['spans'])
                    if t in txt:
                        pag.add_redact_annot(pymupdf.Rect(linea['bbox']), fill=(1, 1, 1)); hubo = True
        escribir = []
        for t, nuevo, tam in cambiar:
            for r in [r for m in re.finditer(t, pag.get_text()) for r in pag.search_for(m.group(m.re.groups and 1))]:
                if tam is None:   # el mismo tamaño de letra que el texto que se reemplaza
                    tam = next((s['size'] for b in pag.get_text('dict', clip=r)['blocks'] for l in b.get('lines', [])
                                for s in l['spans'] if s['text'].strip()), 10)
                pag.add_redact_annot(r, fill=fondo(pag, r)); hubo = True
                if nuevo:
                    escribir.append((r, nuevo, tam))
        if hubo:
            pag.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
        for r, nuevo, tam in escribir:   # el texto nuevo va aparte: el de la redacción sale achicado
            pag.insert_text((r.x0, r.y1 - 0.3 * tam), nuevo, fontname='helv', fontsize=tam)
    texto = ''.join(p.get_text() for p in d)
    for t in tapar:
        assert t not in texto, f'quedó «{t}» en {titulo}'
    for t, _, _ in cambiar:
        assert not re.search(t, texto), f'quedó «{t}» en {titulo}'
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '',
                    'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    return d.tobytes(garbage=4, deflate=True)


def unir(partes, titulo):
    d = pymupdf.open()
    for datos in partes:
        d.insert_pdf(pymupdf.open(stream=datos, filetype='pdf'))
    return pdf_limpio(d.tobytes(), titulo)


def html_a_pdf(cuerpo, titulo, css):
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{E(titulo)}</title>'
           f'<style>{css}</style></head><body>{cuerpo}</body></html>')
    h = os.path.join(TMP, 'doc.html'); open(h, 'w', encoding='utf-8').write(doc)
    crudo = os.path.join(TMP, 'doc.pdf')
    subprocess.run([CHROMIUM, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--disable-background-networking', '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h],
                   check=True, capture_output=True)
    return pdf_limpio(open(crudo, 'rb').read(), titulo)


CSS_MD = """
@page { size: A4; margin: 16mm 16mm 16mm; }
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1f2328; margin: 0; }
h1 { font-size: 15pt; margin: 0 0 4pt; } h1 + h1 { font-size: 13pt; color: #444; }
h2 { font-size: 13pt; margin: 14pt 0 5pt; padding-bottom: 3pt; border-bottom: .8pt solid #d0d7de; break-after: avoid; }
h3, h4 { font-size: 11pt; margin: 10pt 0 4pt; break-after: avoid; }
p, li { margin: 0 0 5pt; } ul, ol { margin: 0 0 6pt 18pt; padding: 0; }
code { font-family: 'Liberation Mono', monospace; font-size: 9pt; background: #f2f4f7; padding: 0 3pt; border-radius: 3pt; }
pre { background: #f6f8fa; border: .6pt solid #d0d7de; padding: 6pt 8pt; border-radius: 4pt; white-space: pre-wrap; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; margin: 4pt 0 9pt; font-size: 9.5pt; break-inside: avoid; }
th, td { border: .6pt solid #d0d7de; padding: 3pt 7pt; text-align: left; vertical-align: top; } th { background: #f6f8fa; }
blockquote { margin: 4pt 0 8pt; padding: 2pt 10pt; border-left: 3pt solid #d0d7de; color: #57606a; }
blockquote p { margin: 2pt 0; }
ul.task-list { list-style: none; margin-left: 4pt; }
"""


def md_a_pdf(ruta_md, titulo, quitar_nota=False):
    md = open(ruta_md, encoding='utf-8').read()
    if quitar_nota:   # la nota que pide abrir el .md con la vista previa de VS Code no tiene sentido en PDF
        md = re.sub(r'> Importante\n(>.*\n)+', '', md)
    cuerpo = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5'], input=md, capture_output=True, text=True, check=True).stdout
    return html_a_pdf(cuerpo, titulo, CSS_MD)


# ------------------------------------------------------------------ teórico
APUNTES_P1 = [
    ('Apunte01.pdf', 'apunte-01-introduccion'), ('Apunte-02.pdf', 'apunte-02-git'), ('Apunte03.pdf', 'apunte-03-html'),
    ('Apunte04.pdf', 'apunte-04-css'), ('Apunte05.pdf', 'apunte-05-bootstrap'), ('Apunte06.pdf', 'apunte-06-javascript-1'),
    ('Apunte07.pdf', 'apunte-07-javascript-2'), ('Apunte08.pdf', 'apunte-08-javascript-y-html'), ('Apunte09.pdf', 'apunte-09-node'),
    ('Apunte10.pdf', 'apunte-10-recursos-externos'), ('Apunte11.pdf', 'apunte-11-sequelize'),
    ('Apunte12.pdf', 'apunte-12-arquitectura-backend'), ('Apunte13.pdf', 'apunte-13-express'),
    ('Apunte14.pdf', 'apunte-14-express-router'), ('Apunte15.pdf', 'apunte-15-express-middleware'),
    ('Apunte16.pdf', 'apunte-16-testing'), ('Apunte17.pdf', 'apunte-17-seguridad-web'), ('Apunte18.pdf', 'apunte-18-autenticacion'),
]
APUNTES_P2 = [
    ('Apunte19-React.pdf', 'apunte-19-react'), ('Apunte20-ComponentesReact.pdf', 'apunte-20-componentes'),
    ('Apunte21-ReactRouter.pdf', 'apunte-21-react-router'), ('Apunte22-ReactAvanzado.pdf', 'apunte-22-react-avanzado'),
    ('Apunte23-Axios.pdf', 'apunte-23-axios'), ('Apunte24-ReactHookForms.pdf', 'apunte-24-react-hook-form'),
]


def teorico():
    for suf, nombre in APUNTES_P1 + APUNTES_P2:
        p = 'p1' if (suf, nombre) in APUNTES_P1 else 'p2'
        cambiar = {   # el mail de una docente, el nombre de otro en un package.json de ejemplo y un link a un Google Doc
            'apunte-02-git': [(r'podes contactar a la profesora a \S+@\S+', 'podés consultar en el aula virtual', 10.5)],
            'apunte-09-node': [(r'"author": "(\w+)"', '', None)],
            'apunte-19-react': [(r'https://docs\.google\.com/document/\S+', 'el instructivo de la cátedra, en el aula virtual', None)],
        }.get(nombre, [])
        titulo = 'DDS · ' + nombre.replace('-', ' ').capitalize()
        guardar(os.path.join(MAT, p, 'teorico', nombre + '.pdf'), pdf_limpio(leer('/' + suf), titulo, cambiar=cambiar))
    # El TP paso a paso (partes 1 y 2) es una entrega de la cursada: va en Trabajos prácticos
    guardar(os.path.join(MAT, 'tp', 'tp-paso-a-paso-1-backend.pdf'),
            pdf_limpio(leer('Backend 2025 - paso a paso.pdf'), 'DDS · TP paso a paso · Parte 1 · Backend (Pymes 2025)'))
    guardar(os.path.join(MAT, 'tp', 'tp-paso-a-paso-2-frontend.pdf'),
            pdf_limpio(leer('Frontend 2025 - paso a paso.pdf'), 'DDS · TP paso a paso · Parte 2 · Frontend (Pymes 2025)'))
    guardar(os.path.join(MAT, 'p2', 'teorico', 'frontend-paso-a-paso-react.pdf'),
            pdf_limpio(leer('El verdadero PAP de DDS React.pdf'), 'DDS · Frontend en React paso a paso'))
    sql = [leer(s) for s in ('ENCUENTRO03 (crear una tabla y cargar datos en la tabla).pdf', 'ENCUENTRO05 (SQL - SELECT).pdf',
                             'ENCUENTRO06 (SQL - UPDATE).pdf', 'ENCUENTRO07 (SQL - DELETE).pdf')]
    guardar(os.path.join(MAT, 'p1', 'teorico', 'sql-basico.pdf'), unir(sql, 'DDS · SQL básico: CREATE, INSERT, SELECT, UPDATE y DELETE'))


# ------------------------------------------------------------------ parciales
def leeme(titulo, como, cambios):
    t = (f'# {titulo} · solución propuesta\n\nHecha por nosotros: no es la solución oficial de la cátedra.\n\n'
         f'## Cómo correrla\n\n{como}\n\n## Qué se cambió respecto del proyecto inicial\n\n'
         + ''.join(f'- `{c}`\n' for c in cambios))
    return t.encode('utf-8')


def insertar_rutas(index_js, rutas_js):
    marca = '// Sincronizar el modelo con la base de datos'
    assert index_js.count(marca) == 1
    return index_js.replace(marca, rutas_js.rstrip() + '\n\n' + marca)


def recuperatorio():
    dest = os.path.join(MAT, 'p1', 'parcial', 'recuperatorio-3k5')
    md = os.path.join(ENU, 'recuperatorio-1-3k5.md')
    guardar(os.path.join(dest, 'enunciado.pdf'), md_a_pdf(md, 'DDS · Recuperatorio 1º parcial 3K5 · Autos', quitar_nota=True))
    ini = zip_interno('recuperatorio_1_3k5.zip', sacar=[r'\.bak$'])
    pre = 'recuperatorio_1_3k5/backend/'
    ini[pre + 'enunciado.md'] = open(md, 'rb').read()
    assert b'"cors"' in ini[pre + 'package.json'], 'server.js de la solución usa cors'
    a_zip(os.path.join(dest, 'proyecto-inicial.zip'), ini)
    sol = dict(ini); nuevos = de_disco(os.path.join(SOL, 'recuperatorio-3k5', 'backend'), pre)
    sol.update(nuevos)
    sol['recuperatorio_1_3k5/LEEME-SOLUCION.md'] = leeme(
        'Recuperatorio 1º parcial 3K5 (autos)', 'En `backend/`: `npm install` y después `node server.js` (puerto 3001). '
        'Las peticiones de prueba están en `backend/http/`.', [k[len('recuperatorio_1_3k5/'):] for k in sorted(nuevos)])
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


def libros():
    dest = os.path.join(MAT, 'p1', 'parcial', 'parcial-3k4-libros')
    pdf = pdf_limpio(leer('Gestion de libros/ParcialDDS_3k4_Grupo1_05_05_2025.pdf'), 'DDS · Parcial 3K4 · Gestión de libros',
                     tapar=['Rey Corval'])
    guardar(os.path.join(dest, 'enunciado.pdf'), pdf)
    ini = zip_interno('ORIGINAL, ASI TE LO DAN.zip')
    ini['ParcialDDS_3k4_Grupo1_05_05_2025.pdf'] = pdf
    a_zip(os.path.join(dest, 'proyecto-inicial.zip'), ini)
    s = os.path.join(SOL, 'libros-3k4')
    sol = dict(ini)
    sol['backend/index.js'] = insertar_rutas(ini['backend/index.js'].decode('utf-8'),
                                             open(os.path.join(s, 'backend', 'rutas.js'), encoding='utf-8').read()).encode('utf-8')
    fr = de_disco(os.path.join(s, 'frontend'), 'frontend/'); sol.update(fr)
    sol['LEEME-SOLUCION.md'] = leeme('Parcial 3K4 · Gestión de libros',
                                     'En `backend/`: `npm install` y `node index.js` (puerto 3000). Después abrí `frontend/index.html` '
                                     '(por ejemplo con Live Server).', ['backend/index.js (las rutas GET y DELETE de /api/libros)'] + sorted(fr))
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


def veterinaria():
    dest = os.path.join(MAT, 'p1', 'parcial', 'simulacro-veterinaria')
    pdf = pdf_limpio(leer('EJERCITACIÓN TIPO PARCIAL.pdf'), 'DDS · Ejercitación tipo parcial · Veterinaria', tapar=['Rey Corval'])
    guardar(os.path.join(dest, 'enunciado.pdf'), pdf)
    ini = carpeta('simulacro-parcial-Veterinaria', sacar=[r'\.sqlite$', r'\.pdf$'])
    ini['EJERCITACION TIPO PARCIAL.pdf'] = pdf
    a_zip(os.path.join(dest, 'proyecto-inicial.zip'), ini)
    s = os.path.join(SOL, 'veterinaria')
    idx = ini['backend/index.js'].decode('utf-8')
    viejo = "const { Sequelize, DataTypes } = require('sequelize');"
    assert idx.count(viejo) == 1
    idx = idx.replace(viejo, "const { Sequelize, DataTypes, Op } = require('sequelize'); // Op: para el filtro con LIKE")
    sol = dict(ini)
    sol['backend/index.js'] = insertar_rutas(idx, open(os.path.join(s, 'backend', 'rutas.js'), encoding='utf-8').read()).encode('utf-8')
    fr = de_disco(os.path.join(s, 'frontend'), 'frontend/'); sol.update(fr)
    sol['LEEME-SOLUCION.md'] = leeme('Ejercitación tipo parcial · Veterinaria',
                                     'En `backend/`: `npm install` y `node index.js` (puerto 3000). Después abrí `frontend/index.html`.',
                                     ['backend/index.js (se importa Op y se agregan las rutas de /api/pacientes)'] + sorted(fr))
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


def canchas():
    dest = os.path.join(MAT, 'p1', 'parcial', 'simulacro-canchas')
    guardar(os.path.join(dest, 'enunciado.pdf'), pdf_limpio(leer('CanchasEnunciado.pdf'), 'DDS · Simulacro 1º parcial · Reservas de canchas'))
    sol = de_disco(os.path.join(SOL, 'canchas'))
    sol['LEEME-SOLUCION.md'] = leeme('Simulacro · Reservas de canchas de pádel',
                                     'Este simulacro se arma desde cero. En `backend/`: `npm install` y `npm start` (puerto 3000; la base '
                                     'es SQLite en memoria y se carga al arrancar). Después abrí `frontend/index.html`.', sorted(sol))
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


def starbucks():
    dest = os.path.join(MAT, 'p1', 'parcial', 'simulacro-starbucks')
    pdf = pdf_limpio(leer('Enunciado Simulacro Parcial 1.pdf'), 'DDS · Simulacro 1º parcial · Locales de Starbucks')
    guardar(os.path.join(dest, 'enunciado.pdf'), pdf)
    ini = carpeta('simulacro-parcial-1-base', sacar=[r'\.pdf$'])
    pk = ini['package.json'].decode('utf-8'); assert re.search(r'"author": "\w+"', pk)
    ini['package.json'] = re.sub(r'"author": "\w+"', '"author": ""', pk).encode('utf-8')
    ih = ini['public/index.html'].decode('utf-8'); assert 'DDS 3K2 &amp; 3K3B' in ih
    ini['public/index.html'] = ih.replace('DDS 3K2 &amp; 3K3B', 'DDS').encode('utf-8')
    ini['Enunciado Simulacro Parcial 1.pdf'] = pdf
    a_zip(os.path.join(dest, 'proyecto-inicial.zip'), ini)
    sol = dict(ini); nuevos = de_disco(os.path.join(SOL, 'starbucks')); sol.update(nuevos)
    sol['LEEME-SOLUCION.md'] = leeme('Simulacro · Locales de Starbucks',
                                     '`npm install` y `npm start` (puerto 3000). Abrí http://localhost:3000: el frontend está en `public/`.',
                                     sorted(nuevos))
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


def jwt_ejemplo(archivos):
    for k in list(archivos):
        if re.search(r'/\.env(\.dev|\.example)?$', k):
            t = archivos[k].decode('utf-8')
            t2 = re.sub(r'(JWT_SECRET=).*', r'\1cambiar_por_una_clave_larga_y_secreta', t)
            assert t2 != t or 'JWT_SECRET' not in t
            archivos[k] = t2.encode('utf-8')


def parcial2(tema):
    if tema == 1:
        suf, pre, md, titulo, carpeta_sol, nombre = ('2°P-DDS-T1 -3K5-2025.zip', 'parcial_2_t1_3k5/', 'parcial-2-t1.md',
                                                     '2º parcial 3K5 · Tema 1 · Gestión de ciudades', 'parcial-2-t1', 'parcial_02_t01_3k5')
        dest = os.path.join(MAT, 'p2', 'parcial', 'tema-1-ciudades')
    else:
        suf, pre, md, titulo, carpeta_sol, nombre = ('2°P-DDS-T2 -3K5-2025.zip', 'tema02/', 'parcial-2-t2.md',
                                                     '2º parcial 3K5 · Tema 2 · Pinacoteca', 'parcial-2-t2', 'parcial_02_t02_3k5')
        dest = os.path.join(MAT, 'p2', 'parcial', 'tema-2-pinacoteca')
    ruta_md = os.path.join(ENU, md)
    pdf = md_a_pdf(ruta_md, 'DDS · ' + titulo)
    guardar(os.path.join(dest, 'enunciado.pdf'), pdf)
    ini = zip_interno(suf)
    jwt_ejemplo(ini)
    ini[pre + nombre + '.md'] = open(ruta_md, 'rb').read()
    ini[pre + nombre + '.pdf'] = pdf
    a_zip(os.path.join(dest, 'proyecto-inicial.zip'), ini)
    sol = dict(ini); nuevos = de_disco(os.path.join(SOL, carpeta_sol, 'frontend'), pre + 'frontend/'); sol.update(nuevos)
    sol[pre + 'LEEME-SOLUCION.md'] = leeme(
        titulo, 'Backend (provisto): en `backend/`, `npm install` y `npm run dev` (puerto 3200).\n\n'
        'Frontend: en `frontend/`, `npm install` y `npm run dev`; se abre en http://localhost:5173.',
        [k[len(pre):] for k in sorted(nuevos)])
    a_zip(os.path.join(dest, 'solucion.zip'), sol)


# ------------------------------------------------------------------ trabajos prácticos (desafíos)
CSS_TP = """
@page { size: A4; margin: 15mm 15mm 16mm; }
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.42; color: #111; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 2pt; } .sub { color: #555; font-size: 10pt; margin-bottom: 10pt; border-bottom: .8pt solid #000; padding-bottom: 5pt; }
h2 { font-size: 12.5pt; margin: 14pt 0 4pt; color: #1e3a8a; break-after: avoid; } h3 { font-size: 11pt; margin: 10pt 0 3pt; break-after: avoid; }
p { margin: 0 0 5pt; } ul, ol { margin: 2pt 0 6pt 18pt; padding: 0; } li { margin: 2pt 0; }
code { font-family: 'Liberation Mono', monospace; font-size: 9pt; }
pre { font-family: 'Liberation Mono', monospace; font-size: 8.3pt; line-height: 1.3; background: #f8fafc; border: .6pt solid #cbd5e1; padding: 5pt 7pt; white-space: pre-wrap; margin: 3pt 0 8pt; }
pre.sal { background: #f5f5f4; border-color: #a8a29e; }
table { border-collapse: collapse; margin: 4pt 0 8pt; font-size: 9.8pt; } td, th { border: .6pt solid #666; padding: 2pt 7pt; text-align: left; vertical-align: top; } th { background: #f1f5f9; }
table.av { width: 100%; } table.av th:first-child { width: 56%; }
td.r { font-family: 'Liberation Mono', monospace; word-break: break-all; }
.extra { background: #f8fafc; border-left: 3pt solid #94a3b8; padding: 4pt 8pt; margin: 6pt 0; font-size: 10pt; }
"""


def correr_node(script, cwd):
    env = dict(os.environ)
    nm = os.path.join(TMP, 'nm', 'node_modules')
    if os.path.isdir(nm):
        env['NODE_PATH'] = nm
    return subprocess.run(['node', script], cwd=cwd, capture_output=True, text=True, check=True, env=env).stdout


def preparar_seedrandom():
    d = os.path.join(TMP, 'nm')
    os.makedirs(d, exist_ok=True)
    subprocess.run(['npm', 'install', '--silent', '--no-audit', '--no-fund', '--prefix', d, 'seedrandom@3'], check=True, capture_output=True)


def tabla(filas):
    return '<table class="av"><tr><th>Pregunta del aula virtual</th><th>Respuesta</th></tr>' + ''.join(
        f'<tr><td>{p}</td><td class="r">{E(r)}</td></tr>' for p, r in filas) + '</table>'


def desafios():
    dest = os.path.join(MAT, 'tp')
    preparar_seedrandom()
    d1 = os.path.join(DES, 'desafio-1')
    sal1 = correr_node(os.path.join(d1, 'desafio1.js'), d1)
    c = ('<h2>Consignas generales y objetivos</h2>'
         '<p>Desarrolle un script JavaScript que permita generar números aleatorios según las consignas que se definen a continuación y '
         'luego, al obtener los resultados, cargarlos en las sucesivas preguntas del cuestionario. Se le pedirá que ejecute su programa e '
         'ingrese los resultados de cada uno de los requerimientos: siga las instrucciones al cargar los resultados para evitar falsos errores.</p>'
         '<p>Objetivos:</p><ul><li>Escritura de un primer script a ejecutar con Node.js o con la consola del browser.</li>'
         '<li>Uso de una librería externa para la generación de números aleatorios.</li>'
         '<li>Programación estructurada con variables, estructuras de control y arreglos.</li></ul>'
         '<h2>Requerimientos</h2>'
         '<p>Desarrollar un programa JavaScript que genere 1.000.000 de números aleatorios enteros. Para ello debe utilizarse la librería '
         '<b>seedrandom</b> con la semilla <b>1763519</b>, y obtener cada número con llamadas al método <code>int32</code>. '
         'A partir del conjunto de números generados se pide:</p><ol>'
         '<li>Cantidad de números positivos y cantidad de números negativos.</li>'
         '<li>Cantidad de números cuyo resto al dividirlos por 7 sea exactamente 0, 3, 5 o 6.</li>'
         '<li>Un arreglo de contadores que indique la cantidad de números según su anteúltimo dígito (el de las decenas). El número 2134 '
         'se cuenta en la posición 3 del arreglo, el 32405 en la posición 0, y así sucesivamente: son 10 contadores, con índices del 0 al 9, '
         'y se cargan entre llaves y separados por comas.</li>'
         '<li>Valor y posición del menor de todos. La posición del primer número generado es 1 (no se pide el índice en el arreglo, sino el número de orden).</li>'
         '<li>Cantidad de números cuyo signo sea igual al del anterior. El primero no se cuenta porque no tiene anterior: el máximo posible es la cantidad de números menos 1.</li>'
         '<li>Promedio entero (redondeado con <code>Math.round</code>) de todos los números que tengan exactamente 6 dígitos.</li></ol>'
         '<div class="extra"><b>Consigna extra (sin nota).</b> Pedirle a ChatGPT u otra IA un programa que haga lo mismo, correrlo contra los '
         'mismos datos y comparar en 4 o 5 líneas: si llega a los mismos resultados, la cantidad de líneas, los comentarios, el tipo de '
         'instrucciones y el estilo. Después se sube el programa de la IA y el propio. La idea de la cátedra: aprender del recurso, '
         'pero hacerlo uno.</div>'
         '<h2>Lo que se cargaba en el aula virtual</h2>'
         + tabla([('Cantidad de positivos (el 0 no es positivo ni negativo)', '499606'), ('Cantidad de negativos', '500394'),
                  ('Cantidad con resto 0, 3, 5 o 6 al dividir por 7', '357343'),
                  ('Contadores por el dígito de las decenas, entre llaves', '{100174,99809,99650,100141,99897,99920,99850,99651,100421,100487}'),
                  ('El menor y su posición, como <code>valor:posición</code>', '-2147480057:406724'),
                  ('Cantidad con el mismo signo que el anterior', '500379'), ('Promedio de los de 6 dígitos (Math.round)', '-21810')])
         + '<p>Ojo con el punto 2: en JavaScript el resto lleva el signo del número (<code>-10 % 7</code> da <code>-3</code>). El campus lo '
           'corrige así: de los negativos solo cuentan los de resto 0. Si se usa el valor absoluto del resto, da 571411 y lo marca mal.</p>'
         '<h2>Solución propuesta (hecha por nosotros)</h2>'
         f'<p>Se instala la librería con <code>npm install seedrandom</code> y se corre con <code>node desafio1.js</code>.</p>'
         f'<pre>{E(open(os.path.join(d1, "desafio1.js"), encoding="utf-8").read())}</pre>'
         f'<h3>Lo que muestra</h3><pre class="sal">{E(sal1.strip())}</pre>')
    guardar(os.path.join(dest, 'desafio-1-numeros-aleatorios.pdf'),
            html_a_pdf('<h1>Desafío 1 · Conteos sobre números aleatorios</h1><div class="sub">Trabajo práctico en el aula virtual · '
                       'consigna, respuestas y solución</div>' + c, 'DDS · Desafío 1 · Números aleatorios', CSS_TP))

    d2 = os.path.join(DES, 'desafio-2')
    sal2 = correr_node(os.path.join(d2, 'desafio2.js'), d2)
    primeras = open(os.path.join(d2, 'personas.json'), encoding='utf-8').read().splitlines()[:7]
    c = ('<h2>Consigna</h2>'
         '<p>Desarrollar y probar un programa que lea el archivo <code>personas.json</code> (un arreglo de objetos con los datos de un conjunto '
         'de personas), cargue cada persona en una colección de objetos en memoria y después procese esa colección para calcular los '
         'resultados pedidos.</p><p>Objetivos: lectura de un archivo .json, creación de objetos y almacenamiento en una colección, y '
         'manipulación de colecciones con funciones de orden superior.</p>'
         f'<p>Las primeras líneas del archivo:</p><pre>{E(chr(10).join(primeras))}\n...</pre>'
         '<p>Con la colección cargada, el programa debe informar:</p><ol>'
         '<li>El promedio entero de las edades de todas las personas.</li>'
         '<li>Nombre y apellido de la persona más joven (si hay más de una con esa edad, la primera que aparece en el archivo).</li>'
         '<li>Los nombres, separados por <code>", "</code>, de todas las personas con apellido GOMEZ, ordenados alfabéticamente.</li>'
         '<li>La suma de las edades de las personas cuyo nombre tenga longitud par y cuyo apellido tenga longitud impar.</li>'
         '<li>Un objeto JSON con: <code>mayores</code> (edad &gt; 18), <code>menores</code> (edad &lt;= 18), <code>primeraMitad</code> '
         '(apellido de la A a la L) y <code>segundaMitad</code> (apellido de la M a la Z).</li>'
         '<li>Un objeto JSON con la cantidad de personas de cada uno de estos apellidos: CASTILLO, DIAZ, FERRER, PINO y ROMERO '
         '(las propiedades, en minúsculas).</li></ol>'
         '<h2>Lo que se cargaba en el aula virtual</h2>'
         + tabla([('Promedio entero de edades (Math.round)', '55'),
                  ('La persona más joven, como <code>Apellido, Nombre</code>', 'Fuentes, Ines'),
                  ('Los GOMEZ ordenados, desde el primer nombre que empieza con N, separados por «,» sin espacios', 'NOELIA,PAULA,SOFIA,VERONICA'),
                  ('Suma de edades: nombre de longitud par y apellido de longitud impar', '28733'),
                  ('mayores · menores · primeraMitad · segundaMitad', '1785 · 215 · 976 · 1024'),
                  ('castillo · diaz · ferrer · pino · romero', '14 · 20 · 16 · 0 · 26')])
         + '<p>En el punto 4 la longitud es la del texto tal cual: en «JOSE CARLOS» el espacio cuenta (11). Si se cuentan solo las letras da 29064.</p>'
         '<h2>Solución propuesta (hecha por nosotros)</h2>'
         '<p>Se corre con <code>node desafio2.js</code> en la carpeta que tiene <code>personas.json</code>.</p>'
         f'<pre>{E(open(os.path.join(d2, "desafio2.js"), encoding="utf-8").read())}</pre>'
         f'<h3>Lo que muestra</h3><pre class="sal">{E(sal2.strip())}</pre>')
    guardar(os.path.join(dest, 'desafio-2-archivo-json.pdf'),
            html_a_pdf('<h1>Desafío 2 · Proceso de un archivo JSON</h1><div class="sub">Trabajo práctico en el aula virtual · '
                       'consigna, respuestas y solución</div>' + c, 'DDS · Desafío 2 · Archivo JSON', CSS_TP))
    cod = {'desafio-1/desafio1.js': open(os.path.join(d1, 'desafio1.js'), 'rb').read(),
           'desafio-1/package.json': b'{\n  "name": "desafio-1",\n  "version": "1.0.0",\n  "main": "desafio1.js",\n'
                                     b'  "scripts": { "start": "node desafio1.js" },\n  "dependencies": { "seedrandom": "^3.0.5" }\n}\n',
           'desafio-2/desafio2.js': open(os.path.join(d2, 'desafio2.js'), 'rb').read(),
           'desafio-2/personas.json': open(os.path.join(d2, 'personas.json'), 'rb').read()}
    a_zip(os.path.join(dest, 'codigo-desafios.zip'), cod)


def main():
    global Z, CHROMIUM, TMP
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    Z = zipfile.ZipFile(sys.argv[1])
    CHROMIUM = A.chromium()
    with tempfile.TemporaryDirectory() as t:
        TMP = t
        teorico()
        recuperatorio(); libros(); veterinaria(); canchas(); starbucks()
        parcial2(1); parcial2(2)
        desafios()


if __name__ == '__main__':
    main()
