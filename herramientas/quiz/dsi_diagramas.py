"""Dibujos UML en SVG para los PDF de Diseño de Sistemas (DSI).

- secuencia(): diagrama de secuencia con actor, pantalla («boundary»), gestor («control») y entidades,
  con mensajes, autollamadas, fragmentos loop / opt y notas. Si es largo se corta en varias hojas.
- maquina(): máquina de estados con estados en posiciones fijas y transiciones (con quiebres).
- clases(): diagrama de clases de análisis con estereotipos, atributos, métodos y asociaciones.
- casos_de_uso(): vista de funcionalidad (actores principales y secundarios, casos de uso, generalización, extend e include).
- componentes(): vista de diseño (capas, subsistemas, microservicios, gateways, componentes, interfaces y bases de datos) y
  vista de despliegue (nodos 3D con lo que se instala en cada uno); el mismo dibujador sirve para las dos.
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
    if tipo == 'objeto':                       # un objeto sin estereotipo (adaptador, servicio externo, observador…)
        return f"<rect x='{cx - 12}' y='{cy - 9}' width='24' height='18' rx='2' fill='#f1f5f9' stroke='#475569' stroke-width='1.2'/>"
    base = f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{AZC}' stroke='{AZ}' stroke-width='1.3'/>"
    if tipo == 'boundary':
        return base + f"<line x1='{cx - r - 6}' y1='{cy - 9}' x2='{cx - r - 6}' y2='{cy + 9}' stroke='{AZ}' stroke-width='1.3'/><line x1='{cx - r - 6}' y1='{cy}' x2='{cx - r}' y2='{cy}' stroke='{AZ}' stroke-width='1.3'/>"
    if tipo == 'control':
        return base + f"<polyline points='{cx + 1},{cy - r - 4} {cx + 5},{cy - r} {cx + 1},{cy - r + 4}' fill='none' stroke='{AZ}' stroke-width='1.3'/>"
    return base.replace(AZC, '#ffedd5').replace(AZ, NAR) + f"<line x1='{cx - r}' y1='{cy + r + 1}' x2='{cx + r}' y2='{cy + r + 1}' stroke='{NAR}' stroke-width='1.3'/>"


def secuencia(participantes, mensajes, ancho_col=104, paso=19, por_hoja=600, titulo=''):
    """participantes: lista de (id, rótulo, tipo) con tipo en actor/boundary/control/entity/objeto (objeto = sin estereotipo).
    mensajes: lista de tuplas:
      ('m', desde, hasta, texto)      mensaje (si desde == hasta, autollamada)
      ('r', desde, hasta, texto)      respuesta (línea punteada)
      ('loop'|'opt', texto, desde, hasta)  abre un fragmento que cubre de la columna desde a la columna hasta
      ('fin',)                        cierra el último fragmento
      ('nota', columna, texto)        nota al costado de una línea de vida
      ('corte',)                      fuerza una hoja nueva
    por_hoja: alto máximo (en px del dibujo) de los mensajes de cada hoja; None = todo en una sola hoja (larga).
    Devuelve una lista de SVG (uno por hoja)."""
    col = {p[0]: i for i, p in enumerate(participantes)}
    por_hoja = por_hoja or float('inf')
    X = lambda c: 60 + col[c] * ancho_col
    W = 60 + (len(participantes) - 1) * ancho_col + 70
    ult = participantes[-1][0]                    # lugar para el texto de las autollamadas de la última columna
    W += max([0] + [int(5.2 * len(m[3])) - 40 for m in mensajes if m[0] in 'mr' and m[1] == m[2] == ult])
    def derecha(m):                               # hasta dónde llega a la derecha cada mensaje o recuadro (para que no se corte)
        if m[0] in ('m', 'r'):
            return X(m[1]) + 24 + 5.2 * len(m[3]) if m[1] == m[2] else min(X(m[1]), X(m[2])) + 10 + 5.2 * len(m[3])
        if m[0] in ('loop', 'opt'):
            return max(X(m[2]) + 50 + 5.0 * len(m[1]), X(m[3]) + 34)
        return 0
    W = max(W, int(max([0] + [derecha(m) for m in mensajes])) + 12)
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
    """cajas: {nombre: dict(x, y, w, est='entity'|'boundary'|'control'|'interface'|'clase', at=[...], met=[...])} (x, y = esquina sup. izq.;
    'clase' es una clase común, sin estereotipo).
    asociaciones: [(desde, hacia, rol_y_multiplicidad, tipo)] con tipo 'nav' (flecha), 'dep' (dependencia punteada),
    'comp' (rombo lleno en 'desde'), 'agr' (rombo vacío en 'desde'), 'gen' (herencia: triángulo vacío en 'hacia', la superclase),
    'real' (realización: punteada con triángulo vacío en 'hacia', la interfaz).
    Opcional 5º elemento: (dx, dy) para mover el rótulo (o None); 6º: lista de puntos (x, y) por donde pasa la línea, para que no
    cruce otras cajas (la punta va en el último tramo). Si hay dos asociaciones entre las mismas clases, van en paralelo.
    Una caja con abst=True es abstracta (nombre en cursiva, «abstract»)."""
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
    # si hay varias asociaciones entre las mismas dos clases (p. ej. origen y destino), las líneas van separadas, en paralelo
    total, vista = {}, {}
    for a in asociaciones:
        total[frozenset(a[:2])] = total.get(frozenset(a[:2]), 0) + 1
    for a in asociaciones:
        d, hcia, rot, tipo = a[:4]
        mov = (a[4] if len(a) > 4 else None) or (0, 0)
        via = list(a[5]) if len(a) > 5 and a[5] else []      # puntos de quiebre, para que la línea no pase por encima de otra caja
        p0 = borde(d, via[0] if via else centro(hcia)); p1 = borde(hcia, via[-1] if via else centro(d))
        par = frozenset((d, hcia)); k = vista.get(par, 0); vista[par] = k + 1
        diamante_hacia = via[0] if via else None
        if via:                                                 # los tramos hasta el último quiebre, sin punta
            g = " stroke-dasharray='5,3'" if tipo in ('dep', 'real') else ''
            col = '#475569' if tipo == 'dep' else TX
            for (xa, ya), (xb, yb) in zip([p0] + via[:-1], via):
                lineas.append(f"<line x1='{xa:.1f}' y1='{ya:.1f}' x2='{xb:.1f}' y2='{yb:.1f}' stroke='{col}' stroke-width='1.1'{g}/>")
            if tipo in ('comp', 'agr'):
                p_diam = p0
            p0 = via[-1]
        elif total[par] > 1:
            off = (k - (total[par] - 1) / 2) * 16
            L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1
            nx, ny = -(p1[1] - p0[1]) / L * off, (p1[0] - p0[0]) / L * off
            if tuple(sorted((d, hcia))) != (d, hcia):      # el mismo lado para las dos, vayan en el sentido que vayan
                nx, ny = -nx, -ny
            p0, p1 = (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny)
        if tipo == 'dep':
            lineas.append(_flecha(*p0, *p1, color='#475569', punta='abierta', guiones=True))
        elif tipo == 'gen':
            lineas.append(_punta(*p0, *p1, 'triangulo'))
        elif tipo == 'real':                                   # realización de una interfaz: punteada con triángulo vacío
            lineas.append(_punta(*p0, *p1, 'triangulo', guiones=True))
        else:
            lineas.append(_flecha(*p0, *p1, punta='abierta'))
            if tipo in ('comp', 'agr'):
                q0, q1 = (p_diam, diamante_hacia) if via else (p0, p1)
                ang = math.atan2(q1[1] - q0[1], q1[0] - q0[0]); c_, s_ = math.cos(ang), math.sin(ang)
                pts = [(q0[0], q0[1]), (q0[0] + 7 * c_ - 4 * s_, q0[1] + 7 * s_ + 4 * c_), (q0[0] + 14 * c_, q0[1] + 14 * s_), (q0[0] + 7 * c_ + 4 * s_, q0[1] + 7 * s_ - 4 * c_)]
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
            cands = [(fr0, 0)] if len(a) > 4 and a[4] else [(fr, dy) for dy in (0, -10, 12, -22, 24) for fr in (fr0, 0.4, 0.5, 0.6, 0.25, 0.7)]
            tx, ty = next((lugar(*c_) for c_ in cands if not pisa(*lugar(*c_))), lugar(fr0, 0))
            if pisa(tx, ty):
                import sys; print(f'aviso: el rótulo «{rot}» ({d} → {hcia}) pisa una caja', file=sys.stderr)
            rotulos.append(f"<rect x='{tx - 2.6 * len(rot) - 2}' y='{ty - 9}' width='{5.2 * len(rot) + 4}' height='12' fill='white' opacity='.9'/>")
            rotulos.append(_t(tx, ty, rot, 8.6, 'middle', color='#1e3a8a'))
    s += lineas
    for n, c in cajas.items():
        x, y, w = c['x'], c['y'], c['w']; hh = h(n)
        est = c.get('est', 'entity')
        fondo = {'boundary': '#ecfeff', 'control': '#f0fdf4', 'entity': '#fff7ed', 'interface': '#f5f3ff', 'clase': '#f8fafc'}[est]
        borde_c = {'boundary': AZ, 'control': '#15803d', 'entity': NAR, 'interface': '#6d28d9', 'clase': '#475569'}[est]
        s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{hh}' fill='{fondo}' stroke='{borde_c}' stroke-width='1.2'/>")
        s.append(_t(x + w / 2, y + 11, '«abstract»' if c.get('abst') else ('' if est == 'clase' else f'«{est}»'), 7.8, 'middle', color='#475569'))
        s.append(_t(x + w / 2, y + 24, n, 10, 'middle', 'bold', it=bool(c.get('abst'))))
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



# ───────────────────────── Vistas arquitectónicas (2º parcial) ─────────────────────────
import math as _m

ANCHO_LETRA = 0.58   # ancho aproximado de una letra, en tamaños de fuente


def _lineas(x, y, texto, tam, ancla='middle', peso='normal', color=TX):
    """Texto de varias líneas centrado verticalmente en y."""
    ls = texto.split('\n'); lh = tam * 1.22
    y0 = y - (len(ls) - 1) * lh / 2 + tam * 0.35
    return ''.join(_t(x, y0 + i * lh, l, tam, ancla, peso, color) for i, l in enumerate(ls))


def _punta(x1, y1, x2, y2, tipo, color=TX, guiones=False):
    """Línea de (x1, y1) a (x2, y2) con punta 'abierta', 'triangulo' (generalización; con guiones=True, realización) o ninguna."""
    ang = _m.atan2(y2 - y1, x2 - x1); c, s_ = _m.cos(ang), _m.sin(ang)
    if tipo == 'triangulo':
        L, A = 12, 7
        bx, by = x2 - L * c, y2 - L * s_
        g = " stroke-dasharray='5,3'" if guiones else ''
        return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{bx:.1f}' y2='{by:.1f}' stroke='{color}' stroke-width='1.1'{g}/>"
                f"<polygon points='{x2:.1f},{y2:.1f} {bx - A * s_:.1f},{by + A * c:.1f} {bx + A * s_:.1f},{by - A * c:.1f}' fill='white' stroke='{color}' stroke-width='1.1'/>")
    return _flecha(x1, y1, x2, y2, color=color, ancho=1.1, punta=tipo)


def casos_de_uso(actores, casos, relaciones, W, H):
    """Vista de funcionalidad.
    actores: {id: (x, y, 'Nombre\\npartido'[, True si es actor secundario (sistema externo)])} — (x, y) es el centro del muñeco.
    casos: {id: (x, y, 'N. Nombre\\npartido'[, ancho])}.
    relaciones: (desde, hacia, tipo) con tipo 'a' (asociación navegable), 'g' (generalización), 'e' («extend») o 'i' («include»)."""
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FUENTE}>"]
    geo = {}
    for k, (x, y, txt, *r) in casos.items():
        w = r[0] if r else 150; n = txt.count('\n') + 1
        geo[k] = ('e', x, y, w / 2, max(20, 7 * n + 11))
    for k, (x, y, txt, *r) in actores.items():
        geo[k] = ('r', x, y - 4, 16, 24)

    def borde(k, hacia):
        t, x, y, a, b = geo[k]
        dx, dy = hacia[0] - x, hacia[1] - y; d = _m.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d
        if t == 'e':
            f = 1 / _m.sqrt((ux / a) ** 2 + (uy / b) ** 2)
        else:
            f = min(a / abs(ux) if ux else 1e9, b / abs(uy) if uy else 1e9)
        return x + ux * f, y + uy * f

    for d, h, tipo in relaciones:
        p0 = borde(d, geo[h][1:3]); p1 = borde(h, geo[d][1:3])
        if tipo == 'a':
            s.append(_punta(*p0, *p1, 'abierta', '#334155'))
        elif tipo == 'g':
            s.append(_punta(*p0, *p1, 'triangulo', '#334155'))
        else:
            s.append(_flecha(*p0, *p1, color='#475569', ancho=1, punta='abierta', guiones=True))
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            et = '«extend»' if tipo == 'e' else '«include»'
            s.append(f"<rect x='{mx - 26}' y='{my - 9}' width='52' height='12' fill='white'/>" + _t(mx, my, et, 8, 'middle', color='#475569'))
    for k, (x, y, txt, *r) in casos.items():
        _, _, _, a, b = geo[k]
        s.append(f"<ellipse cx='{x}' cy='{y}' rx='{a}' ry='{b}' fill='#dbeafe' stroke='#2563eb' stroke-width='1.1'/>")
        s.append(_lineas(x, y, txt, 9, 'middle', 'bold', '#0f172a'))
    for k, (x, y, txt, *r) in actores.items():
        sec = bool(r and r[0])
        c, f = ('#7e22ce', '#c084fc') if sec else ('#92400e', '#fde68a')
        s.append(f"<circle cx='{x}' cy='{y - 21}' r='6.5' fill='{f}' stroke='{c}' stroke-width='1.2'/>"
                 f"<line x1='{x}' y1='{y - 14.5}' x2='{x}' y2='{y + 4}' stroke='{c}' stroke-width='1.3'/>"
                 f"<line x1='{x - 11}' y1='{y - 8}' x2='{x + 11}' y2='{y - 8}' stroke='{c}' stroke-width='1.3'/>"
                 f"<polyline points='{x - 9},{y + 18} {x},{y + 4} {x + 9},{y + 18}' fill='none' stroke='{c}' stroke-width='1.3'/>")
        n = txt.count('\n') + 1
        # con un borde blanco, para que se lea aunque una línea pase por abajo
        s.append("<g style='paint-order:stroke;stroke:white;stroke-width:3px;stroke-linejoin:round'>"
                 + _lineas(x, y + 27 + (n - 1) * 5.5, txt, 9, 'middle', 'bold', '#334155') + '</g>')
    s.append('</svg>')
    return ''.join(s)


# Colores de los componentes, como en los casos de la cátedra
COLORES = {'pres': ('#a5f3fc', '#0e7490'), 'ent': ('#ffe4e6', '#be123c'), 'per': ('#fef9c3', '#a16207'),
           'int': ('#fed7aa', '#c2410c'), 'gw': ('#bbf7d0', '#15803d'), 'exe': ('#e2e8f0', '#475569'), 'ext': ('#ddd6fe', '#6d28d9')}


def _color_item(nombre):
    n = nombre.lower()
    if n.startswith('pres') or n.endswith('ui') or 'pantalla' in n: return 'pres'
    if n.startswith('persist'): return 'per'
    if n.endswith('gateway'): return 'gw'
    if n.startswith(('interfaz', 'api', 'integracion', 'adaptador', 'libreria', 'librería', 'servicioint')): return 'int'
    if n.startswith(('«executable»', 'navegador', 'explorador', 'servidorweb', '«artifact»')): return 'exe'
    return 'ent'


def _icono_comp(x, y, color):
    """El símbolo de componente de UML 2 (rectángulo con dos solapas), con la esquina superior derecha en (x, y)."""
    return (f"<rect x='{x - 11}' y='{y}' width='9' height='11' fill='white' stroke='{color}' stroke-width='.9'/>"
            f"<rect x='{x - 13}' y='{y + 2}' width='5' height='2.6' fill='white' stroke='{color}' stroke-width='.8'/>"
            f"<rect x='{x - 13}' y='{y + 6.4}' width='5' height='2.6' fill='white' stroke='{color}' stroke-width='.8'/>")


def _cilindro(x, y, w, h, texto, color=('#fff7ed', '#9a3412')):
    f, c = color; ry = 5
    return (f"<path d='M{x},{y + ry} L{x},{y + h - ry} A{w / 2},{ry} 0 0 0 {x + w},{y + h - ry} L{x + w},{y + ry}' fill='{f}' stroke='{c}' stroke-width='1.1'/>"
            f"<ellipse cx='{x + w / 2}' cy='{y + ry}' rx='{w / 2}' ry='{ry}' fill='{f}' stroke='{c}' stroke-width='1.1'/>"
            + _lineas(x + w / 2, y + h / 2 + 3, texto, 8, 'middle', 'normal', '#7c2d12'))


def componentes(elementos, W, H, conexiones=(), interfaces=()):
    """Vista de diseño o de despliegue.
    elementos: lista de dict(id, tipo, x, y, w[, h], titulo[, est], items=[...], cols=1, bd='BD X').
      tipo: 'capa' (franja punteada con el nombre de la capa), 'sub' («subsistema»), 'ms' («microservicio», con su base de
      datos a la derecha si trae bd), 'comp' (un componente suelto), 'gw' (API gateway), 'bd' (cilindro), 'grupo' (recuadro
      con título, por ejemplo Externos) o 'nodo' (nodo de despliegue en 3D; est = «device» o «server»).
      items: componentes de adentro, en cols columnas; el color sale del nombre (Pres… celeste, Persistencia… amarillo,
      Interfaz… / API… naranja, …Gateway verde, entidades rosa) o se da con (nombre, 'pres'|'ent'|'per'|'int'|'gw'|'exe'|'ext').
    interfaces: (id, lado, fraccion, nombre) → interfaz provista (círculo) sobre el borde 'arriba', 'abajo', 'izq' o 'der'.
    conexiones: (desde, hacia, tipo, etiqueta) con tipo 'dep' (punteada con flecha), 'nav' (flecha), 'linea' (sin flecha);
      desde y hacia son ids de elementos, 'id/Item' para un componente de adentro o 'i:Nombre' para una interfaz."""
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FUENTE}>"]
    cajas, encima = {}, []
    IH, GAP, PAD = 21, 5, 7

    def alto(e):
        if e.get('h'): return e['h']
        n = len(e.get('items', [])); cols = e.get('cols', 1); filas = -(-n // cols) if n else 0
        cab = {'capa': 22, 'grupo': 22, 'nodo': 40, 'comp': 0, 'gw': 0, 'bd': 0}.get(e['tipo'], 32)
        if e['tipo'] in ('comp', 'gw'): return 30
        if e['tipo'] == 'bd': return 40
        return cab + filas * (IH + GAP) + PAD

    for e in elementos:
        x, y, w, t = e['x'], e['y'], e['w'], e['tipo']; h = alto(e)
        wbd = 58 if e.get('bd') else 0
        cajas[e['id']] = (x, y, w - wbd, h)
        tit = e.get('titulo', e['id'])
        if t == 'capa':
            s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='4' fill='#f8fafc' stroke='#94a3b8' stroke-dasharray='6 3'/>")
            s.append(_t(x + 8, y + 14, tit, 9.5, 'start', 'bold', '#475569'))
        elif t == 'grupo':
            s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='white' stroke='#64748b'/>" + _t(x + w / 2, y + 15, tit, 9.5, 'middle', 'bold', '#334155'))
        elif t == 'nodo':
            d = 9
            s.append(f"<polygon points='{x},{y + d} {x + d},{y} {x + w},{y} {x + w - d},{y + d}' fill='#e2e8f0' stroke='#475569'/>"
                     f"<polygon points='{x + w - d},{y + d} {x + w},{y} {x + w},{y + h - d} {x + w - d},{y + h}' fill='#cbd5e1' stroke='#475569'/>"
                     f"<rect x='{x}' y='{y + d}' width='{w - d}' height='{h - d}' fill='{e.get('fondo', '#f8fafc')}' stroke='#475569'/>")
            s.append(_t(x + (w - d) / 2, y + d + 12, e.get('est', '«device»'), 7.6, 'middle', 'normal', '#64748b'))
            s.append(_t(x + (w - d) / 2, y + d + 24, tit, 9.2, 'middle', 'bold', '#0f172a'))
            cajas[e['id']] = (x, y, w, h)
        elif t in ('comp', 'gw'):
            f, c = COLORES['gw' if t == 'gw' else e.get('color', _color_item(tit))]
            s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{f}' stroke='{c}' stroke-width='1.2'/>" + _icono_comp(x + w - 3, y + 3, c))
            if e.get('est'):
                s.append(_t(x + (w - 14) / 2, y + 12, e['est'], 7.4, 'middle', 'normal', '#475569') + _t(x + (w - 14) / 2, y + 23, tit, 8.8, 'middle', 'bold'))
            else:
                s.append(_lineas(x + (w - 14) / 2, y + h / 2, tit, 8.8, 'middle', 'bold'))
        elif t == 'bd':
            s.append(_cilindro(x, y, w, h, tit))
        else:  # 'sub' y 'ms'
            fondo = '#fff1f2' if t == 'ms' else '#f8fafc'
            borde_c = '#be123c' if t == 'ms' else '#64748b'
            ww = w - wbd
            s.append(f"<rect x='{x}' y='{y}' width='{ww}' height='{h}' fill='{e.get('fondo', fondo)}' stroke='{borde_c}' stroke-width='1.1'/>" + _icono_comp(x + ww - 3, y + 3, borde_c))
            s.append(_t(x + (ww - 12) / 2, y + 12, e.get('est', '«microservicio»' if t == 'ms' else '«subsistema»'), 7.6, 'middle', 'normal', '#64748b'))
            s.append(_t(x + (ww - 12) / 2, y + 24, tit, 9.2, 'middle', 'bold'))
            if e.get('bd'):
                encima.append(_cilindro(x + ww + 6, y + max(0, h / 2 - 22), 50, 44, e['bd']))
                s.append(f"<line x1='{x + ww}' y1='{y + h / 2}' x2='{x + ww + 6}' y2='{y + h / 2}' stroke='#9a3412'/>")
        # componentes de adentro
        its = e.get('items', [])
        if its:
            cols = e.get('cols', 1); x0 = x + PAD; ww = (cajas[e['id']][2] if t != 'nodo' else w - 9) - 2 * PAD
            y0 = y + {'capa': 22, 'grupo': 22, 'nodo': 40}.get(t, 32)
            iw = (ww - (cols - 1) * GAP) / cols
            for k, it in enumerate(its):
                nom, col = (it if isinstance(it, tuple) else (it, _color_item(it)))
                ix, iy = x0 + (k % cols) * (iw + GAP), y0 + (k // cols) * (IH + GAP)
                f, c = COLORES[col]
                s.append(f"<rect x='{ix:.1f}' y='{iy:.1f}' width='{iw:.1f}' height='{IH}' fill='{f}' stroke='{c}' stroke-width='.9'/>" + _icono_comp(ix + iw - 2, iy + 2, c))
                tam = min(8.2, (iw - 16) / (ANCHO_LETRA * max(len(l) for l in nom.split('\n'))))
                s.append(_lineas(ix + (iw - 13) / 2, iy + IH / 2, nom, max(6.2, tam), 'middle', 'bold'))
                cajas[e['id'] + '/' + nom] = (ix, iy, iw, IH)
    s += encima
    # interfaces provistas (el nombre se escribe al final, del lado del que no llegan flechas)
    rotulos = []
    for (k, lado, fr, nom) in interfaces:
        x, y, w, h = cajas[k]
        if lado in ('arriba', 'abajo'):
            px = x + w * fr; py = y if lado == 'arriba' else y + h; cx, cy = px, py + (-16 if lado == 'arriba' else 16)
            tx, ty, an = cx + 8, cy + (-3 if lado == 'arriba' else 9), 'start'
        else:
            py = y + h * fr; px = x if lado == 'izq' else x + w; cx, cy = px + (-16 if lado == 'izq' else 16), py
            tx, ty, an = cx + (-8 if lado == 'izq' else 8), cy - 7, 'end' if lado == 'izq' else 'start'
        s.append(f"<line x1='{px:.1f}' y1='{py:.1f}' x2='{cx:.1f}' y2='{cy:.1f}' stroke='#334155'/><circle cx='{cx:.1f}' cy='{cy:.1f}' r='5' fill='white' stroke='#334155' stroke-width='1.1'/>")
        rotulos.append((nom, lado, cx, tx, ty, an))
        cajas['i:' + nom] = (cx - 5, cy - 5, 10, 10)

    def centro(k):
        x, y, w, h = cajas[k]; return x + w / 2, y + h / 2

    def borde(k, hacia):
        x, y, w, h = cajas[k]; cx, cy = x + w / 2, y + h / 2
        dx, dy = hacia[0] - cx, hacia[1] - cy
        if k.startswith('i:'):
            d = _m.hypot(dx, dy) or 1; return cx + dx / d * 5, cy + dy / d * 5
        f = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
        return cx + dx * f, cy + dy * f

    lin = []
    for c in conexiones:
        d, hh, tipo = c[:3]; et = c[3] if len(c) > 3 else ''
        p0 = borde(d, centro(hh)); p1 = borde(hh, centro(d))
        if not d.startswith('i:') and not hh.startswith('i:'):
            # cajas una al lado de la otra: de borde a borde por el medio, así la línea no pasa por encima de las cajas apiladas
            (ax, ay, aw, ah), (bx, by, bw, bh) = cajas[d], cajas[hh]
            if ax + aw <= bx: p0, p1 = (ax + aw, ay + ah / 2), (bx, by + bh / 2)
            elif bx + bw <= ax: p0, p1 = (ax, ay + ah / 2), (bx + bw, by + bh / 2)
        if tipo == 'dep':
            lin.append(_flecha(*p0, *p1, color='#475569', ancho=1, punta='abierta', guiones=True))
        elif tipo == 'nav':
            lin.append(_flecha(*p0, *p1, color='#334155', ancho=1.1, punta='abierta'))
        else:
            lin.append(f"<line x1='{p0[0]:.1f}' y1='{p0[1]:.1f}' x2='{p1[0]:.1f}' y2='{p1[1]:.1f}' stroke='#475569' stroke-width='1.1'/>")
        if et:
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2; ancho = ANCHO_LETRA * 7.6 * len(et) + 6
            lin.append(f"<rect x='{mx - ancho / 2:.1f}' y='{my - 9:.1f}' width='{ancho:.1f}' height='12' fill='white' opacity='.92'/>" + _t(mx, my, et, 7.6, 'middle', 'normal', '#1e3a8a'))
    s += lin   # arriba de todo: van de borde a borde, así que no tapan el texto de las cajas que unen
    for nom, lado, cx, tx, ty, an in rotulos:
        if lado in ('arriba', 'abajo'):
            xs = [centro(c[0])[0] for c in conexiones if c[1] == 'i:' + nom and c[0] in cajas]
            if xs and sum(xs) / len(xs) > cx + 2:   # las flechas llegan desde la derecha: el nombre va a la izquierda
                tx, an = cx - 8, 'end'
        s.append("<g style='paint-order:stroke;stroke:white;stroke-width:3px;stroke-linejoin:round'>" + _t(tx, ty, nom, 7.6, an, 'normal', '#1e3a8a') + '</g>')
    s.append('</svg>')
    return ''.join(s)
