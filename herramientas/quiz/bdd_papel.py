#!/usr/bin/env python3
"""Bases de Datos (19): piezas comunes de los exámenes «en papel» (la hoja de la cátedra pasada en limpio, resuelta a
mano encima, y abajo de la línea punteada el desarrollo). Lo usan bdd_p1.py (sumativas de DBMS y álgebra), bdd_p2.py
(normalización), bdd_p3.py (SQL) y bdd_finales.py.
Piezas: los encabezados de las hojas de la cátedra (evaluación sumativa, evaluación parcial y examen final), los
esquemas impresos (tablas con PK y FK), las tablas en 3FN y las sentencias SQL escritas a mano, y el dibujo de un
índice (fichero índice con flechas a los bloques del fichero de datos).
"""
import html, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'bases-de-datos')
AZUL = '#1d4ed8'
PUNTOS = '…………………………………'

CSS = """
.bd { font-family: Carlito, Calibri, sans-serif; font-size: 11pt; line-height: 1.3; color: #111; }
.bd .ar { font-family: Arimo, Arial, 'Liberation Sans', sans-serif; font-size: 10.4pt; }
.bd .tnr { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 11.4pt; }
.bd .cabS { display: grid; grid-template-columns: 30% 42% 28%; align-items: center; }
.bd .cabS .uni { text-align: center; font-size: 6.4pt; line-height: 1.25; color: #333; }
.bd .cabS .uni img { width: 15pt; display: block; margin: 0 auto 2pt; }
.bd .cabS .tit { text-align: center; } .bd .cabS .t1 { font-size: 14.5pt; font-weight: 700; } .bd .cabS .t2 { font-size: 10.4pt; line-height: 1.35; font-weight: 400; }
.bd .cabS .datos { font-size: 9.8pt; line-height: 1.45; }
.bd .logo { display: flex; align-items: center; gap: 4pt; }
.bd .logo .u { font-family: Arimo, Arial, sans-serif; font-weight: 700; font-size: 25pt; letter-spacing: -.5pt; }
.bd .logo .u img { width: 21pt; vertical-align: -2pt; margin-right: 2pt; }
.bd .logo .fr { border-left: 1pt solid #111; padding-left: 4pt; font-family: Arimo, Arial, sans-serif; font-size: 7pt; line-height: 1.05; letter-spacing: .3pt; }
.bd .logo .isi { font-size: 5.2pt; letter-spacing: 0; margin-top: 1pt; }
.bd .alus { margin: 6pt 0 0; font-size: 10.4pt; }
.bd .alus > div { display: grid; grid-template-columns: 1fr 36%; margin: 1pt 0; }
.bd hr { border: none; border-top: .8pt solid #333; margin: 6pt 0 8pt; }
.bd .q { margin: 3pt 0 6pt; padding-left: 18pt; text-indent: -18pt; break-inside: avoid; }
.bd .q > .n { display: inline-block; width: 18pt; text-indent: 0; }
.bd .q .mano, .bd .q .nfs, .bd .q table, .bd .q .fig, .bd .q .ops, .bd .q .esqs { text-indent: 0; }
.bd .q p { margin: 1pt 0; }
.bd .ops { margin: 2pt 0 2pt 10pt; } .bd .ops > div { margin: 3pt 0; padding-left: 64pt; text-indent: -64pt; }
.bd .ops b.o { display: inline-block; width: 64pt; text-indent: 0; white-space: nowrap; }
.bd .q ul, .bd .q li, .bd .q .estr { text-indent: 0; }
.bd .pieH { display: flex; justify-content: space-between; font-size: 8.4pt; border-top: .6pt solid #333; margin: 12pt 0 14pt; padding-top: 2pt; }
.bd .aviso { border: 1pt solid #111; font-weight: 700; font-style: italic; font-size: 9pt; text-align: center; padding: 3pt 8pt; margin: 10pt auto 0; width: 70%; }
.bd .enun { text-align: justify; margin: 4pt 0; } .bd .enun p { margin: 0 0 4pt; }
.esqs { display: flex; flex-wrap: wrap; gap: 6pt 10pt; align-items: flex-start; margin: 4pt 0 6pt; }
table.esq { border-collapse: collapse; font-size: 9.8pt; line-height: 1.15; }
table.esq th { border: .8pt solid #111; padding: 1pt 6pt; font-weight: 700; text-align: center; }
table.esq td { padding: 0 4pt; } table.esq td.a { border-left: .8pt solid #111; min-width: 70pt; }
table.esq td.k { font-size: 8.6pt; font-weight: 700; width: 14pt; }
table.esq tr:last-child td { padding-bottom: 3pt; } table.esq { border: .8pt solid #111; }
table.esq.lista td { border: .8pt solid #111; padding: 1pt 6pt; min-width: 60pt; }
table.datos2 { border-collapse: collapse; font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 10.6pt; line-height: 1.12; }
table.datos2 th { border: .7pt solid #111; padding: 0 6pt; text-align: left; font-weight: 700; }
table.datos2 td { border: .7pt solid #111; padding: 0 6pt; } table.datos2 td.d { text-align: right; }
.nfs { display: flex; flex-wrap: wrap; gap: 9pt 16pt; align-items: flex-start; margin: 4pt 0 4pt 2pt; }
.nf { font-family: Mano; color: #1d4ed8; font-size: 12.8pt; line-height: 1.04; }
.nf .nn { text-decoration: underline; font-weight: 700; margin: 0 0 1pt 18pt; }
.nf table { border-collapse: collapse; }
.nf td { padding: 0 3pt; vertical-align: top; white-space: nowrap; }
.nf td.k { font-size: 10.6pt; font-weight: 700; width: 15pt; text-align: right; padding-top: 1pt; }
.nf td.a { border-left: 1pt solid rgba(29, 78, 216, .7); }
.mano.sql { white-space: pre; font-size: 13pt; line-height: 1.1; transform: none; }
.mano.sql .c { color: #64748b; }
.mano.lin { transform: none; }
.mano .g { font-family: 'DejaVu Serif', serif; font-size: .78em; font-weight: 400; }
.mano .g sub { font-family: Mano; font-size: .9em; }
.fig { margin: 4pt 0; } .fig.c { text-align: center; }
table.tmano { font-family: Mano; color: #1d4ed8; font-size: 12.5pt; }
table.tmano td.hl { background: #fde68a; }
.dev .rot { font-family: Mano; color: #1d4ed8; font-weight: 700; font-size: 14pt; margin: 4pt 0 0; }
.dev .mano { margin: 2pt 0 3pt; }
"""


# ───────────────────────── encabezados de la cátedra ─────────────────────────
def _uni(lineas=('Universidad Tecnológica Nacional', 'Facultad Regional Córdoba', 'Ing. en Sistemas de Información')):
    return f'<div class="uni"><img src="{SP.escudo_uri()}"><div>' + '<br>'.join(lineas) + '</div></div>'


def logo_utn():
    return (f'<div class="logo"><div class="u"><img src="{SP.escudo_uri()}">UTN</div>'
            '<div class="fr">FACULTAD<br>REGIONAL<br>CÓRDOBA<div class="isi">INGENIERÍA EN SISTEMAS DE INFORMACIÓN</div></div></div>')


def alumnos(n=1, curso=False):
    fila = f'<div><span>Apellido y Nombres: {PUNTOS}{PUNTOS}</span><span>Legajo:{PUNTOS}</span></div>'
    return '<div class="alus">' + fila * n + '</div>'


def cab_sumativa(titulo, materia, modalidad, curso, fecha, n_alumnos=5):
    """las sumativas 2024 (grupales): escudo, título al centro y APROBADO/Curso/Fecha/Docente a la derecha"""
    return (f'<div class="bd"><div class="cabS">{_uni()}<div class="tit"><div class="t1">{titulo}</div>'
            f'<div class="t2">{materia}<br>{modalidad}</div></div>'
            f'<div class="datos">APROBADO: ………………<br>Curso: {curso}<br>Fecha: {fecha}<br>Docente: …………………………</div></div>'
            f'{alumnos(n_alumnos)}<hr>')


def cab_utn(titulo, materia, fecha, curso='…………', nota=True, alumno=True):
    """las hojas con el logo de la UTN (sumativas 2023 y 2025)"""
    der = f'Curso: {curso}<br>Fecha: {fecha}<br>Docente…………………………' + ('<br>Nota: ………………' if nota else '')
    h = (f'<div class="bd"><div class="cabS">{logo_utn()}<div class="tit"><div class="t1">{titulo}</div><div class="t2">{materia}</div></div>'
         f'<div class="datos">{der}</div></div><hr>')
    return h + (alumnos(1) if alumno else '')


def cab_parcial(materia, modalidad, fecha, escudo=True):
    """la hoja de evaluación parcial (2016 a 2018): escudo (la de 2018 no lo tiene), título y Puntos/Curso/Fecha/Docente"""
    return (f'<div class="bd"><div class="cabS">{_uni() if escudo else "<div></div>"}'
            f'<div class="tit"><div class="t1">EVALUACIÓN PARCIAL</div><div class="t2">{materia}<br>{modalidad}</div></div>'
            f'<div class="datos">Puntos: ……<br>Curso: …….…<br>Fecha: {fecha}<br>Docente…………………………</div></div><hr>')


def cab_final(fecha, ciclo, hoja='1/1', nota=True):
    """el examen final unificado: GESTIÓN DE DATOS – Examen Final Práctico"""
    return ('<div class="bd"><div class="cabS">' + _uni() +
            '<div class="tit"><div class="t1">GESTIÓN DE DATOS</div><div class="t2"><b>Examen Final Práctico</b></div></div>'
            '<div class="datos">Práctico: …… (……………)<br>Teórico: …… (……………)<br>Fecha: ' + fecha + '</div></div>'
            f'<div class="pieH" style="margin:4pt 0 2pt"><span>Ciclo lectivo: {ciclo} – Examen Final Unificado &nbsp; F0025-W-201102</span><span>Hoja: {hoja}</span></div>'
            + ('<div style="font-size:10pt;margin:2pt 0">NOTA FINAL:</div>' if nota else '') + alumnos(1) + '<hr>')


def pie(izq, der=''):
    return f'<div class="pieH"><span>{izq}</span><span>{der}</span></div>'


# ───────────────────────── lo impreso ─────────────────────────
def q(n, texto, *partes):
    """una consigna numerada con lo que va debajo (esquemas, opciones y la respuesta a mano)"""
    return f'<div class="q"><span class="n">{n}</span>{texto}' + ''.join(partes) + '</div>'


def esq(nombre, *attrs):
    """un esquema impreso: 'PK:Legajo', 'Id_Barrio:FK', 'PK:Id_Cliente:FK' o el atributo solo"""
    h = f'<table class="esq"><tr><th colspan="3">{nombre}</th></tr>'
    for a in attrs:
        p = a.split(':'); pk = p[0] == 'PK'; fk = p[-1] == 'FK'
        nom = p[1] if pk else p[0]
        h += f'<tr><td class="k">{"PK" if pk else ""}</td><td class="a">{nom}</td><td class="k">{"FK" if fk else ""}</td></tr>'
    return h + '</table>'


def esq_lista(nombre, *attrs):
    """la relación como lista con recuadros (Estudiantes / Leg / Nombre …)"""
    return f'<table class="esq lista"><tr><th>{nombre}</th></tr>' + ''.join(f'<tr><td>{a}</td></tr>' for a in attrs) + '</table>'


def esqs(*t): return '<div class="esqs">' + ''.join(t) + '</div>'


def ops(*pares):
    """opciones impresas: ops(('A', texto), …); la correcta lleva '*' delante de la letra y sale encerrada a mano"""
    h = '<div class="ops">'
    for letra, t in pares:
        ok = letra.startswith('*'); letra = letra.lstrip('*')
        o = f'Opción {letra})'
        h += f'<div><b class="o">{f"<span class=circ>{o}</span>" if ok else o}</b>{t}</div>'
    return h + '</div>'


def tdat(enc, filas, der=()):
    """tabla de datos impresa (como la relación Alumnos de la sumativa)"""
    h = '<table class="datos2"><tr>' + ''.join(f'<th>{e}</th>' for e in enc) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td{" class=d" if i in der else ""}>{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return h + '</table>'


# ───────────────────────── lo escrito a mano ─────────────────────────
def mano(*lineas, lin=False):
    return f'<div class="mano{" lin" if lin else ""}">' + '<br>'.join(lineas) + '</div>'


def circ(t): return f'<span class="circ">{t}</span>'
ATRAS = ' <span class="atras">(sigue atrás)</span>'


def sql(texto):
    """una sentencia escrita a mano, respetando los renglones y la sangría"""
    return f'<div class="mano sql">{html.escape(texto.strip(chr(10)))}</div>'


def g(t):
    """símbolos del álgebra relacional (π, σ, ⋈, −, ∪, ∩, ×) en una letra que los tiene"""
    return f'<span class="g">{t}</span>'


def nf(nombre, *attrs):
    """una tabla en 3FN, como la pide la cátedra: nombre subrayado en mayúsculas, PK a la izquierda y FK a la derecha"""
    h = f'<div class="nf"><div class="nn">{nombre}</div><table>'
    for a in attrs:
        p = a.split(':'); pk = p[0] == 'PK'; fk = p[-1] == 'FK'
        nom = p[1] if pk else p[0]
        h += f'<tr><td class="k">{"PK" if pk else ""}</td><td class="a">{nom}</td><td class="k">{"FK" if fk else ""}</td></tr>'
    return h + '</table></div>'


def nfs(*t): return '<div class="nfs">' + ''.join(t) + '</div>'


def tmano(enc, filas, resaltar=()):
    h = '<table class="tmano"><tr>' + ''.join(f'<th>{e}</th>' for e in enc) + '</tr>'
    for i, f in enumerate(filas):
        cl = ' class="hl"' if i in resaltar else ''
        h += '<tr>' + ''.join(f'<td{cl}>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def svg_indice(entradas, bloques, titulo_idx, titulo_dat, campos, ancho=560, ws=(52, 78, 62, 62), wi=128, xd=250):
    """el fichero índice (valor y puntero) a la izquierda, los bloques del fichero de datos a la derecha y una flecha de
    cada entrada a su bloque. entradas: [(valor, nº de bloque)]; bloques: [[fila, …], …] con las filas como tuplas."""
    fy, lh = 30, 15.5
    xi = 6                               # índice a la izquierda; datos desde xd; ws: anchos de las columnas de datos
    ws = ws[:len(campos)]
    alto_bloques = sum(len(b) for b in bloques) * lh + (len(bloques) - 1) * 8
    H = fy + max(len(entradas) * lh, alto_bloques) + 14
    az = AZUL
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{H:.0f}" viewBox="0 0 {ancho} {H:.0f}" font-family="Mano" fill="{az}">',
         f'<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{az}"/></marker></defs>',
         f'<text x="{xi}" y="16" font-size="13" font-weight="700">{titulo_idx}</text>',
         f'<text x="{xd}" y="16" font-size="13" font-weight="700">{titulo_dat}</text>']
    x = xd
    for c, w in zip(campos, ws):
        s.append(f'<text x="{x + 3}" y="{fy - 2}" font-size="11">{c}</text>'); x += w
    # bloques
    y, ybl = fy, []
    for k, b in enumerate(bloques):
        y0 = y
        for f in b:
            x = xd
            for c, w in zip(f, ws):
                s.append(f'<text x="{x + 3}" y="{y + 11.5}" font-size="12">{c}</text>'); x += w
            y += lh
        s.append(f'<rect x="{xd}" y="{y0}" width="{sum(ws)}" height="{y - y0}" fill="none" stroke="{az}" stroke-width="1"/>')
        s.append(f'<text x="{xd + sum(ws) + 6}" y="{(y0 + y) / 2 + 4}" font-size="12" font-weight="700">B{k + 1}</text>')
        ybl.append((y0, y)); y += 8
    # índice
    s.append(f'<rect x="{xi}" y="{fy}" width="{wi}" height="{len(entradas) * lh}" fill="none" stroke="{az}" stroke-width="1"/>')
    s.append(f'<line x1="{xi + wi - 56}" y1="{fy}" x2="{xi + wi - 56}" y2="{fy + len(entradas) * lh}" stroke="{az}" stroke-width="1"/>')
    for i, (v, b) in enumerate(entradas):
        yy = fy + i * lh
        if i: s.append(f'<line x1="{xi}" y1="{yy}" x2="{xi + wi}" y2="{yy}" stroke="{az}" stroke-width=".5" opacity=".6"/>')
        s.append(f'<text x="{xi + 4}" y="{yy + 11.5}" font-size="12">{v}</text><text x="{xi + wi - 48}" y="{yy + 11.5}" font-size="12">• B{b}</text>')
        y0, y1 = ybl[b - 1]
        s.append(f'<line x1="{xi + wi - 18}" y1="{yy + lh / 2}" x2="{xd - 2}" y2="{y0 + 6 + (i % 3) * 2}" stroke="{az}" stroke-width=".9" marker-end="url(#fl)"/>')
    return ''.join(s) + '</svg>'


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{titulo}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


# ───────────────────────── PDF ─────────────────────────
def guardar(paginas, destino, titulo, chromium=None):
    """una página del alto justo por examen"""
    import pymupdf
    chromium = chromium or A.chromium()
    final = pymupdf.open()
    with tempfile.TemporaryDirectory() as tmp:
        for i, cuerpo in enumerate(paginas):
            crudo = os.path.join(tmp, f'p{i}.pdf')
            SP.a_pdf_largo(cuerpo, crudo, chromium, CSS)
            final.insert_pdf(pymupdf.open(crudo))
    final.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    final.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    final.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(final), 'página(s)')
