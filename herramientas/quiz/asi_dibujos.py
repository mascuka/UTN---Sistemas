"""Dibujos de Análisis de Sistemas (ASI) en SVG, hechos «a mano» (birome azul, letra Caveat) para el desarrollo de los
parciales en papel, o «impresos» (gris, letra de imprenta) para las figuras que da la cátedra en la hoja.

    D = Dibujo(ancho, alto)              # mano=False: impreso
    D.mapa(...), D.bpmn(...), D.casos_de_uso(...), D.clases(...), D.prototipo(...)
    D.svg()                               # el <svg> listo para meter en el HTML

Todas las posiciones son explícitas (x, y del centro de cada cosa): el diagrama queda como lo armaría una persona,
sin que un algoritmo de distribución lo desordene. Las líneas tiemblan un poco (curvas con un punto de control corrido
unas décimas, siempre el mismo para el mismo dibujo) para que se vean hechas con birome.
"""
import math
from html import escape as _e

AZUL = '#1d4ed8'
GRIS = '#333'


class Dibujo:
    TAM = {'tarea': (88, 42), 'gw': (30, 30), 'gwp': (30, 30), 'ini': (24, 24), 'ini_msg': (24, 24), 'fin': (24, 24), 'fin_x': (24, 24),
           'doc': (20, 26), 'db': (26, 24), 'reloj': (24, 24), 'msg': (24, 24)}

    def __init__(self, ancho, alto, mano=True, escala=1.0):
        self.W, self.H, self.mano, self.esc = ancho, alto, mano, escala
        self.col = AZUL if mano else GRIS
        self.el = []
        self._s = 7

    # ───────────── azar repetible ─────────────
    def _r(self, a=1.0):
        self._s = (self._s * 1103515245 + 12345) % 2 ** 31
        return (self._s / 2 ** 31 * 2 - 1) * a

    # ───────────── trazos básicos ─────────────
    def _p(self, x, y): return f'{x:.1f},{y:.1f}'

    def linea(self, x1, y1, x2, y2, ancho=1.25, guiones=False, color=None):
        col = color or self.col
        L = math.hypot(x2 - x1, y2 - y1) or 1
        j = self._r(.9) * min(1, L / 50) if self.mano else 0
        cx, cy = (x1 + x2) / 2 - (y2 - y1) / L * j, (y1 + y2) / 2 + (x2 - x1) / L * j
        d = ' stroke-dasharray="5 3.5"' if guiones else ''
        self.el.append(f'<path d="M{self._p(x1, y1)} Q{self._p(cx, cy)} {self._p(x2, y2)}" fill="none" stroke="{col}" stroke-width="{ancho}" stroke-linecap="round"{d}/>')

    def poli(self, pts, ancho=1.25, guiones=False, color=None):
        for a, b in zip(pts, pts[1:]):
            self.linea(*a, *b, ancho=ancho, guiones=guiones, color=color)

    def punta(self, x1, y1, x2, y2, tipo='llena', color=None, tam=8):
        """punta de flecha en (x2, y2) mirando desde (x1, y1). tipo: llena, abierta, triangulo (generalización), rombo, rombo_lleno"""
        col = color or self.col
        a = math.atan2(y2 - y1, x2 - x1)
        ux, uy, px, py = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
        if tipo in ('rombo', 'rombo_lleno'):
            L, A = 15, 5.5
            p = [(x2, y2), (x2 - ux * L / 2 + px * A, y2 - uy * L / 2 + py * A), (x2 - ux * L, y2 - uy * L), (x2 - ux * L / 2 - px * A, y2 - uy * L / 2 - py * A)]
            f = col if tipo == 'rombo_lleno' else '#fff'
            self.el.append(f'<polygon points="{" ".join(self._p(*q) for q in p)}" fill="{f}" stroke="{col}" stroke-width="1.15"/>')
            return
        L, A = (tam, tam * .5) if tipo != 'triangulo' else (12, 7)
        b1 = (x2 - ux * L + px * A, y2 - uy * L + py * A); b2 = (x2 - ux * L - px * A, y2 - uy * L - py * A)
        if tipo == 'llena':
            self.el.append(f'<polygon points="{self._p(x2, y2)} {self._p(*b1)} {self._p(*b2)}" fill="{col}" stroke="{col}" stroke-width=".8"/>')
        elif tipo == 'triangulo':
            self.el.append(f'<polygon points="{self._p(x2, y2)} {self._p(*b1)} {self._p(*b2)}" fill="#fff" stroke="{col}" stroke-width="1.15"/>')
        else:
            self.el.append(f'<path d="M{self._p(*b1)} L{self._p(x2, y2)} L{self._p(*b2)}" fill="none" stroke="{col}" stroke-width="1.2" stroke-linecap="round"/>')

    def flecha(self, pts, tipo='llena', guiones=False, ancho=1.25, color=None):
        self.poli(pts, ancho=ancho, guiones=guiones, color=color)
        self.punta(*pts[-2], *pts[-1], tipo, color=color)

    def caja(self, x, y, w, h, redondeo=0, ancho=1.25, relleno='none', color=None, guiones=False):
        """rectángulo con la esquina de arriba a la izquierda en (x, y)"""
        col = color or self.col
        if redondeo or not self.mano:
            j = (lambda: self._r(.7)) if self.mano else (lambda: 0)
            d = ' stroke-dasharray="5 3.5"' if guiones else ''
            self.el.append(f'<rect x="{x + j():.1f}" y="{y + j():.1f}" width="{w:.1f}" height="{h:.1f}" rx="{redondeo}" fill="{relleno}" stroke="{col}" stroke-width="{ancho}"{d}/>')
            return
        if relleno != 'none':
            self.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{relleno}" stroke="none"/>')
        o = 1.6                                              # las líneas se pasan un poquito en las esquinas
        self.linea(x - o, y, x + w + o * .5, y, ancho, guiones, col); self.linea(x + w, y - o * .5, x + w, y + h + o, ancho, guiones, col)
        self.linea(x + w + o * .3, y + h, x - o * .6, y + h, ancho, guiones, col); self.linea(x, y + h + o * .4, x, y - o, ancho, guiones, col)

    def elipse(self, cx, cy, rx, ry, ancho=1.25, relleno='none', color=None):
        col = color or self.col
        if not self.mano:
            self.el.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{relleno}" stroke="{col}" stroke-width="{ancho}"/>')
            return
        pts = []
        a0 = self._r(3.14)
        for k in range(0, 41):                               # una vuelta y un poquito: el trazo se cierra encimado
            t = a0 + k / 36 * 2 * math.pi
            f = 1 + .025 * math.sin(3 * t + a0)
            pts.append((cx + rx * f * math.cos(t), cy + ry * f * math.sin(t)))
        d = 'M' + ' L'.join(self._p(*p) for p in pts)
        self.el.append(f'<path d="{d}" fill="{relleno}" stroke="{col}" stroke-width="{ancho}" stroke-linejoin="round"/>')

    def circulo(self, cx, cy, r, ancho=1.25, relleno='none', color=None):
        self.elipse(cx, cy, r, r, ancho, relleno, color)

    def poligono(self, pts, ancho=1.25, relleno='none', color=None):
        col = color or self.col
        if relleno != 'none':
            self.el.append(f'<polygon points="{" ".join(self._p(*p) for p in pts)}" fill="{relleno}" stroke="none"/>')
        self.poli(list(pts) + [pts[0]], ancho, color=col)

    # ───────────── texto ─────────────
    def _ancho_letra(self, tam): return tam * (.43 if self.mano else .52)

    def partir(self, t, tam, ancho):
        """parte el texto en renglones que entren en «ancho» (también respeta los \\n)"""
        if ancho is None: return t.split('\n')
        n = max(4, int(ancho / self._ancho_letra(tam)))
        out = []
        for par in t.split('\n'):
            r = ''
            for w in par.split(' '):
                if r and len(r) + 1 + len(w) > n:
                    out.append(r); r = w
                else:
                    r = (r + ' ' + w).strip()
            out.append(r)
        return out

    def texto(self, x, y, t, tam=None, ancla='middle', ancho=None, peso=None, color=None, italica=False, centro_v=True, interl=None):
        """texto (Caveat azul si es a mano). (x, y): centro del bloque si centro_v, si no la línea de base del primero"""
        tam = tam or (14 if self.mano else 9.5)
        col = color or self.col
        rs = self.partir(t, tam, ancho)
        il = interl or tam * (1.02 if self.mano else 1.18)
        y0 = y - (len(rs) - 1) * il / 2 + tam * .34 if centro_v else y
        fam = "font-family:Mano" if self.mano else "font-family:'Liberation Sans',Arial,sans-serif"
        st = f'{fam};font-size:{tam}px' + (f';font-weight:{peso}' if peso else '') + (';font-style:italic' if italica else '')
        for i, r in enumerate(rs):
            self.el.append(f'<text x="{x:.1f}" y="{y0 + i * il:.1f}" text-anchor="{ancla}" style="{st}" fill="{col}">{_e(r)}</text>')
        return len(rs) * il

    # ───────────── mapa de procesos ─────────────
    def chevron(self, x, y, w, h, t, tam=None):
        """proceso estratégico o esencial: flecha (pentágono con muesca); (x, y) arriba a la izquierda"""
        p = h * .32
        self.poligono([(x, y), (x + w - p, y), (x + w, y + h / 2), (x + w - p, y + h), (x, y + h), (x + p, y + h / 2)])
        self.texto(x + w / 2 + p * .2, y + h / 2, t, tam=tam, ancho=w - 2 * p)

    def proceso_soporte(self, x, y, w, h, t, tam=None):
        self.caja(x, y, w, h)
        self.texto(x + w / 2, y + h / 2, t, tam=tam, ancho=w - 8)

    def mapa(self, filas, x0=10, ancho_rot=96, alto=46, sep=12, gap=10, tam=None):
        """filas: [(rótulo, [procesos], 'chevron'|'caja')]. Cada fila separada por una línea de guiones; el rótulo a la izquierda"""
        y = 8
        W = self.W - x0 - ancho_rot - 6
        for k, (rot, procs, forma) in enumerate(filas):
            n = len(procs)
            w = min(150, (W - gap * (n - 1)) / n)
            tot = n * w + (n - 1) * gap
            xi = x0 + ancho_rot + (W - tot) / 2
            self.texto(x0 + ancho_rot / 2 - 4, y + alto / 2, rot, tam=(tam or 14) - 1, ancho=ancho_rot - 6, peso=700)
            for i, pr in enumerate(procs):
                (self.chevron if forma == 'chevron' else self.proceso_soporte)(xi + i * (w + gap), y, w, alto, pr, tam=tam)
            y += alto
            if k < len(filas) - 1:
                self.linea(x0, y + sep / 2 + 2, self.W - 6, y + sep / 2 + 2, ancho=1, guiones=True)
                y += sep + 4
        return y

    # ───────────── BPMN ─────────────
    def bpmn(self, carriles, nodos, flujos, pool=None, ancho_rot=26, asoc=()):
        """carriles: [(nombre, alto)]; nodos: {id: (tipo, x, carril, texto, dy=0)}; flujos: [(desde, hasta, etiqueta, via, lado)].
        tipos: ini, ini_msg, fin, fin_x (cancelación), tarea, gw (exclusiva), gwp (paralela), doc, db, reloj (temporizador intermedio),
        msg (evento intermedio de mensaje). asoc: [(dato, tarea)] asociaciones de datos (punteadas).
        via: puntos intermedios; lado: (salida, llegada) entre 'r', 'l', 't', 'b' cuando no alcanza con lo automático."""
        x0 = 4 + (ancho_rot if pool else 0)
        tops, y = [], 4
        for _, h in carriles:
            tops.append(y); y += h
        alto_tot = y - 4
        if pool:
            self.caja(4, 4, self.W - 8, alto_tot)
            self.el.append(f'<text transform="translate({4 + ancho_rot / 2 + 4:.1f},{4 + alto_tot / 2:.1f}) rotate(-90)" text-anchor="middle" '
                           f'style="font-family:{"Mano" if self.mano else "Liberation Sans"};font-size:{15 if self.mano else 10}px;font-weight:700" fill="{self.col}">{_e(pool)}</text>')
            self.linea(x0, 4, x0, 4 + alto_tot)
        else:
            self.caja(x0, 4, self.W - x0 - 4, alto_tot)
        for (nom, h), t in zip(carriles, tops):
            if t > 4: self.linea(x0, t, self.W - 4, t)
            self.linea(x0 + ancho_rot, t, x0 + ancho_rot, t + h)
            rs = self.partir(nom, 12.5, h - 8)
            for i, r in enumerate(rs):
                xx = x0 + ancho_rot / 2 + (i - (len(rs) - 1) / 2) * 12 + 4
                self.el.append(f'<text transform="translate({xx:.1f},{t + h / 2:.1f}) rotate(-90)" text-anchor="middle" '
                               f'style="font-family:{"Mano" if self.mano else "Liberation Sans"};font-size:{12.5 if self.mano else 9}px" fill="{self.col}">{_e(r)}</text>')
        G = {}
        TAM = self.TAM = {'tarea': (88, 42), 'gw': (30, 30), 'gwp': (30, 30), 'ini': (24, 24), 'ini_msg': (24, 24), 'fin': (24, 24), 'fin_x': (24, 24),
               'doc': (20, 26), 'db': (26, 24), 'reloj': (24, 24), 'msg': (24, 24)}
        for k, v in nodos.items():
            tipo, x, c, t = v[:4]
            dy = v[4] if len(v) > 4 else 0
            w, h = TAM[tipo]
            if tipo == 'tarea' and len(v) > 5: w = v[5]
            if tipo == 'tarea': h = self._alto_tarea(t, w)
            cy = tops[c] + carriles[c][1] / 2 + dy
            G[k] = (tipo, x, cy, w, h, t)
        self._vert = False
        self._nodos(G)
        self._G = G
        for d, t in asoc:
            self.linea(*self._borde(d, G[t][1], G[t][2]), *self._borde(t, G[d][1], G[d][2]), ancho=1, guiones=True)
        for f in flujos:
            a, b = f[0], f[1]
            et = f[2] if len(f) > 2 else ''
            via = f[3] if len(f) > 3 and f[3] else []
            lado = f[4] if len(f) > 4 else None
            self._flujo(a, b, et, via, lado)

    def _alto_tarea(self, t, w):
        tam = 12.5 if self.mano else 8.5
        return max(42, len(self.partir(t, tam, w - 8)) * tam * (1.02 if self.mano else 1.18) + 12)

    def _nodos(self, G):
        v = self._vert
        for k, (tipo, x, cy, w, h, t) in G.items():
            if tipo == 'tarea':
                self.caja(x - w / 2, cy - h / 2, w, h, redondeo=7, relleno='#fff')
                self.texto(x, cy, t, tam=12.5 if self.mano else 8.5, ancho=w - 8)
            elif tipo in ('gw', 'gwp'):
                r = 15
                self.poligono([(x, cy - r), (x + r, cy), (x, cy + r), (x - r, cy)], relleno='#fff')
                if tipo == 'gw':
                    self.linea(x - 5, cy - 5, x + 5, cy + 5, 1.6); self.linea(x + 5, cy - 5, x - 5, cy + 5, 1.6)
                else:
                    self.linea(x - 7, cy, x + 7, cy, 1.8); self.linea(x, cy - 7, x, cy + 7, 1.8)
                if t and v: self.texto(x - 18, cy - 15, t, tam=11.5 if self.mano else 8, ancla='end', ancho=100)
                elif t: self.texto(x, cy - r - 8, t, tam=11.5 if self.mano else 8, ancho=110)
            elif tipo in ('ini', 'ini_msg', 'fin', 'fin_x', 'reloj', 'msg'):
                anc = 3 if tipo.startswith('fin') else 1.2
                self.circulo(x, cy, 11, ancho=anc, relleno='#fff')
                if tipo in ('reloj', 'msg'): self.circulo(x, cy, 8, ancho=1)
                if tipo == 'fin_x':
                    self.linea(x - 5, cy - 5, x + 5, cy + 5, 2); self.linea(x + 5, cy - 5, x - 5, cy + 5, 2)
                if tipo in ('ini_msg', 'msg'):
                    self.caja(x - 5.5, cy - 3.8, 11, 7.6, ancho=.9); self.poli([(x - 5.5, cy - 3.8), (x, cy + .5), (x + 5.5, cy - 3.8)], ancho=.9)
                if tipo == 'reloj':
                    self.circulo(x, cy, 5.5, ancho=.9); self.poli([(x, cy - 4), (x, cy), (x + 3, cy + 1.5)], ancho=.9)
                if t and v: self.texto(x + 16, cy, t, tam=11.5 if self.mano else 8, ancla='start', ancho=92)
                elif t: self.texto(x, cy + 22, t, tam=11.5 if self.mano else 8, ancho=86)
            elif tipo == 'doc':
                self.poligono([(x - 9, cy - 12), (x + 4, cy - 12), (x + 9, cy - 7), (x + 9, cy + 12), (x - 9, cy + 12)], relleno='#fff')
                self.poli([(x + 4, cy - 12), (x + 4, cy - 7), (x + 9, cy - 7)], ancho=1)
                if t: self.texto(x, cy + 22, t, tam=11 if self.mano else 7.5, ancho=80)
            elif tipo == 'db':
                self.caja(x - 12, cy - 8, 24, 18, relleno='#fff', ancho=0)
                self.linea(x - 12, cy - 8, x - 12, cy + 10); self.linea(x + 12, cy - 8, x + 12, cy + 10)
                self.elipse(x, cy - 8, 12, 4, relleno='#fff'); self.el.append(f'<path d="M{x - 12:.1f},{cy + 10:.1f} A12,4 0 0 0 {x + 12:.1f},{cy + 10:.1f}" fill="none" stroke="{self.col}" stroke-width="1.2"/>')
                if t: self.texto(x, cy + 23, t, tam=11 if self.mano else 7.5, ancho=80)

    def bpmn_v(self, carriles, nodos, flujos, pool=None, alto_cab=24, asoc=()):
        """el mismo BPMN con los carriles en columnas y el flujo de arriba hacia abajo (para que entre en una hoja vertical).
        carriles: [(nombre, ancho)]; nodos: {id: (tipo, y, carril, texto, dx=0, ancho_tarea)}; flujos y asoc como en bpmn()."""
        lefts, x = [], 4
        for _, w in carriles:
            lefts.append(x); x += w
        fam = 'Mano' if self.mano else 'Liberation Sans'
        top = 4
        self.caja(4, 4, x - 4, self.H - 8)
        if pool:
            self.texto((4 + x) / 2, 4 + alto_cab / 2, pool, tam=15 if self.mano else 10, peso=700)
            top += alto_cab; self.linea(4, top, x, top)
        for (nom, w), l in zip(carriles, lefts):
            if l > 4: self.linea(l, top, l, self.H - 4)
            self.texto(l + w / 2, top + alto_cab / 2, nom, tam=13.5 if self.mano else 9, peso=700)
        self.linea(4, top + alto_cab, x, top + alto_cab)
        G = {}
        for k, v in nodos.items():
            tipo, y, c, t = v[:4]
            dx = v[4] if len(v) > 4 else 0
            w, h = self.TAM[tipo]
            if tipo == 'tarea' and len(v) > 5: w = v[5]
            if tipo == 'tarea': h = self._alto_tarea(t, w)
            G[k] = (tipo, lefts[c] + carriles[c][1] / 2 + dx, y, w, h, t)
        self._vert = True
        self._nodos(G)
        self._G = G
        for d, t in asoc:
            self.linea(*self._borde(d, G[t][1], G[t][2]), *self._borde(t, G[d][1], G[d][2]), ancho=1, guiones=True)
        for f in flujos:
            self._flujo(f[0], f[1], f[2] if len(f) > 2 else '', f[3] if len(f) > 3 and f[3] else [], f[4] if len(f) > 4 else None)

    def _puerto(self, k, lado):
        tipo, x, cy, w, h, _ = self._G[k]
        if tipo in ('gw', 'gwp'): w = h = 30
        return {'r': (x + w / 2, cy), 'l': (x - w / 2, cy), 't': (x, cy - h / 2), 'b': (x, cy + h / 2)}[lado]

    def _borde(self, k, hx, hy):
        tipo, x, cy, w, h, _ = self._G[k]
        dx, dy = hx - x, hy - cy
        if abs(dx) * h > abs(dy) * w: return (x + math.copysign(w / 2, dx), cy + dy * (w / 2) / abs(dx))
        return (x + dx * (h / 2) / abs(dy or 1), cy + math.copysign(h / 2, dy))

    def _flujo(self, a, b, et, via, lado):
        _, xa, ya, *_ = self._G[a]; _, xb, yb, *_ = self._G[b]
        if lado:
            p0, p1 = self._puerto(a, lado[0]), self._puerto(b, lado[1])
        elif abs(ya - yb) < 3:
            p0, p1 = self._puerto(a, 'r' if xb > xa else 'l'), self._puerto(b, 'l' if xb > xa else 'r')
        elif abs(xa - xb) < 3:
            p0, p1 = self._puerto(a, 'b' if yb > ya else 't'), self._puerto(b, 't' if yb > ya else 'b')
        elif self._vert:
            p0, p1 = self._puerto(a, 'r' if xb > xa else 'l'), self._puerto(b, 't' if yb > ya else 'b')
        else:
            p0, p1 = self._puerto(a, 'b' if yb > ya else 't'), self._puerto(b, 'l' if xb > xa else 'r')
        pts = [p0]
        if via:
            pts += via
        elif not lado and abs(ya - yb) >= 3 and abs(xa - xb) >= 3:
            pts.append((p1[0], p0[1]) if self._vert else (p0[0], p1[1]))
        elif lado:
            if lado[0] in 'lr' and lado[1] in 'lr' and abs(p0[1] - p1[1]) > 2:
                mx = (p0[0] + p1[0]) / 2; pts += [(mx, p0[1]), (mx, p1[1])]
            elif lado[0] in 'tb' and lado[1] in 'tb' and abs(p0[0] - p1[0]) > 2:
                my = (p0[1] + p1[1]) / 2; pts += [(p0[0], my), (p1[0], my)]
            elif lado[0] in 'tb' and lado[1] in 'lr':
                pts.append((p0[0], p1[1]))
            elif lado[0] in 'lr' and lado[1] in 'tb':
                pts.append((p1[0], p0[1]))
        pts.append(p1)
        self.flecha(pts, ancho=1.15)
        if et:
            (x1, y1), (x2, y2) = pts[0], pts[1]
            if abs(x2 - x1) > abs(y2 - y1):
                self.texto(x1 + (x2 - x1) * .5, y1 - 7, et, tam=11 if self.mano else 7.5, ancho=max(50, abs(x2 - x1) - 4))
            else:
                self.texto(x1 + 5, y1 + math.copysign(min(14, abs(y2 - y1) * .5), y2 - y1), et, tam=11 if self.mano else 7.5, ancla='start', ancho=80)

    # ───────────── casos de uso ─────────────
    def actor(self, x, y, nombre, tam=None, ancho=90):
        """muñequito con la cabeza en (x, y - 22)"""
        self.circulo(x, y - 24, 6.5)
        self.linea(x, y - 17.5, x, y + 2); self.linea(x - 10, y - 11, x + 10, y - 11)
        self.linea(x, y + 2, x - 8, y + 15); self.linea(x, y + 2, x + 8, y + 15)
        self.texto(x, y + 27, nombre, tam=tam or (13 if self.mano else 8.5), ancho=ancho)

    def casos_de_uso(self, actores, casos, relaciones, sistema=None, rx=62, ry=17, tam=None):
        """actores: [(id, x, y, nombre)]; casos: [(id, x, y, texto)] (texto adentro de la elipse);
        relaciones: [(a, b, tipo)] tipo: asoc (línea), asoc> (con flecha), inc, ext, gen. sistema: (x, y, w, h, título)"""
        if sistema:
            x, y, w, h, tit = sistema
            self.caja(x, y, w, h, guiones=True, ancho=1)
            if tit: self.texto(x + 8, y + 15, tit, tam=13 if self.mano else 8.5, ancla='start', centro_v=False, peso=700)
        P = {}
        for k, x, y, nom in actores:
            self.actor(x, y, nom, tam=tam); P[k] = ('a', x, y - 6)
        for c in casos:
            k, x, y, t = c[:4]
            rxx = c[4] if len(c) > 4 else rx
            self.elipse(x, y, rxx, ry, relleno='#fff')
            self.texto(x, y, t, tam=tam or (12.5 if self.mano else 8), ancho=rxx * 1.7)
            P[k] = ('c', x, y, rxx)

        def borde(k, hx, hy):
            p = P[k]
            if p[0] == 'a':
                dx, dy = hx - p[1], hy - p[2]; L = math.hypot(dx, dy) or 1
                return p[1] + dx / L * 24, p[2] + dy / L * 24
            _, x, y, rr = p
            dx, dy = hx - x, hy - y
            t = 1 / math.sqrt((dx / rr) ** 2 + (dy / ry) ** 2) if (dx or dy) else 0
            return x + dx * t, y + dy * t
        for a, b, tipo in relaciones:
            pa, pb = P[a], P[b]
            x1, y1 = borde(a, pb[1], pb[2]); x2, y2 = borde(b, pa[1], pa[2])
            if tipo == 'asoc':
                self.linea(x1, y1, x2, y2, ancho=1.1)
            elif tipo == 'asoc>':
                self.flecha([(x1, y1), (x2, y2)], tipo='abierta', ancho=1.1)
            elif tipo == 'gen':
                self.flecha([(x1, y1), (x2, y2)], tipo='triangulo', ancho=1.1)
            else:
                self.flecha([(x1, y1), (x2, y2)], tipo='abierta', guiones=True, ancho=1.1)
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                self.texto(mx + 4, my - 6, '«include»' if tipo == 'inc' else '«extend»', tam=11.5 if self.mano else 7.5)

    # ───────────── clases (modelo de dominio) ─────────────
    def clases(self, cajas, relaciones, tam=None):
        """cajas: [(id, x, y, nombre, [atributos], [métodos], ancho)] con (x, y) arriba a la izquierda;
        relaciones: [(a, b, tipo, mult_a, mult_b, via, etiqueta)] tipo: asoc (navegable de a hacia b), asoc- (sin flecha),
        comp (rombo lleno en a), agreg (rombo vacío en a), gen (a hereda de b)."""
        tam = tam or (12.5 if self.mano else 8)
        il = tam * (1.02 if self.mano else 1.2)
        B = {}
        for c in cajas:
            k, x, y, nom, at, me = c[:6]
            w = c[6] if len(c) > 6 else 120
            h1 = il + 8; h2 = max(1, len(at)) * il + 6; h3 = max(1, len(me)) * il + 6 if me is not None else 0
            h = h1 + h2 + h3
            self.caja(x, y, w, h, relleno='#fff')
            self.texto(x + w / 2, y + h1 / 2 + 1, nom, tam=tam + 1, peso=700)
            self.linea(x, y + h1, x + w, y + h1)
            for i, a in enumerate(at):
                self.texto(x + 6, y + h1 + 4 + (i + .8) * il, a, tam=tam, ancla='start', centro_v=False)
            if me is not None:
                self.linea(x, y + h1 + h2, x + w, y + h1 + h2)
                for i, m in enumerate(me):
                    self.texto(x + 6, y + h1 + h2 + 4 + (i + .8) * il, m, tam=tam, ancla='start', centro_v=False)
            B[k] = (x, y, w, h)

        def borde(k, hx, hy):
            x, y, w, h = B[k]; cx, cy = x + w / 2, y + h / 2
            dx, dy = hx - cx, hy - cy
            if abs(dx) * h > abs(dy) * w: return cx + math.copysign(w / 2, dx), cy + dy * (w / 2) / abs(dx)
            return cx + dx * (h / 2) / abs(dy or 1), cy + math.copysign(h / 2, dy)

        def puerto(k, p):
            """con codos: sale derecho hacia el primer punto de paso (si está enfrente de un lado de la caja)"""
            x, y, w, h = B[k]; px, py = p
            if x <= px <= x + w: return px, (y if py < y else y + h)
            if y <= py <= y + h: return (x if px < x else x + w), py
            return borde(k, px, py)
        for r in relaciones:
            a, b, tipo = r[:3]
            ma = r[3] if len(r) > 3 else ''; mb = r[4] if len(r) > 4 else ''
            via = r[5] if len(r) > 5 and r[5] else []
            et = r[6] if len(r) > 6 else ''
            xa, ya, wa, ha = B[a]; xb, yb, wb, hb = B[b]
            ca, cb = (xa + wa / 2, ya + ha / 2), (xb + wb / 2, yb + hb / 2)
            pa = puerto(a, via[0]) if via else borde(a, *cb); pb = puerto(b, via[-1]) if via else borde(b, *ca)
            pts = [pa] + list(via) + [pb]
            if tipo == 'gen':
                self.flecha(pts, tipo='triangulo', ancho=1.1)
            elif tipo == 'asoc':
                self.flecha(pts, tipo='abierta', ancho=1.1)
            else:
                self.poli(pts, ancho=1.1)
            if tipo in ('comp', 'agreg'):
                self.punta(*pts[1], *pts[0], 'rombo_lleno' if tipo == 'comp' else 'rombo')
            for (p, q), m in (((pts[0], pts[1]), ma), ((pts[-1], pts[-2]), mb)):
                if not m: continue
                dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1
                ox, oy = p[0] + dx / L * 16, p[1] + dy / L * 16
                nx, ny = -dy / L, dx / L
                self.texto(ox + nx * 9, oy + ny * 9, m, tam=tam - .5)
            if et:
                (x1, y1), (x2, y2) = pts[len(pts) // 2 - 1], pts[len(pts) // 2]
                if abs(x1 - x2) < 2:
                    self.texto(x1 + 7, (y1 + y2) / 2, et, tam=tam - 1, ancla='start', italica=not self.mano)
                else:
                    self.texto((x1 + x2) / 2, (y1 + y2) / 2 - 8, et, tam=tam - 1, italica=not self.mano)

    # ───────────── prototipo de interfaz ─────────────
    def ventana(self, x, y, w, h, titulo):
        self.caja(x, y, w, h)
        self.linea(x, y + 24, x + w, y + 24)
        self.texto(x + 10, y + 12, titulo, tam=15, ancla='start', peso=700)
        for i, s in enumerate(('×', '□', '–')):
            bx = x + w - 20 - i * 20
            self.caja(bx - 7, y + 5, 15, 14, ancho=1)
            self.texto(bx + .5, y + 12, s, tam=13)

    def campo(self, x, y, rot, w, valor='', combo=False, ancho_rot=None):
        ar = ancho_rot if ancho_rot is not None else len(rot) * 6.6 + 6
        if rot: self.texto(x, y, rot, tam=13, ancla='start')
        self.caja(x + ar, y - 10, w, 20, ancho=1.1)
        if valor: self.texto(x + ar + 5, y, valor, tam=12.5, ancla='start', color='#2563eb')
        if combo:
            self.linea(x + ar + w - 18, y - 10, x + ar + w - 18, y + 10, 1)
            self.poli([(x + ar + w - 13, y - 3), (x + ar + w - 9, y + 3), (x + ar + w - 5, y - 3)], 1.1)
        return x + ar + w

    def boton(self, x, y, w, t):
        self.caja(x, y - 11, w, 22, redondeo=5, ancho=1.2)
        self.texto(x + w / 2, y, t, tam=13)

    def grilla(self, x, y, cols, filas, alto=20):
        """cols: [(título, ancho)]; filas: listas de textos"""
        W = sum(a for _, a in cols)
        n = len(filas) + 1
        self.caja(x, y, W, alto * n, ancho=1.1)
        xx = x
        for i, (t, a) in enumerate(cols):
            if i: self.linea(xx, y, xx, y + alto * n, 1)
            self.texto(xx + a / 2, y + alto / 2, t, tam=12.5, peso=700)
            for j, f in enumerate(filas):
                if i < len(f) and f[i]: self.texto(xx + a / 2, y + alto * (j + 1.5), f[i], tam=12, ancho=a - 4)
            xx += a
        for j in range(1, n): self.linea(x, y + alto * j, x + W, y + alto * j, 1)

    # ───────────── salida ─────────────
    def svg(self, ancho_css=None):
        w = ancho_css or self.W * self.esc
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{w:.0f}" '
                f'style="max-width:100%;height:auto;overflow:visible">' + ''.join(self.el) + '</svg>')
