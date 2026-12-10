"""Dibujos UML en SVG para los PDF de Diseño de Sistemas (DSI).

- secuencia(): diagrama de secuencia con actor, pantalla («boundary»), gestor («control») y entidades,
  con mensajes, autollamadas, fragmentos loop / opt y notas. Si es largo se corta en varias hojas.
- maquina(): máquina de estados con estados en posiciones fijas y transiciones (con quiebres).
- clases(): diagrama de clases de análisis con estereotipos, atributos, métodos y asociaciones.
"""
from html import escape as _e

AZ, AZC, NAR, GR, TX = '#0e7490', '#cffafe', '#ea580c', '#94a3b8', '#0f172a'
FUENTE = "font-family='DejaVu Sans, Inter, sans-serif'"


def _t(x, y, s, tam=11, ancla='start', peso='normal', color=TX, it=False):
    st = " font-style='italic'" if it else ''
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{tam}' text-anchor='{ancla}' font-weight='{peso}' fill='{color}'{st}>{_e(s)}</text>"


def _flecha(x1, y1, x2, y2, color=TX, ancho=1.2, punta='llena', guiones=False):
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    L, A = 8, 4
    bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
    px, py = -math.sin(ang) * A, math.cos(ang) * A
    d = " stroke-dasharray='5 3'" if guiones else ''
    s = f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{bx if punta == 'llena' else x2:.1f}' y2='{by if punta == 'llena' else y2:.1f}' stroke='{color}' stroke-width='{ancho}'{d}/>"
    if punta == 'llena':
        s += f"<polygon points='{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}' fill='{color}'/>"
    elif punta == 'abierta':
        s += f"<polyline points='{bx + px:.1f},{by + py:.1f} {x2:.1f},{y2:.1f} {bx - px:.1f},{by - py:.1f}' fill='none' stroke='{color}' stroke-width='{ancho}'/>"
    return s


def _icono(tipo, cx, cy):
    """Íconos de Jacobson: actor, boundary (pantalla), control (gestor) y entity."""
    r = 11
    if tipo == 'actor':
        return (f"<circle cx='{cx}' cy='{cy - 9}' r='5' fill='none' stroke='{TX}'/>"
                f"<line x1='{cx}' y1='{cy - 4}' x2='{cx}' y2='{cy + 7}' stroke='{TX}'/>"
                f"<line x1='{cx - 7}' y1='{cy}' x2='{cx + 7}' y2='{cy}' stroke='{TX}'/>"
                f"<polyline points='{cx - 6},{cy + 15} {cx},{cy + 7} {cx + 6},{cy + 15}' fill='none' stroke='{TX}'/>")
    base = f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{AZC}' stroke='{AZ}' stroke-width='1.3'/>"
    if tipo == 'boundary':
        return base + f"<line x1='{cx - r - 6}' y1='{cy - 9}' x2='{cx - r - 6}' y2='{cy + 9}' stroke='{AZ}' stroke-width='1.3'/><line x1='{cx - r - 6}' y1='{cy}' x2='{cx - r}' y2='{cy}' stroke='{AZ}' stroke-width='1.3'/>"
    if tipo == 'control':
        return base + f"<polyline points='{cx + 1},{cy - r - 4} {cx + 5},{cy - r} {cx + 1},{cy - r + 4}' fill='none' stroke='{AZ}' stroke-width='1.3'/>"
    return base.replace(AZC, '#ffedd5').replace(AZ, NAR) + f"<line x1='{cx - r}' y1='{cy + r + 1}' x2='{cx + r}' y2='{cy + r + 1}' stroke='{NAR}' stroke-width='1.3'/>"


def secuencia(participantes, mensajes, ancho_col=104, paso=19, por_hoja=600, titulo=''):
    """participantes: lista de (id, rótulo, tipo) con tipo en actor/boundary/control/entity.
    mensajes: lista de tuplas:
      ('m', desde, hasta, texto)      mensaje (si desde == hasta, autollamada)
      ('r', desde, hasta, texto)      respuesta (línea punteada)
      ('loop'|'opt', texto, desde, hasta)  abre un fragmento que cubre de la columna desde a la columna hasta
      ('fin',)                        cierra el último fragmento
      ('nota', columna, texto)        nota al costado de una línea de vida
      ('corte',)                      fuerza una hoja nueva
    por_hoja: alto máximo (en px del dibujo) de los mensajes de cada hoja.
    Devuelve una lista de SVG (uno por hoja)."""
    col = {p[0]: i for i, p in enumerate(participantes)}
    X = lambda c: 60 + col[c] * ancho_col
    W = 60 + (len(participantes) - 1) * ancho_col + 70
    hojas, filas = [], []
    alto = lambda m: {'loop': 20, 'opt': 20, 'fin': 12, 'nota': 26}.get(m[0], paso + 9 if m[0] in 'mr' and m[1] == m[2] else paso)
    acum = 0
    for m in mensajes:
        if m[0] == 'corte' or (acum + alto(m) > por_hoja and m[0] in ('m', 'r', 'nota', 'loop', 'opt')):
            hojas.append(filas); filas = []; acum = 0
            if m[0] == 'corte': continue
        filas.append(m); acum += alto(m)
    if filas: hojas.append(filas)
    svgs, abiertos_prev = [], []
    for nh, filas in enumerate(hojas):
        y = 70
        cuerpo, pila = [], [dict(f) for f in abiertos_prev]
        for f in pila: f['y0'] = y - 8; f['cont'] = True
        if pila: y += 16
        for m in filas:
            if m[0] in ('loop', 'opt'):
                pila.append({'tipo': m[0], 'texto': m[1], 'a': m[2], 'b': m[3], 'y0': y - 4, 'cont': False, 'prof': len(pila)})
                y += 20
            elif m[0] == 'fin':
                f = pila.pop(); y += 4
                cuerpo.append(('frag', f, y)); y += 8
            elif m[0] == 'nota':
                x = X(m[1]) + 8
                cuerpo.append(('nota', x, y, m[2])); y += 26
            else:
                tipo, a, b, txt = m
                if a == b:
                    cuerpo.append(('self', X(a), y, txt)); y += paso + 9
                else:
                    cuerpo.append((tipo, X(a), X(b), y, txt)); y += paso
        for f in reversed(pila):
            cuerpo.append(('frag', f, y + 4, True))
        abiertos_prev = [dict(f) for f in pila]
        H = y + 24
        s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FUENTE}>"]
        for p in participantes:
            x = X(p[0])
            s.append(_icono(p[2], x, 13))
            s.append(f"<line x1='{x}' y1='47' x2='{x}' y2='{H - 6}' stroke='{GR}' stroke-dasharray='4 3'/>")
            if ':' in p[1] and not p[1].startswith(':'):
                ins, cl = p[1].split(':', 1)
                s.append(_t(x, 33, ins + ':', 8.8, 'middle', 'bold')); s.append(_t(x, 43, cl, 8.8, 'middle', 'bold'))
            elif len(p[1]) > 16:
                import re
                cortes = [m.start() for m in re.finditer('[A-Z]', p[1])]
                c = min(cortes, key=lambda i: abs(i - len(p[1]) / 2)) if cortes else len(p[1]) // 2
                s.append(_t(x, 33, p[1][:c], 8.8, 'middle', 'bold')); s.append(_t(x, 43, p[1][c:], 8.8, 'middle', 'bold'))
            else:
                s.append(_t(x, 43, p[1], 8.8, 'middle', 'bold'))
        for c in cuerpo:
            if c[0] == 'frag':
                f, y1 = c[1], c[2]
                x0 = X(f['a']) - 40 - 4 * f['prof']; x1 = X(f['b']) + 46 + 4 * f['prof']
                s.append(f"<rect x='{x0}' y='{f['y0']}' width='{x1 - x0}' height='{y1 - f['y0']}' fill='none' stroke='#475569' stroke-width='1'/>")
                if not f.get('cont'):
                    s.append(f"<path d='M{x0},{f['y0'] + 13} h28 l5,-5 v-8' fill='#e2e8f0' stroke='#475569'/>")
                    s.append(_t(x0 + 3, f['y0'] + 10, f['tipo'], 8.5, peso='bold'))
                    s.append(_t(x0 + 40, f['y0'] + 10, f'[{f["texto"]}]', 8.5, it=True, color='#334155'))
                else:
                    s.append(_t(x0 + 3, f['y0'] + 10, f'{f["tipo"]} (sigue)', 8, color='#64748b', it=True))
            elif c[0] == 'nota':
                _, x, y, txt = c
                w = 7 + 5.4 * len(txt)
                s.append(f"<path d='M{x},{y - 11} h{w - 7} l7,7 v15 h-{w} z' fill='#fef9c3' stroke='#a16207'/>")
                s.append(_t(x + 4, y + 3, txt, 8.5, color='#713f12'))
            elif c[0] == 'self':
                _, x, y, txt = c
                s.append(f"<polyline points='{x},{y} {x + 22},{y} {x + 22},{y + 11} {x + 6},{y + 11}' fill='none' stroke='{TX}' stroke-width='1.1'/>")
                s.append(f"<polygon points='{x},{y + 11} {x + 7},{y + 7.5} {x + 7},{y + 14.5}' fill='{TX}'/>")
                s.append(_t(x + 26, y + 4, txt, 8.6))
            else:
                tipo, x1, x2, y, txt = c
                s.append(_flecha(x1, y, x2, y, punta='llena' if tipo == 'm' else 'abierta', guiones=tipo == 'r', ancho=1.1))
                xm = (x1 + x2) / 2 if abs(x2 - x1) < 140 else (x1 + 6 if x2 > x1 else x1 - 6)
                anc = 'middle' if abs(x2 - x1) < 140 else ('start' if x2 > x1 else 'end')
                s.append(_t(xm, y - 3, txt, 8.6, anc))
        if nh < len(hojas) - 1:
            s.append(_t(W - 8, H - 6, 'sigue en la hoja siguiente →', 8.5, 'end', color='#64748b', it=True))
        s.append('</svg>')
        svgs.append(''.join(s))
    return svgs


def maquina(estados, transiciones, W, H, iniciales=(), finales=()):
    """estados: {nombre: (x, y)} (centro). Tamaño fijo de 120 x 34 salvo que el nombre sea largo.
    iniciales: [(x, y, estado_destino, texto, (tx, ty))]; finales: [(x, y)] (centros de los finales).
    transiciones: [(origen, destino, texto, (tx, ty), quiebres)] donde origen/destino es un estado o
    'F0', 'F1'… para el final número k; quiebres = lista de puntos intermedios; texto con '\\n' para cortar.
    Si origen == destino es una autotransición (lazo arriba, salvo que quiebres == 'abajo')."""
    def caja(n):
        x, y = estados[n]; w = max(110, 7.2 * len(n) + 20); return x, y, w / 2, 17
    def borde(n, hacia):
        if n.startswith('F') and n[1:].isdigit():
            x, y = finales[int(n[1:])]
            import math
            dx, dy = hacia[0] - x, hacia[1] - y; d = math.hypot(dx, dy) or 1
            return x + dx / d * 10, y + dy / d * 10
        x, y, hw, hh = caja(n)
        dx, dy = hacia[0] - x, hacia[1] - y
        if dx == 0 and dy == 0: return x, y
        f = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
        return x + dx * f, y + dy * f
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FUENTE}>"]
    def etiqueta(texto, pos):
        lineas = texto.split('\n')
        for i, l in enumerate(lineas):
            s.append(_t(pos[0], pos[1] + i * 11, l, 9, 'middle', color='#1e3a8a'))
    for (x, y, dest, texto, pos) in iniciales:
        s.append(f"<circle cx='{x}' cy='{y}' r='7' fill='{TX}'/>")
        bx, by = borde(dest, (x, y))
        s.append(_flecha(x, y, bx, by, punta='abierta'))
        etiqueta(texto, pos)
    for (x, y) in finales:
        s.append(f"<circle cx='{x}' cy='{y}' r='10' fill='white' stroke='{TX}' stroke-width='1.4'/><circle cx='{x}' cy='{y}' r='6' fill='{TX}'/>")
    for (a, b, texto, pos, quiebres) in transiciones:
        if a == b:
            x, y, hw, hh = caja(a)
            if quiebres == 'abajo':
                s.append(f"<path d='M{x - 14},{y + hh} C{x - 26},{y + hh + 30} {x + 26},{y + hh + 30} {x + 14},{y + hh + 1}' fill='none' stroke='{TX}' stroke-width='1.1'/>")
                s.append(_flecha(x + 18, y + hh + 9, x + 14, y + hh + 1, punta='abierta'))
            elif quiebres == 'izq':
                s.append(f"<path d='M{x - hw},{y - 8} C{x - hw - 32},{y - 14} {x - hw - 32},{y + 14} {x - hw - 1},{y + 8}' fill='none' stroke='{TX}' stroke-width='1.1'/>")
                s.append(_flecha(x - hw - 10, y + 10, x - hw - 1, y + 8, punta='abierta'))
            elif quiebres == 'derecha':
                s.append(f"<path d='M{x + hw},{y - 8} C{x + hw + 32},{y - 14} {x + hw + 32},{y + 14} {x + hw + 1},{y + 8}' fill='none' stroke='{TX}' stroke-width='1.1'/>")
                s.append(_flecha(x + hw + 10, y + 10, x + hw + 1, y + 8, punta='abierta'))
            else:
                s.append(f"<path d='M{x - 14},{y - hh} C{x - 26},{y - hh - 30} {x + 26},{y - hh - 30} {x + 14},{y - hh - 1}' fill='none' stroke='{TX}' stroke-width='1.1'/>")
                s.append(_flecha(x + 18, y - hh - 9, x + 14, y - hh - 1, punta='abierta'))
            etiqueta(texto, pos)
            continue
        if isinstance(quiebres, tuple) and quiebres and quiebres[0] in ('dx', 'dy'):
            xa, ya, hwa, hha = caja(a); xb, yb, hwb, hhb = caja(b); d = quiebres[1]
            sg = lambda v: 1 if v > 0 else -1
            if quiebres[0] == 'dx':
                p0, p1 = (xa + d, ya + hha * sg(yb - ya)), (xb + d, yb - hhb * sg(yb - ya))
            else:
                p0, p1 = (xa + hwa * sg(xb - xa), ya + d), (xb - hwb * sg(xb - xa), yb + d)
            s.append(_flecha(*p0, *p1, punta='abierta'))
            etiqueta(texto, pos)
            continue
        pts = list(quiebres or [])
        dest_c = estados[b] if b in estados else finales[int(b[1:])]
        orig_c = estados[a] if a in estados else finales[int(a[1:])]
        p0 = borde(a, pts[0] if pts else dest_c)
        p1 = borde(b, pts[-1] if pts else orig_c)
        cam = [p0] + pts + [p1]
        if len(cam) > 2:
            s.append("<polyline points='" + ' '.join(f'{px:.1f},{py:.1f}' for px, py in cam[:-1]) + f"' fill='none' stroke='{TX}' stroke-width='1.1'/>")
        s.append(_flecha(*cam[-2], *cam[-1], punta='abierta'))
        etiqueta(texto, pos)
    for n in estados:
        x, y, hw, hh = caja(n)
        s.append(f"<rect x='{x - hw}' y='{y - hh}' width='{2 * hw}' height='{2 * hh}' rx='10' fill='#fff7ed' stroke='{NAR}' stroke-width='1.4'/>")
        s.append(_t(x, y + 4, n, 10.5, 'middle', 'bold'))
    s.append('</svg>')
    return ''.join(s)


def clases(cajas, asociaciones, W, H):
    """cajas: {nombre: dict(x, y, w, est='entity'|'boundary'|'control', at=[...], met=[...])} (x, y = esquina sup. izq.).
    asociaciones: [(desde, hacia, rol_y_multiplicidad, tipo)] con tipo 'nav' (flecha), 'dep' (dependencia punteada),
    'comp' (rombo lleno en 'desde'), 'agr' (rombo vacío en 'desde'). Opcional 5º elemento: (dx, dy) para mover el rótulo."""
    alto = {}
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FUENTE}>"]
    def h(n):
        c = cajas[n]; return 34 + 11.5 * len(c.get('at', [])) + 11.5 * len(c.get('met', [])) + 10
    def centro(n):
        c = cajas[n]; return c['x'] + c['w'] / 2, c['y'] + h(n) / 2
    def borde(n, hacia):
        c = cajas[n]; x, y = centro(n); hw, hh = c['w'] / 2, h(n) / 2
        dx, dy = hacia[0] - x, hacia[1] - y
        f = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
        return x + dx * f, y + dy * f
    import math
    lineas, rotulos = [], []
    for a in asociaciones:
        d, hcia, rot, tipo = a[:4]
        mov = a[4] if len(a) > 4 else (0, 0)
        p0 = borde(d, centro(hcia)); p1 = borde(hcia, centro(d))
        if tipo == 'dep':
            lineas.append(_flecha(*p0, *p1, color='#475569', punta='abierta', guiones=True))
        else:
            lineas.append(_flecha(*p0, *p1, punta='abierta'))
            if tipo in ('comp', 'agr'):
                ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); c_, s_ = math.cos(ang), math.sin(ang)
                pts = [(p0[0], p0[1]), (p0[0] + 7 * c_ - 4 * s_, p0[1] + 7 * s_ + 4 * c_), (p0[0] + 14 * c_, p0[1] + 14 * s_), (p0[0] + 7 * c_ + 4 * s_, p0[1] + 7 * s_ - 4 * c_)]
                lineas.append("<polygon points='" + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f"' fill='{TX if tipo == 'comp' else 'white'}' stroke='{TX}'/>")
        if rot:
            # rótulo cerca de la punta (lado "hacia")
            fr0 = 0.5 if math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 160 else 0.3
            def lugar(fr, dy):
                return p1[0] + (p0[0] - p1[0]) * fr + mov[0], p1[1] + (p0[1] - p1[1]) * fr - 4 + mov[1] + dy
            def pisa(tx, ty):
                ax, ay, aw = tx - 2.6 * len(rot) - 2, ty - 9, 5.2 * len(rot) + 4
                return any(ax < c['x'] + c['w'] and ax + aw > c['x'] and ay < c['y'] + h(n) and ay + 12 > c['y'] for n, c in cajas.items())
            # si el rótulo cae sobre una caja, se prueba más adentro de la línea o un poco arriba/abajo
            cands = [(fr0, 0)] if len(a) > 4 else [(fr, dy) for dy in (0, -10, 12, -22, 24) for fr in (fr0, 0.4, 0.5, 0.6, 0.25, 0.7)]
            tx, ty = next((lugar(*c_) for c_ in cands if not pisa(*lugar(*c_))), lugar(fr0, 0))
            if pisa(tx, ty):
                import sys; print(f'aviso: el rótulo «{rot}» ({d} → {hcia}) pisa una caja', file=sys.stderr)
            rotulos.append(f"<rect x='{tx - 2.6 * len(rot) - 2}' y='{ty - 9}' width='{5.2 * len(rot) + 4}' height='12' fill='white' opacity='.9'/>")
            rotulos.append(_t(tx, ty, rot, 8.6, 'middle', color='#1e3a8a'))
    s += lineas
    for n, c in cajas.items():
        x, y, w = c['x'], c['y'], c['w']; hh = h(n)
        est = c.get('est', 'entity')
        fondo = {'boundary': '#ecfeff', 'control': '#f0fdf4', 'entity': '#fff7ed'}[est]
        borde_c = {'boundary': AZ, 'control': '#15803d', 'entity': NAR}[est]
        s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{hh}' fill='{fondo}' stroke='{borde_c}' stroke-width='1.2'/>")
        s.append(_t(x + w / 2, y + 11, f'«{est}»', 7.8, 'middle', color='#475569'))
        s.append(_t(x + w / 2, y + 24, n, 10, 'middle', 'bold'))
        yy = y + 30
        s.append(f"<line x1='{x}' y1='{yy}' x2='{x + w}' y2='{yy}' stroke='{borde_c}'/>")
        yy += 11
        for a in c.get('at', []):
            s.append(_t(x + 5, yy, a, 8.6)); yy += 11.5
        s.append(f"<line x1='{x}' y1='{yy - 6}' x2='{x + w}' y2='{yy - 6}' stroke='{borde_c}'/>")
        yy += 5
        for m in c.get('met', []):
            s.append(_t(x + 5, yy, m, 8.6)); yy += 11.5
    s += rotulos
    s.append('</svg>')
    return ''.join(s)
