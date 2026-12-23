"""Parciales y prácticas «en papel» sobre la hoja original de la cátedra (Inglés 1 y las materias que entreguen el examen en PDF).

La hoja se usa tal cual (es un PDF digital, no una foto) y encima se escribe a mano (anotar.py): cada respuesta en la
celda, el renglón o el lugar en blanco que le corresponde; las opciones correctas se encierran y lo que se marca en el
texto se resalta. Si una respuesta no entra en la hoja, ahí queda «(sigue atrás)» y la respuesta va a una hoja de
desarrollo al final, con el número del ejercicio.

Un plan es una lista de anotaciones (hoja, tipo, ancla, texto, opciones):
  tipo 'der': la nota va en el mismo renglón, después del ancla (sobre la línea «____» si la hay).
  tipo 'abajo': en el hueco de abajo del ancla (sobre los renglones para escribir, si los hay).
  tipo 'cerca': al lado si entra en un renglón; si no, abajo.
  tipo 'celda': texto = {desplazamiento: texto}; la celda que está a ese número de columnas de la del ancla (en la misma fila).
  tipo 'circulo': encierra el ancla (texto opcional: una nota al lado).
  tipo 'resalta': resaltador sobre el ancla (en el texto del examen).
  ancla: una frase (se busca sin distinguir mayúsculas) o '=palabra' (esa palabra exacta).
  opciones: k (cuál, si hay varias), w (ancho de la nota), tam, ej (el ejercicio, para el desarrollo).
"""
import html, os, re, subprocess, tempfile

import anotar as A


def _uniq(xs, d=2.0):
    out = []
    for x in sorted(xs):
        if not out or x - out[-1] > d:
            out.append(x)
    return out


def segmentos(pg):
    """los bordes de las tablas de la hoja: (verticales [(x, y0, y1)], horizontales [(y, x0, x1)])"""
    v, h = [], []
    for d in pg.get_drawings():
        for it in d['items']:
            if it[0] == 'l':
                p, q = it[1], it[2]
                if abs(p.x - q.x) < 1.5 and abs(p.y - q.y) > 3: v.append((p.x, min(p.y, q.y), max(p.y, q.y)))
                elif abs(p.y - q.y) < 1.5 and abs(p.x - q.x) > 3: h.append((p.y, min(p.x, q.x), max(p.x, q.x)))
            elif it[0] == 're':
                r = it[1]
                if r.width < 2.5 and r.height > 3: v.append(((r.x0 + r.x1) / 2, r.y0, r.y1))
                elif r.height < 2.5 and r.width > 3: h.append(((r.y0 + r.y1) / 2, r.x0, r.x1))
                elif d.get('fill') is None:
                    v += [(r.x0, r.y0, r.y1), (r.x1, r.y0, r.y1)]; h += [(r.y0, r.x0, r.x1), (r.y1, r.x0, r.x1)]
    return v, h


def celda(pg, ancla, desplazamiento):
    """la celda de la misma fila que el ancla, corrida «desplazamiento» columnas (1 = la de la derecha)"""
    v, h = segmentos(pg)
    cy = (ancla[1] + ancla[3]) / 2
    xs = _uniq([x for x, y0, y1 in v if y0 - 1 <= cy <= y1 + 1])
    j = max((i for i, x in enumerate(xs) if x <= ancla[0] + 1), default=None)
    if j is None or not 0 <= j + desplazamiento < len(xs) - 1:
        raise ValueError(f'no encuentro la celda {desplazamiento} de la fila de {ancla}')
    x0, x1 = xs[j + desplazamiento], xs[j + desplazamiento + 1]
    cx = (x0 + x1) / 2
    ys = _uniq([y for y, a, b in h if a - 1 <= cx <= b + 1])
    arriba = max((y for y in ys if y <= ancla[1] + 3), default=ancla[1] - 3)
    abajo = min((y for y in ys if y >= ancla[3] - 1), default=ancla[3] + 14)
    return (x0, arriba, x1, abajo)


def buscar(pg, ancla, k=0):
    """el rectángulo del ancla en la hoja: una frase o '=palabra' (exacta, con mayúsculas)"""
    if ancla.startswith('='):
        w = ancla[1:]
        rs = [x[:4] for x in pg.get_text('words') if x[4].strip('.,;:…?!()«»"') == w]
    else:
        grupos = []
        for r in pg.search_for(ancla):            # una frase puede venir en pedazos: se juntan los del mismo renglón
            if grupos and abs(r.y0 - grupos[-1][1]) < 3 and -3 < r.x0 - grupos[-1][2] < 9:
                g = grupos[-1]; grupos[-1] = (g[0], min(g[1], r.y0), r.x1, max(g[3], r.y1))
            else:
                grupos.append((r.x0, r.y0, r.x1, r.y1))
        rs = grupos
    if not rs:
        raise ValueError(f'no encontré «{ancla}»')
    return tuple(rs[min(k, len(rs) - 1)])


def renglones(pg):
    """los renglones para escribir («____», «……», «.....»): ahí se puede escribir encima"""
    libres = [x[:4] for x in pg.get_text('words') if re.fullmatch(r'[_…\.]{4,}', x[4])]
    for x in pg.get_text('words'):                 # «Itself……………»: la parte de los puntos
        m = re.match(r'^(.*?[^_…\.])([_…\.]{4,})$', x[4])
        if m:
            frac = len(m.group(1)) / len(x[4])
            libres.append((x[0] + (x[2] - x[0]) * frac * 1.6, x[1], x[2], x[3]))
    return libres


def _ocupado(pg):
    """los rectángulos con texto de la hoja (sin los renglones para escribir ni los puntos de «Itself……»)"""
    rs = []
    for x in pg.get_text('words'):
        if re.fullmatch(r'[_…\.]{4,}', x[4]) or re.fullmatch(r'[:;,.\-–•]', x[4]):
            continue
        m = re.match(r'^(.*?[^_…\.])([_…\.]{4,})$', x[4])
        x1 = x[0] + (x[2] - x[0]) * len(m.group(1)) / len(x[4]) * 1.6 if m else x[2]
        rs.append((x[0], x[1], x1, x[3]))
    return rs


def _libre(caja, ocupado, W):
    x0, y0, x1, y1 = caja
    if x0 < 30 or x1 > W - 30:
        return False
    return not any(a < x1 and c > x0 and b < y1 and d > y0 for a, b, c, d in ocupado)


def _ubicar(pg, a, texto, tipo, ocupado, w_max=None, tams=(12, 11.5, 11, 10.5, 10, 9.5)):
    """una nota al lado del ancla (en el mismo renglón) o en el hueco de abajo; None si no entra"""
    W = pg.rect.width
    intentos = []
    if tipo in ('der', 'cerca'):
        x = a[2] + 6
        intentos.append((x, a[1] - 2.5, min(W - 34 - x, w_max or 1e9)))
    if tipo in ('abajo', 'cerca'):
        x = a[0]
        intentos.append((x, a[3] - .5, min(W - 34 - x, w_max or 1e9)))
    for x, y, w in intentos:
        if w < 40:
            continue
        for t in tams:
            h = A._alto_nota(texto, w, t)
            un_renglon = (h - 2) / (t * 1.1) < 1.05
            if not un_renglon and x > a[0]:                     # al costado, solo si entra en el mismo renglón
                continue
            ancho = min(w, A._ancho_texto(texto, t) + 4) if un_renglon else w      # lo que ocupa de verdad
            caja = (x, (a[1] + .5) if x > a[0] else (y + 1.5), x + ancho, y + h - 1)   # al costado no pisa el renglón de arriba
            if _libre(caja, ocupado, W):
                return x, y, ancho + 2, t, caja
    return None


def marcas(doc, plan, tam=12):
    """el plan → {hoja: [marcas de anotar]}; lo que no entra queda con «(sigue atrás)» y _atras (para el desarrollo)"""
    por_hoja, ocupados = {}, {}
    gris = '<span style="color:#475569">(sigue atrás)</span>'
    for n, tipo, ancla, texto, *op in plan:
        op = op[0] if op else {}
        pg = doc[n]
        a = buscar(pg, ancla, op.get('k', 0))
        lista = por_hoja.setdefault(n, [{'libres': renglones(pg)}])
        oc = ocupados.setdefault(n, _ocupado(pg))
        base = {'_ej': op.get('ej', ''), '_item': op.get('item', '')}
        if tipo == 'celda':
            for d, t in texto.items():
                x0, y0, x1, y1 = celda(pg, a, d)
                w, y = x1 - x0 - 7, max(y0 + 2.5, a[1] - 1.5)               # arriba, a la altura del rótulo de la fila
                tams = [t_ for t_ in (tam, 11.5, 11, 10.5, 10, 9.5, 9) if A._alto_nota(t, w, t_) <= y1 - y - 1.5]
                if tams:
                    lista.append(dict(base, fijo=(x0 + 3.5, y, w, tams[0]), n=t))
                else:                                                         # no entra en la celda: al desarrollo
                    lista.append(dict(base, fijo=(x0 + 3.5, y, w, 9), n=gris, _atras=t))
        elif tipo == 'circulo':
            lista.append(dict(base, r=a, m='circulo', mc=A.AZUL))
            oc.append((a[0] - 4, a[1] - 3, a[2] + 4, a[3] + 3))
            if texto:
                u = _ubicar(pg, a, texto, 'der', oc, tams=(10.5, 10, 9.5, 9))
                if u:
                    x, y, w, t, caja = u; oc.append(caja)
                    lista.append(dict(base, fijo=(x + 4, y, w, t), n=texto))
        elif tipo == 'resalta':
            lista.append(dict(base, r=a, m='hl'))
        else:
            u = _ubicar(pg, a, texto, tipo, oc, op.get('w'))
            if u:
                x, y, w, t, caja = u; oc.append(caja)
                lista.append(dict(base, fijo=(x, y, w, t), n=texto))
            else:
                u = _ubicar(pg, a, gris, 'der', oc, tams=(9.5,)) or _ubicar(pg, a, gris, 'abajo', oc, tams=(9.5,))
                if u:
                    x, y, w, t, caja = u; oc.append(caja)
                    lista.append(dict(base, fijo=(x, y, w, t), n=gris, _atras=texto))
                else:
                    lista.append(dict(base, _atras=texto))
    return por_hoja


def anotar_pdf(fuente, plan, destino, titulo, css_desarrollo='', chromium=None):
    """la hoja original en blanco, la misma resuelta a mano y, si algo no entró, la hoja de desarrollo"""
    import pymupdf
    src = pymupdf.open(fuente)
    with tempfile.TemporaryDirectory() as tmp:
        por_hoja = marcas(src, plan)
        atras = [(m['_ej'], m['_item'], m.pop('_atras')) for lista in por_hoja.values() for m in lista if '_atras' in m]
        for n in por_hoja:
            por_hoja[n] = [m for m in por_hoja[n] if 'fijo' in m or 'm' in m or set(m) <= {'libres'}]
        anotada = os.path.join(tmp, 'anotada.pdf')
        A.anotar_pdf(src, por_hoja, anotada, titulo)
        out = pymupdf.open()
        out.insert_pdf(src)                                           # en blanco, tal cual
        out.insert_pdf(pymupdf.open(anotada))                         # resuelta a mano
        if atras:
            dev = os.path.join(tmp, 'desarrollo.pdf')
            _imprimir(desarrollo_html(titulo, atras, css_desarrollo), dev, chromium or A.chromium())
            out.insert_pdf(pymupdf.open(dev))
        out.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
        out.del_xml_metadata()
        out.save(destino + '.tmp', garbage=4, deflate=True)
        n = len(out); out.close()
        os.replace(destino + '.tmp', destino)
        return n, len(atras)


DEV_CSS = """
@page { size: A4; margin: 16mm; }
body { font-family: Carlito, Calibri, 'DejaVu Sans', sans-serif; font-size: 11pt; color: #111; margin: 0; }
.devcab { display: flex; justify-content: space-between; align-items: baseline; border-bottom: .8pt solid #000; padding-bottom: 3pt; margin-bottom: 8pt; }
.devcab b { font-size: 14pt; } .devcab span { font-size: 10pt; color: #333; }
table { width: 100%; border-collapse: collapse; } td { border: .7pt solid #000; padding: 5pt 7pt; vertical-align: top; }
td.n { width: 22%; font-weight: 700; }
"""


def desarrollo_html(titulo, atras, css=''):
    filas = ''.join(f'<tr><td class="n">{html.escape(ej)}{(" · " + html.escape(it)) if it else ""}</td><td>{t}</td></tr>' for ej, it, t in atras)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}{DEV_CSS}</style></head><body>'
            f'<div class="devcab"><b>Desarrollo</b><span>{html.escape(titulo)}</span></div><table>{filas}</table></body></html>')


def _imprimir(doc, destino, chromium):
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'd.html'); open(h, 'w', encoding='utf-8').write(doc)
        subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={destino}', 'file://' + h], check=True, capture_output=True)
