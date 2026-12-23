# Sintaxis y Semántica · cada examen «en papel», como lo entrega la cátedra, resuelto por alguien que lo estudió:
#  1) la hoja del examen completa (escudo y encabezado de la UTN, tabla de consignas con el puntaje, letra Calibri
#     —Carlito, que mide igual—), con lo importante de cada consigna resaltado y la respuesta escrita a mano
#     (Caveat en birome azul) en el espacio de cada consigna;
#  2) después, solo para las consignas que no entran a mano (grafos, tablas, pasos), el «desarrollo», con el mismo
#     aspecto de hoja: el número y el puntaje de la consigna a la izquierda y el desarrollo al lado, sin repetir el
#     enunciado ni lo que ya está escrito.
# ssl_parciales.py arma los PDF (hoja, desarrollo, hoja, desarrollo…) a partir de los datos de cada examen.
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
table.cons td.n { width: 18pt; text-align: center; font-weight: 700; }
table.cons td.pt { width: 30pt; text-align: center; font-size: 9.5pt; }
table.cons tr { break-inside: avoid; }
.en p, .dev p { margin: 0 0 3pt; } .en ul, .en ol, .dev ul, .dev ol { margin: 1pt 0 3pt 15pt; padding: 0; } .en li, .dev li { margin: 1pt 0; }
.en .res { font-weight: 400; background: none; color: inherit; padding: 0; }
table.t { border-collapse: collapse; margin: 4pt 0; font-size: 9.5pt; background: #fff; break-inside: avoid; }
table.t td, table.t th { border: .6pt solid #000; padding: 1pt 6pt; text-align: center; }
table.t th { font-weight: 700; background: #f1f1f1; }
table.t.izq td { text-align: left; }
table.t.mt td { font-size: 8.4pt; white-space: nowrap; padding: 1pt 4pt; }
.en .fig svg { max-width: 60%; }
.en .tip, .en .pie { display: none; }
mark { background: linear-gradient(transparent 12%, rgba(253, 224, 71, .75) 12%, rgba(253, 224, 71, .75) 88%, transparent 88%); color: inherit; padding: 0 1pt; }
.mano { font-family: Mano; color: #1d4ed8; font-size: 13.5pt; line-height: 1.08; margin: 5pt 0 2pt 4pt; transform: rotate(-.4deg); transform-origin: 0 0; }
.mano b { font-weight: 700; }
.mano sup, .mano sub { font-size: .7em; }
.mano .atras { color: #475569; font-size: 12pt; }
.mano.it { margin: 1pt 0 3pt 2pt; font-size: 13pt; }
.circ { display: inline-block; border: 1.3pt solid #1d4ed8; border-radius: 50%; padding: 0 2pt; margin: -1pt 1pt -1pt 1pt; transform: rotate(-8deg); }
table.tmano { border-collapse: collapse; margin: 2pt 0 2pt 0; font-size: 12.5pt; line-height: 1.05; }
table.tmano td, table.tmano th { border: .9pt solid rgba(29, 78, 216, .5); padding: 1pt 5pt; text-align: left; vertical-align: top; }
table.tmano th { font-weight: 700; }
.pie2 { display: flex; justify-content: space-between; font-size: 8.2pt; color: #333; margin-top: 6pt; }
/* desarrollo */
.devcab { display: flex; justify-content: space-between; align-items: baseline; border-bottom: .8pt solid #000; padding-bottom: 3pt; margin-bottom: 6pt; }
.filas { border-top: .7pt solid #000; }
.fila { display: grid; grid-template-columns: 30pt 42pt 1fr; border: .7pt solid #000; border-top: none; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.fila > div { padding: 4pt 6pt; }
.fila .n { border-right: .7pt solid #000; text-align: center; font-weight: 700; padding: 4pt 0; }
.fila .pt { border-right: .7pt solid #000; text-align: center; font-size: 9.5pt; padding: 4pt 0; }
.fila .c { min-width: 0; }
.dev .item { margin: 0 0 5pt; }
.dev p:has(> b:only-child), .dev .item > b:first-child { break-after: avoid; }
.dev .item > p:first-of-type { display: inline; }
.devcab b { font-size: 13pt; } .devcab span { font-size: 9.5pt; color: #333; }
.dev .res { background: linear-gradient(transparent 10%, rgba(253, 224, 71, .7) 10%, rgba(253, 224, 71, .7) 90%, transparent 90%); font-weight: 700; padding: 0 2pt; }
.dev .tip { font-style: italic; color: #444; margin: 3pt 0; }
.dev .fig { margin: 4pt 0; text-align: center; break-inside: avoid; }
.dev .fig svg { height: auto; }
.dev .fig .pie { font-size: 8pt; color: #555; }
.dev .mono { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.6pt; }
.dev .dos { display: flex; gap: 14pt; align-items: flex-start; flex-wrap: wrap; }
sub, sup { font-size: .72em; line-height: 0; }
"""

# lo que se resalta en cada consigna: lo primero que aparece de esta lista (lo que pide, en pocas palabras)
CLAVES = [
    'estado final y vaciado de pila', 'gramática atribuida', 'mecanismo de evaluación', 'máquina abstracta más restrictiva', 'más restrictiva', 'determinista o no determinista', 'determinista o no',
    'segundo y el tercer movimiento', 'segundo y tercer movimiento', 'primeros 3 movimientos', 'tabla operativa', 'árbol de descripciones instantáneas',
    'árbol de configuraciones', 'complejidad estructural', 'complejidad espacial', 'complejidad temporal', 'definición formal', 'Definir formalmente',
    'forma normal de Greibach', 'Forma Normal de Greibach', 'forma normal de Chomsky', 'Forma Normal de Chomsky', 'FNG', 'FNC',
    'recursividad por izquierda', 'recursión por izquierda', 'gramática limpia', 'Gramática Limpia', 'bien formada', 'AFD mínimo', 'mínimo',
    'no conexos', 'conjunto cociente', 'T y T', 'AFD equivalente', 'expresión regular', 'expresiones regulares', 'analizador sintáctico ascendente',
    'analizador sintáctico descendente', 'Analizador Sintáctico Descendente', 'ASD', 'ASA', 'LL(k)', 'LR(k)', 'clase P', 'P y NP', 'tratables',
    'ejecutora de procedimientos', 'ejecutoras de procedimientos', 'ejecutores de procedimientos', 'movimiento generalizado', 'configuración',
    'descripción instantánea', 'función de transición', 'gramática con atributos', 'Gramática con Atributos', 'atributos', 'semántica',
    'Algoritmo de Thompson', 'algoritmo de Thompson', 'Thompson', 'ambigua', 'jerarquía', 'Chomsky', 'equivalentes', 'Q/E', 'conexo',
    'lenguaje generado', 'lenguaje aceptado', 'acepta', 'Máquina de Turing', 'máquina de Turing', 'MT', 'ALA', 'autómata con pila', 'AP',
    'compilador', 'compilación', 'Mealy', 'Moore', 'AFDB', 'AFND', 'AFD', 'gramática', 'accesible', 'no deterministas',
    'NP-completos', 'tiempo polinómico', 'clase de problemas P', 'iguales', 'minimización', 'características', 'movimiento',
]


def escudo_uri():
    import pymupdf
    d = pymupdf.open(ESCUDO_DE)
    info = min(d[0].get_image_info(xrefs=True), key=lambda i: i['width'] * i['height'])     # el escudo es la imagen chica
    return 'data:image/png;base64,' + base64.b64encode(d.extract_image(info['xref'])['image']).decode()


def _plano(h):
    """el texto de un HTML, sin etiquetas (salvo exponentes y subíndices)"""
    return html.unescape(re.sub(r'<(?!/?su[bp]\b)[^>]+>', '', h)).strip()


def _largo(h): return len(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', h))).strip())


def necesita_desarrollo(rta):
    """lo que no entra a mano en la hoja: grafos, tablas grandes, árboles o una resolución larga"""
    return bool(re.search(r'<svg|<table|class="mono"', rta)) or _largo(rta) > 620


def resaltar(en):
    """resalta en el enunciado lo que pide la consigna (lo primero de CLAVES que aparezca fuera de las etiquetas)"""
    opc = next((o.start() for o in re.finditer(r'(?:(?<=^)|(?<=[\s:>¿]))a\)\s', en) if _afuera(en, o.start())), len(en))
    for c in CLAVES:                                         # (nunca dentro de las opciones: no se resalta una opción)
        m = re.search(r'(?<![\w>])' + re.escape(c) + r'(?![\w])', en[:opc])
        if m and _afuera(en, m.start()):
            return en[:m.start()] + f'<mark>{c}</mark>' + en[m.end():]
    return en


def _afuera(h, i):
    """True si la posición i del HTML está fuera de una etiqueta"""
    return h.rfind('<', 0, i) <= h.rfind('>', 0, i)


def _a_mano_html(rta):
    """la resolución corta, pasada a lo que se escribe a mano: renglones por ítem y lo resaltado en negrita"""
    h = re.sub(r'<span class="res">(.*?)</span>', r'<b>\1</b>', rta, flags=re.S)
    h = re.sub(r'<div class="tip">.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<li>', '<br>• ', h)
    h = re.sub(r'</p>\s*<p>', '<br>', h)
    h = re.sub(r'<(?!/?(?:b|br|sub|sup)\b)[^>]+>', '', h)
    h = re.sub(r'^(\s*<br>)+', '', h.strip())
    h = re.sub(r'(<br>\s*)+$', '', h)
    return re.sub(r'\s+', ' ', h).strip()


def _cabe_a_mano(h):
    return not re.search(r'<svg|<table|class="mono"|class="dos"', h) and _largo(h) <= 420


# ── 1) opción múltiple: la letra correcta se encierra a mano en el enunciado ─────────────────────────────────
def _opciones(en, rta):
    m = re.match(r'\s*(<p>)?\s*<span class="res">(.*?)</span>', rta, flags=re.S)
    if not m: return en, rta
    letras = re.match(r'^((?:[a-f]\)(?:\s*(?:,|y)\s*)?)+)', _plano(m.group(2)))
    if not letras: return en, rta
    elegidas = re.findall(r'([a-f])\)', letras.group(1))
    # las opciones del enunciado, en orden: a), b), c)… (la primera de cada letra después de la anterior)
    pos, desde = {}, 0
    for L in 'abcdef':
        for o in re.finditer(r'(?:(?<=^)|(?<=[\s:>¿]))(?<!, )' + L + r'\)', en):
            if o.start() >= desde and _afuera(en, o.start()):
                pos[L] = o.start(); desde = o.end(); break
        else:
            break
    if not all(L in pos for L in elegidas): return en, rta
    for L in sorted(elegidas, key=lambda L: -pos[L]):
        i = pos[L]
        en = en[:i] + f'<span class="circ">{L})</span>' + en[i + 2:]
    # en lo escrito a mano ya no hace falta la letra: queda la explicación
    res = re.sub(r'^\s*(?:[a-f]\)(?:\s*(?:,|y)\s*)?)+', '', m.group(2)).strip()
    despues = rta[m.end():]
    if res and _largo(despues) == 0 and _plano(res) in _plano(en): res = ''    # «a) AF»: la opción ya está encerrada
    despues = re.sub(r'^\s*[:.,]\s*', '', despues) if not res else despues
    nuevo = (m.group(1) or '') + (f'<span class="res">{res}</span>' if res else '') + despues
    return en, nuevo


# ── 2) consignas con ítems: la respuesta de cada ítem se escribe debajo del ítem ─────────────────────────────
_LISTA = re.compile(r'<(ul|ol)>((?:(?!<(?:ul|ol)>).)*?)</\1>', re.S)


def _items(h):
    return re.findall(r'<li>((?:(?!<li>).)*?)</li>', h, flags=re.S)


def _por_item(en, rta):
    le, lr = _LISTA.search(en), _LISTA.search(rta)
    if not le or not lr: return en, rta, ''
    ie, ir = _items(le.group(2)), _items(lr.group(2))
    if len(ie) < 2 or len(ie) != len(ir): return en, rta, ''
    atras, nuevos = '', []
    for k, (e, r) in enumerate(zip(ie, ir), 1):
        if _cabe_a_mano(r):
            nota = _a_mano_html(r)
        else:
            corto, resto = _resumen(r)
            nota = (corto + ' ' if corto else '') + '<span class="atras">(sigue atrás)</span>'
            atras += f'<div class="item"><b>{k})</b> {resto}</div>'
        nuevos.append(f'<li>{e}<div class="mano it">{nota}</div></li>')
    lista = f'<{le.group(1)}>' + ''.join(nuevos) + f'</{le.group(1)}>'
    en = en[:le.start()] + lista + en[le.end():]
    rta = rta[:lr.start()] + rta[lr.end():]
    return en, rta, atras


# ── 3) una tabla para completar: se completa a mano ──────────────────────────────────────────────────────────
def _tabla_simple(h):
    tablas = re.findall(r'<table.*?</table>', h, flags=re.S)
    if len(tablas) != 1 or re.search(r'<svg|class="mono"|class="dos"', h): return False
    filas = len(re.findall(r'<tr>', tablas[0]))
    fuera = _largo(h.replace(tablas[0], ''))
    return 2 <= filas <= 10 and _largo(tablas[0]) <= 950 and fuera <= 200


def _tabla_a_mano(h):
    t = re.sub(r'<table class="[^"]*">', '<table class="tmano">', h)
    t = t.replace('✔', 'X')
    t = re.sub(r'<span class="res">(.*?)</span>', r'<b>\1</b>', t, flags=re.S)
    t = re.sub(r'<div class="tip">.*?</div>', '', t, flags=re.S)
    return re.sub(r'</?p>', '', t)


# ── 4) lo que va al desarrollo: en la hoja, la idea o lo resaltado; atrás, el resto (sin repetir) ───────────
def _idea(rta):
    m = re.search(r'<p>(?:(?!<p>).)*?Idea:\s*((?:(?!<p>).)*?)</p>', rta, flags=re.S)
    return m


_FIG = re.compile(r'\s*<(?:table|svg|div class="(?:fig|dos)")')


def _sacar(rta, p, t=None):
    """saca el párrafo p del desarrollo. Si presentaba una figura o tabla, deja su rótulo («b)» o «… de G1:»)."""
    t = p.group(1) if t is None else t
    queda, sigue = '', rta[p.end():]
    pie = re.search(r'(?<=[.)])\s+([^.<>]*:)\s*$', t)
    if pie and _FIG.match(sigue):
        t, queda = t[:pie.start()], f'<p>{pie.group(1)}</p>'
    else:
        rot = re.match(r'\s*([a-f]\))\s', _plano(p.group(1)))
        if rot and _FIG.match(sigue): queda = f'<p><b>{rot.group(1)}</b></p>'
    return t, rta[:p.start()] + queda + rta[p.end():]


def _resumen(rta):
    """→ (lo que se escribe en la hoja, lo que queda para el desarrollo): la idea y las respuestas cortas arriba;
    los grafos, tablas y pasos atrás, sin repetir lo de arriba"""
    cortos, total = [], 0
    m = _idea(rta)
    if m:
        cortos.append('idea: ' + _a_mano_html(m.group(1))); total = _largo(m.group(1))
        rta = rta[:m.start()] + rta[m.end():]
    parrafos = [p for p in re.finditer(r'<p>((?:(?!<p>).)*?)</p>', rta, flags=re.S)
                if '<span class="res">' in p.group(1) and _cabe_a_mano(p.group(1)) and _largo(p.group(1)) <= 340]
    if parrafos and total + sum(_largo(p.group(1)) for p in parrafos) <= 520:
        sueltos = []
        for p in reversed(parrafos):
            t, rta = _sacar(rta, p)
            # si el párrafo de antes lo presenta («b) Las reglas entran reflejadas…:»), van juntos a la hoja
            antes = re.search(r'<p>((?:(?!<p>).)*?:)</p>\s*$', rta[:p.start()], flags=re.S)
            if antes and '<span class="res">' not in antes.group(1) and _cabe_a_mano(antes.group(1)) and _largo(antes.group(1)) <= 200:
                t = antes.group(1) + ' ' + t
                rta = rta[:antes.start()] + rta[antes.end():]
            sueltos.insert(0, _a_mano_html(t))
        cortos += sueltos
    if cortos: return '<br>'.join(cortos), rta
    primero = re.search(r'<p>((?:(?!<p>).)*?)</p>', rta, flags=re.S)
    if primero and _cabe_a_mano(primero.group(1)):
        t = primero.group(1)
        corte = next((c for c in re.finditer(r'(?<=[^\s.])\.\s', t) if _afuera(t, c.start()) and 40 <= c.start() <= 260
                      and _plano(t[:c.start()]).count('(') == _plano(t[:c.start()]).count(')')), None)
        if corte is None and 30 <= _largo(t) <= 260:
            t, rta = _sacar(rta, primero)
            return _a_mano_html(t), rta
        if corte is not None:
            return (_a_mano_html(t[:corte.start() + 1]),
                    rta[:primero.start()] + '<p>' + t[corte.end():] + '</p>' + rta[primero.end():])
    res = list(dict.fromkeys(_plano(x) for x in re.findall(r'<span class="res">(.*?)</span>', rta, flags=re.S)))
    corto = ' · '.join(f'<b>{html.escape(x)}</b>' for x in res if len(x) <= 120)[:400] if res else ''
    return corto, rta


def _vacio(h): return not h or (_largo(h) == 0 and not re.search(r'<svg|<table', h))


def repartir(en, rta):
    """una consigna → (enunciado con las marcas a mano, lo escrito a mano debajo, el desarrollo o None)"""
    en = resaltar(en)
    en, rta = _opciones(en, rta)
    en, rta, atras = _por_item(en, rta)
    rta = re.sub(r'<div class="tip">.*?</div>', '', rta, flags=re.S)
    if _vacio(rta):
        mano, dev = '', ''
    elif _tabla_simple(rta):
        mano, dev = _tabla_a_mano(rta), ''
    elif not necesita_desarrollo(rta):
        mano, dev = _a_mano_html(rta), ''
    else:
        corto, dev = _resumen(rta)
        mano = (corto + ' ' if corto else '') + '<span class="atras">(sigue atrás)</span>'
        if _vacio(dev): mano, dev = corto, ''
        elif _FIG.match(dev) and re.search(r'(?<![\w(])a\)\s', _plano(en)):
            dev = '<p><b>a)</b></p>' + dev                # el grafo sin rótulo es la parte a)
    dev = atras + (dev or '')
    return en, mano, (dev if not _vacio(dev) else None)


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
    t3 = ' · '.join(([tema.group(0).upper()] if tema else []) + [e.upper() for e in extra])
    anio = fecha[-4:] if fecha else (re.search(r'(20\d\d)', t + x['sub']) or [None, ''])[1]
    return t1, t3, fecha or '…… / …… / ……', anio


def _num(n): return html.escape(n.split(' ')[0])


def _pts(pts): return html.escape(pts.replace(' puntos', '').replace('puntos', ''))


def hoja(x, parte):
    """el cuerpo HTML de la hoja del examen, con lo resaltado y lo escrito a mano"""
    t1, t3, fecha, anio = datos(x, parte)
    filas = ''
    for n, pts, en, rta in x['q']:
        en2, mano, _ = repartir(en, rta)
        filas += (f'<tr><td class="n">{_num(n)}</td><td class="pt">{_pts(pts)}</td><td><div class="en">{en2}</div>'
                  + (f'<div class="mano">{mano}</div>' if mano else '') + '</td></tr>')
    return (f'<div class="cab"><div class="uni"><img src="{escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>Ing. en Sistemas de Información</div>'
            f'<div class="tit"><div class="t1">{t1}</div><div class="t2">SINTAXIS Y SEMÁNTICA DE LOS LENGUAJES</div><div class="t3">{t3}</div></div>'
            f'<div class="datos">Nota: ……… (………………)<br>Curso: 2K…… Fecha: {fecha}<br>Docente: ………………………</div></div>'
            f'<div class="alu"><span>Apellido y Nombres: …………………………………………………………</span><span>Legajo: ………………</span></div>'
            f'<table class="cons">{filas}</table>'
            f'<div class="pie2"><span>↑ La segunda columna indica el puntaje de cada consigna.</span><span>Ciclo lectivo: {anio or "……"}</span></div>')


def desarrollo(x, parte):
    """lo que no entró a mano, con el mismo formato de hoja (número y puntaje, sin repetir el enunciado). None si no hay."""
    filas = ''
    for n, pts, en, rta in x['q']:
        dev = repartir(en, rta)[2]
        if dev:
            filas += f'<div class="fila"><div class="n">{_num(n)}</div><div class="pt">{_pts(pts)}</div><div class="c">{dev}</div></div>'
    if not filas: return None
    t1, t3, fecha, _ = datos(x, parte)
    return (f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{t1} · {x["t"]}</span></div>'
            f'<div class="filas">{filas}</div></div>')


def examen(x, parte):
    """el examen entero en una sola hoja larga: la hoja de la cátedra resuelta a mano y, abajo, el desarrollo"""
    dev = desarrollo(x, parte)
    return hoja(x, parte) + (dev or '')


LARGA = ("@page { size: 210mm 4000mm; margin: 12mm 13mm 0 13mm; }"
         " .dev { margin-top: 10mm; border-top: 1.2pt dashed #94a3b8; padding-top: 7mm; }")


def a_pdf_largo(cuerpo, destino, chromium, css_extra=''):
    """una sola página del alto justo: se imprime en una hoja muy alta y se recorta debajo de lo último que hay"""
    import pymupdf
    crudo = destino + '.crudo.pdf'
    a_pdf(cuerpo, crudo, chromium, css_extra + LARGA)
    d = pymupdf.open(crudo)
    assert len(d) == 1, f'el examen no entra en una hoja de 4 m ({len(d)} páginas)'
    pag = d[0]; W, H = pag.rect.width, pag.rect.height
    cajas = [pymupdf.Rect(r) for _, r in pag.get_bboxlog()]
    fondo = max(r.y1 for r in cajas if not r.is_empty and r.height < H * .9)
    alto = min(H, fondo + 34)                                  # 12 mm de margen abajo
    pag.set_mediabox(pymupdf.Rect(0, H - alto, W, H))         # en coordenadas PDF: se queda la parte de arriba
    d.save(destino); d.close(); os.remove(crudo)


def a_pdf(cuerpo, destino, chromium, css_extra=''):
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS.replace("%(m)s", MANO)}{css_extra}</style></head>'
           f'<body>{cuerpo}</body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'hoja.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h], check=True, capture_output=True)
