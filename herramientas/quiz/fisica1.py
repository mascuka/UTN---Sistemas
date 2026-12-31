#!/usr/bin/env python3
"""Física 1: el quiz del 1º parcial y los parciales resueltos.

Arma:
- quiz/fisica1-1er-parcial.json   Mediciones y errores, óptica geométrica, cinemática, leyes de Newton, trabajo y energía.
- material/fisica-1/p1/parciales/1k13-2023-resuelto.pdf         El 1º parcial 1K13 de 2023, temas 1 y 2, paso a paso.
- material/fisica-1/p1/parciales/otros-anos-resueltos.pdf       Un parcial práctico de ejemplo y tres teóricos (2018 y 2022).
- material/fisica-1/tp/tp1-mediciones-y-errores-resuelto.pdf     El TP 1 de laboratorio (partes 1 y 2) resuelto con las medidas del grupo.

De dónde sale: los enunciados del 1º parcial 1K13 2023 (temas 1 y 2, pasados a texto desde fotos y sin datos de nadie),
el parcial de ejemplo y los teóricos de otros años que vinieron con el material. Los dibujos se hacen acá y cada cuenta
se calcula y se verifica al correr el script. Las preguntas marcadas «Práctica» están armadas con la teoría de la
cátedra (apuntes del teórico, por unidad), con el mismo estilo que las del parcial.

Desde la raíz:
  python3 herramientas/quiz/fisica1.py          (el quiz)
  python3 herramientas/quiz/fisica1.py --pdf    (además, los dos PDF; necesita Chromium y pymupdf)
"""
import argparse, json, math, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import _q, una, vf, seccion, html_a_pdf, RAIZ, PRAC  # noqa: E402
from aco_parciales_2023 import CSS as CSS_BASE, img  # noqa: E402

MAT = os.path.join(RAIZ, 'material', 'fisica-1')
G = 9.8

T1, T2 = '1º parcial 1K13 2023 · Tema 1', '1º parcial 1K13 2023 · Tema 2'
EJ = 'Parcial de ejemplo'
T17, T18, T22A, T22B = 'Teórico 2017', 'Teórico 2018', 'Teórico 2022 · Tema 1', 'Teórico 2022 · Tema 2'


def num(en, resp, ex, f, **k): return _q('num', en, None, ex, f, num=resp, **k)
def modelo(en, resp, ex, f, **k): return _q('modelo', en, None, ex, f, modelo=resp, **k)


def c(x, d=2):
    """Número con coma decimal"""
    return f'{x:.{d}f}'.replace('.', ',')


def r(x):
    return f'<span class="resp">{x}</span>'


# ───────────────────────── Las cuentas (se verifican al correr) ─────────────────────────
# Tema 1
VA, VB, XA0, XB0 = 4.25, 3.75, -35, 45
T_ENC = (XB0 - XA0) / (VA + VB); X_ENC = XA0 + VA * T_ENC
R_CAR, V_CAR = 0.15, 0.75
W_CAR = V_CAR / R_CAR; F_CAR = W_CAR / (2 * math.pi); RPM_CAR = F_CAR * 60
L_CAR = V_CAR * (100 / 3); AC_CAR = V_CAR ** 2 / R_CAR
M1, M2, M3, F_CAR3 = 9, 5, 2, 16
A_CAR = F_CAR3 / (M1 + M2 + M3); T12 = M1 * A_CAR; T23 = (M1 + M2) * A_CAR
# Tema 2
V0_AUTO, D_AUTO = 72 / 3.6, 50
A_AUTO = V0_AUTO ** 2 / (2 * D_AUTO); T_AUTO = V0_AUTO / A_AUTO
H_BOL, X_BOL = 2.75, 2.00
T_BOL = math.sqrt(2 * H_BOL / G); V0_BOL = X_BOL / T_BOL; K_BOL = G / (2 * V0_BOL ** 2)
M_BLQ, ANG_BLQ, F_ROZ = 15, 30, 30
A_BLQ = G * math.sin(math.radians(ANG_BLQ)) - F_ROZ / M_BLQ
N_BLQ = M_BLQ * G * math.cos(math.radians(ANG_BLQ)); MU_BLQ = F_ROZ / N_BLQ
# Parcial de ejemplo
ARANDELA = [1.65, 1.77, 1.54, 1.79, 1.58, 1.72]
XM_AR = sum(ARANDELA) / len(ARANDELA)
DES_AR = [x - XM_AR for x in ARANDELA]
SD2_AR = sum(d * d for d in DES_AR)
SIG_AR = math.sqrt(SD2_AR / len(ARANDELA)); E_AR = SIG_AR / math.sqrt(len(ARANDELA))
N_AGUA = 1.33
N_VID = math.sqrt(N_AGUA ** 2 + (N_AGUA * math.sin(math.radians(45))) ** 2)
TR_VID = math.degrees(math.asin(N_AGUA * math.sin(math.radians(45)) / N_VID)); TC_VID = 90 - TR_VID


def v_ej(t):
    if t <= 5: return 20
    if t <= 10: return 20 + 4 * (t - 5)
    return 40 - 10 * (t - 10)


def x_ej(t):
    if t <= 5: return 20 * (t - 3)
    if t <= 10: return 40 + 20 * (t - 5) + 2 * (t - 5) ** 2
    return 190 + 40 * (t - 10) - 5 * (t - 10) ** 2


DIST_EJ = 20 * 5 + (20 + 40) / 2 * 5 + 40 * 4 / 2
# Teóricos 2022
CAJA_M1, CAJA_M2, CAJA_F = 12, 30, 50
A_CAJAS = CAJA_F / (CAJA_M1 + CAJA_M2); F_CONT = CAJA_M2 * A_CAJAS
PUNTOS_T2 = dict(A=(0, 1), B=(1, 1), C=(3, 7), D=(4.5, 9), E=(6, 7), F=(9, 2), G=(12, 2))


def vmed(p, q):
    (t1, x1), (t2, x2) = PUNTOS_T2[p], PUNTOS_T2[q]
    return (x2 - x1) / (t2 - t1)


def comprobar():
    assert abs(T_ENC - 10) < 1e-12 and abs(X_ENC - 7.5) < 1e-12
    assert abs(W_CAR - 5) < 1e-12 and abs(F_CAR - 0.7958) < 1e-4 and abs(RPM_CAR - 47.75) < 0.01
    assert abs(L_CAR - 25) < 1e-9 and abs(AC_CAR - 3.75) < 1e-9
    assert A_CAR == 1 and T12 == 9 and T23 == 14 and F_CAR3 - T23 == M3 * A_CAR
    assert V0_AUTO == 20 and A_AUTO == 4 and T_AUTO == 5
    assert abs(20 * T_AUTO - A_AUTO * T_AUTO ** 2 / 2 - 50) < 1e-9
    assert abs(T_BOL - 0.7491) < 1e-4 and abs(V0_BOL - 2.670) < 1e-3 and abs(K_BOL - 0.6875) < 1e-9
    assert abs(A_BLQ - 2.9) < 1e-9 and abs(N_BLQ - 127.31) < 0.01 and abs(MU_BLQ - 0.2357) < 1e-4
    assert abs(XM_AR - 1.675) < 1e-9 and abs(SD2_AR - 0.05215) < 1e-9
    assert abs(SIG_AR - 0.0932) < 1e-4 and abs(E_AR - 0.0381) < 1e-4
    assert abs(N_VID - 1.629) < 1e-3 and abs(math.sin(math.radians(TC_VID)) * N_VID - N_AGUA) < 1e-9
    assert [v_ej(t) for t in (3, 5, 10, 14)] == [20, 20, 40, 0]
    assert [x_ej(t) for t in (0, 3, 5, 10, 14)] == [-60, 0, 40, 190, 270] and DIST_EJ == 330 == x_ej(14) - x_ej(0)
    assert abs(A_CAJAS - 1.1905) < 1e-4 and abs(F_CONT - 35.71) < 0.01
    assert vmed('A', 'B') == 0 and abs(vmed('D', 'E') + 4 / 3) < 1e-12 and abs(vmed('B', 'G') - 1 / 11) < 1e-12


# ───────────────────────── Dibujos ─────────────────────────
class Dib:
    """SVG chico con flechas y gráficos x–t / v–t"""
    def __init__(self, w, h):
        self.w, self.h, self.s = w, h, []

    def add(self, t): self.s.append(t)

    def linea(self, *pts, color='#334155', ancho=1.6, guion=None):
        g = f' stroke-dasharray="{guion}"' if guion else ''
        self.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="{ancho}"{g} stroke-linejoin="round"/>')

    def texto(self, x, y, t, anchor='middle', size=12, color='#0f172a', peso=600, it=False):
        t = str(t).replace('&', '&amp;').replace('<', '&lt;')
        estilo = ' font-style="italic"' if it else ''
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif" font-weight="{peso}" fill="{color}"{estilo}>{t}</text>')

    def flecha(self, x1, y1, x2, y2, color='#0f172a', ancho=2, etiqueta='', dx=0, dy=0, size=12):
        self.linea((x1, y1), (x2, y2), color=color, ancho=ancho)
        a = math.atan2(y2 - y1, x2 - x1); L = 9
        p1 = (x2 - L * math.cos(a - 0.4), y2 - L * math.sin(a - 0.4)); p2 = (x2 - L * math.cos(a + 0.4), y2 - L * math.sin(a + 0.4))
        self.add(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')
        if etiqueta: self.texto(x2 + dx, y2 + dy, etiqueta, color=color, size=size)

    def rect(self, x, y, w, h, fondo='#e0f2fe', borde='#0f172a', rx=3, extra=''):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fondo}" stroke="{borde}" stroke-width="1.4"{extra}/>')

    def circulo(self, x, y, r, fondo='#fff', borde='#0f172a', ancho=1.4):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fondo}" stroke="{borde}" stroke-width="{ancho}"/>')

    def poligono(self, pts, fondo='#e2e8f0', borde='#0f172a'):
        self.add(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fondo}" stroke="{borde}" stroke-width="1.4"/>')

    def __str__(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">{"".join(self.s)}</svg>'


class Graf(Dib):
    """Ejes con marcas; px(t, x) pasa de valores a píxeles"""
    def __init__(self, w, h, x0, x1, y0, y1, xs, ys, ex='t [s]', ey='x [m]', m=(46, 40, 28, 34)):
        super().__init__(w, h)
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.ml, self.mr, self.mt, self.mb = m
        for v in xs:
            X, _ = self.px(v, y0); self.linea((X, self.mt), (X, h - self.mb), color='#e2e8f0', ancho=1)
            self.texto(X, h - self.mb + 14, c(v, 0) if v == int(v) else c(v, 1), size=10, peso=400, color='#475569')
        for v in ys:
            _, Y = self.px(x0, v); self.linea((self.ml, Y), (w - self.mr, Y), color='#e2e8f0', ancho=1)
            self.texto(self.ml - 5, Y + 4, c(v, 0) if v == int(v) else c(v, 1), anchor='end', size=10, peso=400, color='#475569')
        _, Y0 = self.px(x0, 0 if y0 <= 0 <= y1 else y0)
        self.linea((self.ml, Y0), (w - self.mr, Y0), color='#334155', ancho=1.3)
        X0, _ = self.px(0 if x0 <= 0 <= x1 else x0, y0)
        self.linea((X0, self.mt), (X0, h - self.mb), color='#334155', ancho=1.3)
        self.texto(w - self.mr + 5, Y0 + 4, ex, anchor='start', size=10.5, peso=600)
        self.texto(X0, self.mt - 10, ey, anchor='middle', size=10.5, peso=600)

    def px(self, x, y):
        X = self.ml + (x - self.x0) / (self.x1 - self.x0) * (self.w - self.ml - self.mr)
        Y = self.mt + (self.y1 - y) / (self.y1 - self.y0) * (self.h - self.mt - self.mb)
        return X, Y

    def curva(self, f, a, b, n=60, **k):
        self.linea(*[self.px(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], **k)

    def punto(self, x, y, etiqueta='', dx=8, dy=-6, color='#0f172a', anchor='start'):
        X, Y = self.px(x, y)
        self.circulo(X, Y, 3.4, fondo=color, borde=color)
        if etiqueta: self.texto(X + dx, Y + dy, etiqueta, anchor=anchor, size=11, color=color)


AZUL, ROJO, VERDE, VIOLETA, NARANJA = '#2563eb', '#dc2626', '#059669', '#7c3aed', '#d97706'


def fig_atletas():
    s = Dib(520, 110)
    x = lambda m: 40 + (m + 45) * 4.4
    s.linea((x(-45), 60), (x(55), 60), color='#334155', ancho=1.4)
    for m, t in ((-35, '−35 m'), (0, '0 m'), (45, '45 m'), (X_ENC, '7,5 m')):
        s.linea((x(m), 54), (x(m), 66), color='#334155')
        s.texto(x(m), 84, t, size=10, peso=400 if m != X_ENC else 700, color='#0f172a' if m != X_ENC else VERDE)
    s.circulo(x(-35), 44, 8, fondo='#dbeafe', borde=AZUL); s.texto(x(-35), 48, 'A', size=10, color=AZUL)
    s.circulo(x(45), 44, 8, fondo='#fee2e2', borde=ROJO); s.texto(x(45), 48, 'B', size=10, color=ROJO)
    s.flecha(x(-35) + 12, 44, x(-35) + 70, 44, color=AZUL, etiqueta='4,25 m/s', dx=4, dy=-10, size=10)
    s.flecha(x(45) - 12, 44, x(45) - 70, 44, color=ROJO, etiqueta='3,75 m/s', dx=-4, dy=-10, size=10)
    s.linea((x(X_ENC), 20), (x(X_ENC), 60), color=VERDE, guion='4 3')
    s.texto(x(X_ENC), 16, 'se encuentran a los 10 s', size=10, color=VERDE)
    return s


def fig_xt_atletas():
    g = Graf(400, 250, 0, 14, -40, 50, range(0, 15, 2), range(-40, 51, 20))
    g.curva(lambda t: XA0 + VA * t, 0, 14, n=1, color=AZUL, ancho=2.2)
    g.curva(lambda t: XB0 - VB * t, 0, 14, n=1, color=ROJO, ancho=2.2)
    g.punto(0, -35, 'A: x₀ = −35 m', dy=16, color=AZUL); g.punto(0, 45, 'B: x₀ = 45 m', dy=-8, color=ROJO)
    g.punto(T_ENC, X_ENC, '(10 s ; 7,5 m)', dx=-6, dy=-12, color=VERDE, anchor='end')
    X, Y = g.px(12.5, XA0 + VA * 12.5); g.texto(X - 20, Y - 8, 'A', color=AZUL)
    X, Y = g.px(12.5, XB0 - VB * 12.5); g.texto(X - 20, Y + 16, 'B', color=ROJO)
    return g


def fig_carrete():
    s = Dib(300, 160)
    s.circulo(110, 80, 60, fondo='#f1f5f9'); s.circulo(110, 80, 10, fondo='#cbd5e1')
    s.linea((110, 80), (110, 20), color='#334155', guion='4 3'); s.texto(118, 52, 'r = 15 cm', anchor='start', size=10, peso=400)
    s.linea((110, 20), (280, 20), color='#0f172a', ancho=1.8); s.texto(270, 14, 'hilo', anchor='end', size=10, peso=400)
    s.flecha(150, 20, 220, 20, color=ROJO, ancho=2.4, etiqueta='v = 0,75 m/s', dy=22, size=11)
    s.add('<path d="M 60 120 A 66 66 0 0 0 160 120" fill="none" stroke="#2563eb" stroke-width="2"/>')
    s.flecha(150, 128, 162, 117, color=AZUL); s.texto(110, 156, 'ω = v / r', size=11, color=AZUL)
    return s


def fig_carritos():
    s = Dib(560, 120)
    xs = [20, 190, 360]
    for k, (xc, m) in enumerate(zip(xs, (M1, M2, M3))):
        s.rect(xc, 40, 120, 42, fondo='#e0f2fe')
        s.texto(xc + 60, 66, f'm{"₁₂₃"[k]} = {m} kg', size=12)
        s.circulo(xc + 25, 90, 9, fondo='#475569', borde='#0f172a'); s.circulo(xc + 95, 90, 9, fondo='#475569', borde='#0f172a')
    s.linea((10, 100), (550, 100), color='#94a3b8')
    s.linea((140, 61), (190, 61), color='#0f172a', ancho=2); s.texto(165, 54, 'T₁₂', size=11, color=VIOLETA)
    s.linea((310, 61), (360, 61), color='#0f172a', ancho=2); s.texto(335, 54, 'T₂₃', size=11, color=VIOLETA)
    s.flecha(480, 61, 548, 61, color=ROJO, ancho=2.6, etiqueta='F = 16 N', dx=-30, dy=-12)
    s.texto(280, 18, 'sin rozamiento · se mueven juntos con la misma a', size=10, peso=400, color='#475569')
    return s


def fig_frenado():
    g = Graf(380, 230, 0, 6, 0, 60, range(0, 7), range(0, 61, 10))
    g.curva(lambda t: V0_AUTO * t - A_AUTO * t * t / 2, 0, T_AUTO, color=AZUL, ancho=2.4)
    g.curva(lambda t: 50, 0, 6, n=1, color=ROJO, guion='5 4')
    X, Y = g.px(0.3, 50); g.texto(X, Y - 6, 'obstáculo (50 m)', anchor='start', size=10, color=ROJO)
    g.punto(T_AUTO, 50, 'frena justo: t = 5 s', dx=-8, dy=34, anchor='end', color=VERDE)
    X, Y = g.px(1.6, V0_AUTO * 1.6 - 2 * 1.6 ** 2); g.texto(X + 6, Y + 18, 'x = 20 t − 2 t²', anchor='start', size=11, color=AZUL)
    return g


def fig_bolita():
    g = Graf(340, 250, -0.5, 2.6, 0, 3.2, [0, 0.5, 1, 1.5, 2, 2.5], [0, 0.5, 1, 1.5, 2, 2.5, 3], ex='x [m]', ey='y [m]')
    X0, Y0 = g.px(0, 0); Xp, Y1 = g.px(-0.4, H_BOL)
    g.rect(Xp, Y1, X0 - Xp, Y0 - Y1, fondo='#e2e8f0', rx=0)
    g.curva(lambda x: H_BOL - K_BOL * x * x, 0, X_BOL, color=AZUL, ancho=2.4)
    g.punto(0, H_BOL, 'v₀ →', color=ROJO, dx=8, dy=-6); g.punto(X_BOL, 0, 'cae a 2,00 m', dx=-6, dy=-14, anchor='end', color=VERDE)
    X, Y = g.px(0.9, H_BOL - K_BOL * 0.81); g.texto(X + 8, Y - 8, 'y = 2,75 − 0,6875 x²', anchor='start', size=11, color=AZUL)
    return g


def fig_plano(ang=30, etiqueta_ang='30°', fuerzas=True, roz_arriba=True, cuerda=False, titulo=''):
    s = Dib(340, 210)
    a = math.radians(ang)
    A, B = (30, 185), (310, 185); C = (310, 185 - 280 * math.tan(a))
    s.poligono([A, B, C], fondo='#f1f5f9')
    s.texto(A[0] + 52, A[1] - 7, etiqueta_ang, size=11)
    # bloque sobre la rampa
    u = (math.cos(a), -math.sin(a)); nrm = (-math.sin(a), -math.cos(a))
    base = (A[0] + 150 * u[0], A[1] + 150 * u[1]); w, h = 50, 32
    pts = [base, (base[0] + w * u[0], base[1] + w * u[1]), (base[0] + w * u[0] + h * nrm[0], base[1] + w * u[1] + h * nrm[1]), (base[0] + h * nrm[0], base[1] + h * nrm[1])]
    s.poligono(pts, fondo='#bfdbfe')
    cx, cy = base[0] + w / 2 * u[0] + h / 2 * nrm[0], base[1] + w / 2 * u[1] + h / 2 * nrm[1]
    if fuerzas:
        s.flecha(cx, cy, cx, cy + 70, color=ROJO, etiqueta='P = m·g', dx=30, dy=4, size=11)
        s.flecha(cx, cy, cx + 62 * nrm[0], cy + 62 * nrm[1], color=AZUL, etiqueta='N', dx=-10, dy=0, size=12)
        if roz_arriba:
            s.flecha(cx, cy, cx + 58 * u[0], cy + 58 * u[1], color=NARANJA, etiqueta='f' if not cuerda else 'T', dx=8, dy=-4, size=12)
        s.flecha(cx, cy, cx - 60 * math.sin(a) * u[0] * 1, cy - 60 * math.sin(a) * u[1], color='#9ca3af', ancho=1.4)
        px_ = (cx - 70 * math.sin(a) * u[0], cy - 70 * math.sin(a) * u[1])
        s.texto(px_[0] - 22, px_[1] + 4, 'P·sen θ', size=10, peso=400, color='#6b7280')
    if titulo: s.texto(170, 14, titulo, size=11, color='#475569', peso=400)
    return s


def fig_vt_ej():
    g = Graf(400, 230, 0, 14, 0, 50, range(0, 15, 2), range(0, 51, 10), ey='v [m/s]')
    g.linea(g.px(0, 20), g.px(5, 20), g.px(10, 40), g.px(14, 0), color=AZUL, ancho=2.4)
    g.add(f'<polygon points="{" ".join("%.1f,%.1f" % g.px(*p) for p in ((0, 0), (0, 20), (5, 20), (10, 40), (14, 0)))}" fill="#bfdbfe" fill-opacity=".45"/>')
    for (t0, t1, txt) in ((0, 5, '100 m'), (5, 10, '150 m'), (10, 14, '80 m')):
        X, Y = g.px((t0 + t1) / 2, 9); g.texto(X, Y, txt, size=11, color='#1e3a8a')
    g.punto(3, 20, 'a = 0', dy=-8); g.punto(7, 28, 'a = 4 m/s²', dx=-8, dy=-10, anchor='end'); g.punto(12, 20, 'a = −10 m/s²', dx=-6, dy=20, anchor='end')
    return g


def fig_xt_ej():
    g = Graf(400, 240, 0, 14, -80, 280, range(0, 15, 2), range(-80, 281, 40))
    g.curva(x_ej, 0, 14, n=140, color=AZUL, ancho=2.4)
    for t, et, dx, dy, an in ((0, '−60 m', 8, 12, 'start'), (3, 'x = 0 en t = 3 s', 8, 14, 'start'), (5, '40 m', 8, 14, 'start'), (10, '190 m', -8, -8, 'end'), (14, '270 m', -8, 16, 'end')):
        g.punto(t, x_ej(t), et, dx=dx, dy=dy, anchor=an)
    return g


def fig_vidrio():
    s = Dib(340, 240)
    s.rect(40, 50, 250, 170, fondo='#e0f2fe', rx=0)
    s.texto(56, 205, 'vidrio (n = ?)', anchor='start', size=11, peso=600, color='#0369a1')
    s.texto(56, 34, 'agua (n = 1,33)', anchor='start', size=11, peso=600, color='#0369a1')
    P = (200, 50); a = math.radians(TR_VID)
    s.linea((P[0], 8), (P[0], 120), color='#64748b', guion='4 3')
    s.flecha(P[0] - 42, 8, P[0], P[1], color=ROJO, ancho=2)
    s.texto(P[0] - 8, 14, '45°', anchor='end', size=10, color=ROJO)
    Q = (290, P[1] + (290 - P[0]) / math.tan(a))
    s.flecha(P[0], P[1], Q[0], Q[1], color=ROJO, ancho=2)
    s.texto(P[0] + 4, P[1] + 58, f'{c(TR_VID, 1)}°', anchor='start', size=10, color=ROJO)
    s.linea((246, Q[1]), (334, Q[1]), color='#64748b', guion='4 3')
    s.flecha(Q[0], Q[1], Q[0] - 34 * math.sin(a), Q[1] + 34 * math.cos(a), color=ROJO, ancho=2)
    s.texto(Q[0] - 10, Q[1] - 12, f'θc = {c(TC_VID, 1)}°', anchor='end', size=10, color=VIOLETA)
    s.texto(Q[0] + 6, Q[1] + 18, 'RIT', anchor='start', size=10, color=VIOLETA)
    return s


def fig_pendulo_conico():
    s = Dib(300, 200)
    s.linea((150, 10), (150, 190), color='#94a3b8', guion='4 3')
    s.add('<ellipse cx="150" cy="150" rx="100" ry="22" fill="none" stroke="#94a3b8" stroke-dasharray="4 3"/>')
    s.linea((150, 10), (70, 150), color='#334155', ancho=1.6)
    s.circulo(70, 150, 9, fondo='#fecaca', borde=ROJO)
    s.flecha(70, 150, 98, 101, color=AZUL, etiqueta='T', dx=10, dy=0)
    s.flecha(70, 150, 70, 196, color=ROJO, etiqueta='P', dx=12, dy=-4)
    s.flecha(78, 150, 140, 150, color=VERDE, etiqueta='F neta', dx=0, dy=-8, size=11)
    s.texto(160, 64, 'β', size=12)
    return s


def fig_peralte():
    s = Dib(300, 190)
    b = math.radians(20)
    s.poligono([(30, 170), (270, 170), (270, 170 - 240 * math.tan(b))], fondo='#f1f5f9')
    s.texto(76, 162, 'β', size=12)
    cx, cy = 170, 170 - 140 * math.tan(b) - 16
    s.circulo(cx, cy, 10, fondo='#bfdbfe', borde=AZUL)
    s.flecha(cx, cy, cx - 70 * math.sin(b), cy - 70 * math.cos(b), color=AZUL, etiqueta='N', dx=-10, dy=0)
    s.flecha(cx, cy, cx, cy + 66, color=ROJO, etiqueta='P', dx=12, dy=-4)
    s.flecha(cx - 14, cy, cx - 84, cy, color=VERDE, etiqueta='hacia el centro', dx=34, dy=16, size=10)
    return s


def fig_atwood():
    s = Dib(300, 200)
    s.circulo(150, 30, 22, fondo='#e2e8f0'); s.circulo(150, 30, 3, fondo='#0f172a')
    s.linea((128, 30), (128, 120)); s.linea((172, 30), (172, 150))
    s.rect(110, 120, 36, 30, fondo='#fef3c7'); s.texto(128, 140, 'm₁', size=11)
    s.rect(150, 150, 44, 38, fondo='#fee2e2'); s.texto(172, 174, 'm₂', size=11)
    s.flecha(100, 120, 100, 80, color=AZUL, etiqueta='T', dx=-12, dy=4)
    s.flecha(100, 150, 100, 186, color=ROJO, etiqueta='m₁g', dx=-22, dy=0, size=11)
    s.flecha(210, 150, 210, 110, color=AZUL, etiqueta='T', dx=12, dy=4)
    s.flecha(210, 188, 210, 199, color=ROJO)
    s.texto(232, 196, 'm₂g', size=11, color=ROJO)
    s.flecha(60, 60, 60, 30, color=VERDE, etiqueta='a', dx=-10, dy=8)
    s.flecha(250, 30, 250, 60, color=VERDE, etiqueta='a', dx=12, dy=0)
    return s


def fig_t1_2022():
    def x(t):
        if t <= 15: return 160 * (1 - math.cos(math.pi * t / 15)) / 2
        if t <= 24: return 50 + 110 * (1 + math.cos(math.pi * (t - 15) / 9)) / 2
        return 50
    g = Graf(520, 260, 0, 28, 0, 180, range(0, 29, 5), range(0, 181, 40))
    g.curva(x, 0, 28, n=200, color=ROJO, ancho=2.4)
    notas = ((3.2, 'acelera', 'start', 8, 4), (7.5, 'v ≈ constante (MRU)', 'start', 10, 10), (12, 'frena', 'start', 10, 12), (15, 'v = 0 (máximo)', 'middle', 0, -12),
             (18.5, 'v < 0, cada vez más rápido', 'start', 10, -2), (22.4, 'frena (v → 0)', 'end', -6, 20), (26, 'reposo', 'middle', 0, -10))
    for t, txt, an, dx, dy in notas:
        g.punto(t, x(t), txt, dx=dx, dy=dy, anchor=an, color='#1e3a8a')
    return g


def fig_t2_2022():
    g = Graf(420, 250, 0, 12.5, 0, 10, range(0, 13), range(0, 11, 2))
    P = PUNTOS_T2
    g.linea(g.px(*P['A']), g.px(*P['B']), g.px(*P['C']), color='#0f172a', ancho=2.2)
    g.curva(lambda t: 9 - 8 / 9 * (t - 4.5) ** 2, 3, 6, color='#0f172a', ancho=2.2)
    g.linea(g.px(*P['E']), g.px(*P['F']), g.px(*P['G']), color='#0f172a', ancho=2.2)
    for k, (t, xx) in P.items():
        g.punto(t, xx, k, dx=4 if k == 'A' else 8, dy=-10 if k in 'ACDEFG' else 14, anchor='start')
    X, Y = g.px(3.2, 9); g.linea((X, Y), g.px(5.8, 9), color=VERDE, guion='4 3')
    X, Y = g.px(6.6, 9); g.texto(X, Y + 4, 'en D, tangente horizontal: v = 0', anchor='start', size=10, color=VERDE)
    return g


# ───────────────────────── Las preguntas ─────────────────────────
U = []

U.append(('Mediciones y errores', 'Instrumentos, tipos de error, valor medio, error del promedio y propagación', [
    una('¿Qué es el <b>mensurando</b>?', ['*El objeto o fenómeno específico que se quiere medir', 'El instrumento con el que se mide', 'El resultado numérico de la medición', 'La mínima división de la escala del instrumento'],
        'El mensurando es lo que se mide (la longitud de una pieza, la temperatura de un paciente). Para medir hacen falta además un instrumento, un método y un procedimiento.', PRAC),
    una('La menor medida exacta que puede hacerse con un instrumento se llama…', ['*Resolución o apreciación', 'Rango', 'Fidelidad', 'Rapidez'],
        'La <b>apreciación</b> (o resolución) es la mínima división que se puede leer. El rango es el intervalo entre la cota mínima y la máxima; un instrumento es fiel si al repetir la medida da casi lo mismo.', PRAC),
    una('Un instrumento es <b>fiel</b> cuando…', ['*Al repetir varias veces la misma medida da valores prácticamente iguales', 'Puede medir valores muy grandes y muy chicos', 'Tarda poco en dar la lectura', 'Tiene la escala más fina posible'],
        'Fidelidad = repetibilidad. Lo de los valores extremos es el rango (cotas), lo del tiempo es la rapidez y lo de la escala, la apreciación.', PRAC),
    vf('Si se usa un instrumento con una escala más fina, la incerteza de la medición desaparece.', False,
       'Achicar la escala <b>mejora la precisión</b>, pero no elimina el error: toda medición tiene una incerteza (hasta con un láser queda en el orden de los nanómetros).', PRAC),
    una('Un instrumento mal calibrado (por ejemplo, una balanza que marca 50 g sin nada encima) produce un error…', ['*Sistemático: siempre en el mismo sentido, y no se corrige promediando', 'Aleatorio: a veces de más y a veces de menos', 'De apreciación', 'Que se elimina repitiendo la medida muchas veces'],
        'Los errores <b>sistemáticos</b> (fabricación, calibración, escala inapropiada, paralaje, el método) desplazan todas las medidas para el mismo lado. Se corrigen revisando el instrumento o el método, no repitiendo.', PRAC),
    vf('Los errores aleatorios (accidentales) se reducen repitiendo la medición muchas veces y promediando.', True,
       'Los aleatorios salen para los dos lados y se compensan: por eso se toma el valor medio y el error del promedio E = σ/√N baja al aumentar N.', PRAC),
    num('Se midió el espesor de una arandela (en mm): <b>1,65; 1,77; 1,54; 1,79; 1,58; 1,72</b>. Expresá el resultado de la medición (valor medio ± error del promedio).',
        f'x = {r("1,68 ± 0,04")} mm (x̄ = 1,675 mm; σ = 0,093 mm; E = 0,038 mm)',
        f'1) Valor medio: x̄ = Σx/N = 10,05 / 6 = <b>1,675 mm</b>.<br>2) Desvíos dᵢ = xᵢ − x̄ y sus cuadrados: Σd² = {c(SD2_AR, 5)} mm².<br>'
        f'3) Error cuadrático medio: σ = √(Σd²/N) = √({c(SD2_AR, 5)}/6) = {c(SIG_AR, 3)} mm.<br>4) Error del promedio: E = σ/√N = {c(SIG_AR, 3)}/√6 = {c(E_AR, 3)} mm ≈ 0,04 mm.<br>'
        '5) El valor se redondea a la misma cifra decimal que el error: <b>x = (1,68 ± 0,04) mm</b> (error relativo ≈ 2,3 %).', EJ),
    num('Para la misma arandela, otro conjunto de medidas dio: <b>1,67; 1,67; 1,67; 1,67; 1,67; 1,67</b> mm. ¿Cómo se expresa el resultado?',
        f'x = {r("1,67 ± 0,01")} mm',
        'Todas las medidas son iguales: σ = 0 y E = 0. Pero el error <b>nunca es cero</b>: queda la apreciación del instrumento, que acá es 0,01 mm (las medidas tienen dos decimales). Resultado: <b>(1,67 ± 0,01) mm</b>.', EJ),
    num('Se midió 10 veces una longitud con un calibre. El valor medio dio <b>12,53 mm</b> y la suma de los desvíos al cuadrado, <b>Σd² = 0,0410 mm²</b>. ¿Cuál es el resultado?',
        f'X = {r("12,53 ± 0,02")} mm',
        'σ = √(Σd²/N) = √(0,0410/10) = 0,064 mm.<br>E = σ/√N = 0,064/√10 = 0,020 mm.<br>Resultado: <b>X = (12,53 ± 0,02) mm</b>. (Es el ejemplo del laboratorio de la cátedra; ojo que en la filmina la media figura como 15,53: es 125,3/10 = 12,53.)', PRAC),
    una('Si q = x + y, o q = x − y, ¿cuánto vale la incerteza Δq?', ['*Δq = Δx + Δy (en la resta también se suman)', 'Δq = Δx − Δy en la resta', 'Δq = Δx · Δy', 'Δq = (Δx + Δy) / 2'],
        'En sumas y restas se suman las incertezas absolutas: q = (x̄ ± ȳ) ± (Δx + Δy). Restar dos medidas no achica el error: lo agranda.', PRAC),
    una('Si q = x · y, o q = x / y, ¿cómo se calcula la incerteza?', ['*Se suman los errores relativos: Δq/q = Δx/x + Δy/y', 'Se suman los errores absolutos: Δq = Δx + Δy', 'Se multiplican los errores: Δq = Δx · Δy', 'Se toma el mayor de los dos errores'],
        'En productos y cocientes se suman los <b>errores relativos</b>: q = q̄ · [1 ± (Δx/x̄ + Δy/ȳ)].', PRAC),
    num('Una chapa mide largo <b>l = 2,00 ± 0,02 m</b> y ancho <b>a = 1,50 ± 0,03 m</b>. Calculá su área con la incerteza.',
        f'A = {r("3,00 ± 0,09")} m² (3 %)',
        'A = l · a = 2,00 · 1,50 = 3,00 m².<br>Errores relativos: Δl/l = 0,02/2,00 = 0,01; Δa/a = 0,03/1,50 = 0,02.<br>ΔA/A = 0,01 + 0,02 = 0,03 → ΔA = 0,03 · 3,00 = 0,09 m².<br><b>A = (3,00 ± 0,09) m²</b>, un 3 %.', PRAC),
    una('El valor medio dio 12,5347 mm y el error del promedio 0,0213 mm. ¿Cuál es la forma correcta de informar el resultado?', ['*(12,53 ± 0,02) mm', '(12,5347 ± 0,0213) mm', '(12,5 ± 0,0213) mm', '(13 ± 0,02) mm'],
        'El error se informa con una (o dos) cifras significativas y el valor se redondea a la misma posición decimal que el error.', PRAC),
    una('Calcular la densidad de un cuerpo midiendo su masa y su volumen es una medición…', ['*Indirecta: el resultado sale de una cuenta con otras medidas', 'Directa: se lee en el instrumento', 'Sistemática', 'Aleatoria'],
        'Medición <b>directa</b>: se lee el valor en el instrumento. <b>Indirecta</b>: el resultado depende de cálculos con otras mediciones (y por eso se propagan los errores).', PRAC),
]))

U.append(('Óptica geométrica', 'Reflexión, refracción (Snell), reflexión interna total, espejos y lentes', [
    una('¿Qué dice la ley de la reflexión?', ['*El ángulo de reflexión es igual al de incidencia, medidos desde la normal, y los rayos quedan en el mismo plano', 'El ángulo de reflexión es el doble del de incidencia', 'El rayo reflejado sale perpendicular a la superficie', 'n₁ · sen θ₁ = n₂ · sen θ₂'],
        'θᵢ = θᵣ, medidos desde la <b>normal</b> (no desde la superficie), con el rayo incidente, el reflejado y la normal en un mismo plano. La última opción es la ley de Snell, de la refracción.', PRAC),
    una('¿Qué es el índice de refracción de un medio?', ['*n = c / v: cuántas veces más lenta va la luz en ese medio que en el vacío (n ≥ 1)', 'n = v / c, siempre menor que 1', 'El ángulo con el que se desvía la luz', 'La frecuencia de la luz en ese medio'],
        'n = c/v. En el vacío n = 1; en el agua 1,33; en el vidrio ≈ 1,5. Cuanto mayor es n, más lenta va la luz.', PRAC),
    vf('Cuando la luz pasa de un medio a otro de mayor índice de refracción, el rayo se acerca a la normal.', True,
       'Por Snell, n₁ sen θ₁ = n₂ sen θ₂: si n₂ > n₁, sen θ₂ < sen θ₁ y el ángulo refractado es menor (se acerca a la normal).', PRAC),
    vf('Al pasar del aire al vidrio, la frecuencia de la luz cambia.', False,
       'La <b>frecuencia</b> la impone la fuente y no cambia. Cambian la velocidad (v = c/n) y la longitud de onda (λ = v/f).', PRAC),
    una('¿Cuándo hay reflexión interna total?', ['*Cuando la luz va de un medio de mayor índice a uno de menor índice y el ángulo de incidencia supera el ángulo crítico', 'Cuando la luz va de un medio de menor índice a uno de mayor índice', 'Siempre que la luz incide de manera perpendicular', 'Cuando el ángulo de incidencia es menor que el crítico'],
        'Solo puede pasar yendo de mayor a menor n (por ejemplo, del vidrio al aire). En el ángulo crítico el refractado sale a 90°: sen θc = n₂/n₁. Si se supera, toda la luz se refleja.', PRAC),
    num('¿Cuál es el ángulo crítico para la luz que va del vidrio (<b>n = 1,5</b>) al aire?', f'θc = {r("41,8")}°',
        'sen θc = n₂/n₁ = 1/1,5 = 0,667 → <b>θc = 41,8°</b>. Si la luz llega a la cara con más de 41,8°, se refleja toda.', PRAC),
    una('¿Por qué la luz no se escapa de una fibra óptica, aunque la fibra esté curvada?', ['*Porque se refleja por reflexión interna total: el núcleo tiene mayor índice que el revestimiento y la luz llega a la pared con un ángulo mayor que el crítico', 'Porque la fibra está espejada por dentro', 'Porque el revestimiento absorbe la luz que sale', 'Porque la luz viaja en línea recta y nunca toca las paredes'],
        'Es la aplicación más importante de la RIT: el núcleo (n mayor) y el revestimiento (n menor) hacen que la luz rebote sin pérdidas a lo largo de kilómetros. Se usa en comunicaciones y en endoscopios.', PRAC),
    una('En los prismáticos y los periscopios se usan prismas de vidrio de 45°–90°–45° en lugar de espejos. ¿Por qué?', ['*La luz entra perpendicular, llega a la hipotenusa a 45°, más que el ángulo crítico del vidrio (≈ 42°), y se refleja toda: refleja mejor que un espejo', 'Porque el prisma separa los colores', 'Porque es más barato que un espejo', 'Porque la luz se refracta a 90°'],
        'Con 45° > θc ≈ 41,8° hay reflexión interna total: se refleja el 100 % de la luz y la superficie no se raya ni se oxida como un espejo. Desvía la luz 90° (o 180° usando las dos caras).', PRAC),
    num(f'Un bloque de vidrio está sumergido en agua (n = 1,33). Un rayo entra por la cara de arriba con <b>45°</b> de incidencia y llega a la cara lateral derecha justo en el ángulo crítico (reflexión interna total). ¿Cuál es el índice del vidrio?',
        f'n_vidrio ≈ {r("1,63")}',
        f'1) Cara de arriba (Snell): 1,33 · sen 45° = n · sen θr → n · sen θr = 0,940.<br>2) La cara lateral es perpendicular a la de arriba: el ángulo de incidencia ahí es θc = 90° − θr.<br>'
        f'3) Ángulo crítico (vidrio → agua): n · sen θc = 1,33 → n · cos θr = 1,33.<br>4) Sumando los cuadrados: n² = 0,940² + 1,33² = 2,653 → <b>n = {c(N_VID, 2)}</b> (θr = {c(TR_VID, 1)}°, θc = {c(TC_VID, 1)}°).<br>Con un índice mayor también habría RIT: 1,63 es el mínimo.', EJ),
    una('¿Cómo es la imagen en un espejo plano?', ['*Virtual, derecha, del mismo tamaño y a la misma distancia detrás del espejo', 'Real, invertida y del mismo tamaño', 'Virtual, invertida y más chica', 'Real, derecha y más grande'],
        'Los rayos reflejados parecen salir de un punto detrás del espejo (imagen virtual), a la misma distancia que el objeto y del mismo tamaño. Solo se invierte izquierda-derecha.', PRAC),
    una('En un espejo esférico de radio R, ¿dónde está el foco?', ['*A la mitad del radio: f = R/2', 'En el centro de curvatura: f = R', 'Al doble del radio: f = 2R', 'Depende de la distancia del objeto'],
        'Los rayos paralelos al eje se reflejan pasando por el foco, a f = R/2 del vértice. La ecuación de los espejos y de las lentes delgadas es 1/s + 1/s\' = 1/f.', PRAC),
    num('Una lente convergente tiene <b>f = 10 cm</b>. Se pone un objeto a <b>30 cm</b>. ¿Dónde se forma la imagen y cómo es?',
        f's\' = {r("15")} cm; aumento m = −0,5: real, invertida y de la mitad del tamaño',
        '1/s + 1/s\' = 1/f → 1/s\' = 1/10 − 1/30 = 2/30 → <b>s\' = 15 cm</b> (positiva: imagen real, del otro lado de la lente).<br>m = −s\'/s = −15/30 = <b>−0,5</b>: invertida y de la mitad del tamaño.', PRAC),
    una('Si un objeto está entre el foco y una lente convergente, la imagen es…', ['*Virtual, derecha y más grande (así funciona una lupa)', 'Real, invertida y más chica', 'Real, invertida y más grande', 'No se forma imagen'],
        'Con s < f, 1/s\' = 1/f − 1/s < 0: la imagen es virtual (del mismo lado que el objeto), derecha y aumentada. Es la lupa.', PRAC),
]))

U.append(('Cinemática', 'Gráficos x–t y v–t, MRU y MRUV, encuentro, caída libre, tiro y movimiento circular', [
    num('Dos atletas corren en sentidos contrarios por una pista recta. A arranca en <b>−35 m</b> con <b>4,25 m/s</b> y B arranca en <b>45 m</b> con <b>3,75 m/s</b> (hacia A). Planteá las ecuaciones y calculá cuándo y dónde se encuentran.',
        f'x_A = −35 + 4,25 t; x_B = 45 − 3,75 t → t = {r("10")} s, x = {r("7,5")} m',
        '1) MRU: x = x₀ + v·t. A va hacia +x: x_A = −35 + 4,25 t. B va hacia −x: x_B = 45 − 3,75 t.<br>2) Se encuentran cuando x_A = x_B: −35 + 4,25 t = 45 − 3,75 t → 8 t = 80 → <b>t = 10 s</b>.<br>3) x = −35 + 4,25 · 10 = <b>7,5 m</b> (y con B: 45 − 37,5 = 7,5 ✓).', T1),
    num('Sobre un carrete de <b>15 cm</b> de radio se enrolla hilo a <b>0,75 m/s</b> constante. Calculá: a) la frecuencia; b) las rpm; c) los metros enrollados en 33,3̂ s; d) la aceleración centrípeta de un punto de la periferia.',
        f'a) f = {r("0,80")} Hz (ω = 5 rad/s); b) {r("47,7")} rpm; c) {r("25")} m; d) a_c = {r("3,75")} m/s²',
        f'ω = v/r = 0,75/0,15 = <b>5 rad/s</b>.<br>a) f = ω/2π = 5/2π = <b>{c(F_CAR, 3)} Hz</b>.<br>b) rpm = f · 60 = <b>{c(RPM_CAR, 1)} rpm</b>.<br>c) L = v · t = 0,75 · 33,3̂ = <b>25 m</b>.<br>d) a_c = v²/r = 0,75²/0,15 = <b>3,75 m/s²</b> (o ω²·r = 25 · 0,15).', T1),
    num('Un auto va a <b>72 km/h</b> y ve un obstáculo <b>50 m</b> adelante. a) ¿Cómo deben ser los sentidos de la velocidad y la aceleración para que frene? b) Ecuaciones. c) ¿Cuál es la aceleración mínima para no chocar?',
        f'a) Opuestos; b) x = 20 t − ½ a t², v = 20 − a t; c) a = {r("4")} m/s² en contra del movimiento (frena en 5 s)',
        '72 km/h = 72/3,6 = 20 m/s.<br>a) Para frenar, la aceleración tiene que ser <b>opuesta</b> a la velocidad.<br>b) MRUV: x = 20 t − ½ a t²; v = 20 − a t.<br>c) Frena justo en 50 m: v² = v₀² − 2 a d → 0 = 400 − 2 a · 50 → <b>a = 4 m/s²</b> (a = −4 m/s² con el eje en el sentido del movimiento). Tarda t = 20/4 = 5 s.<br>d) El gráfico x–t es una parábola que llega a 50 m en t = 5 s con tangente horizontal (v = 0).', T2),
    num('Una bolita rueda horizontalmente y cae desde una plataforma de <b>2,75 m</b> de alto. ¿Con qué velocidad v₀ tiene que salir para caer a <b>2,00 m</b> de la base? Escribí la ecuación de la trayectoria (g = 9,8 m/s²).',
        f'v₀ = {r("2,67")} m/s; y = 2,75 − 0,6875 x²',
        f'1) Ecuaciones (origen en la base): x = v₀ t; y = 2,75 − 4,9 t².<br>2) Llega al piso (y = 0): t = √(2·2,75/9,8) = {c(T_BOL, 3)} s.<br>3) v₀ = x/t = 2,00/{c(T_BOL, 3)} = <b>{c(V0_BOL, 2)} m/s</b>.<br>'
        f'4) Trayectoria: t = x/v₀ → y = 2,75 − g x²/(2 v₀²) = <b>2,75 − 0,6875 x²</b> (una parábola).', T2),
    num('El gráfico v–t de un móvil: <b>20 m/s</b> constante de 0 a 5 s; sube en línea recta hasta <b>40 m/s</b> en t = 10 s; baja en línea recta hasta <b>0</b> en t = 14 s. a) ¿Cuánto vale la aceleración en t = 3 s, 7 s y 12 s? b) ¿Qué distancia recorrió de 0 a 14 s?',
        f'a) {r("0")}; {r("4")} m/s²; {r("−10")} m/s². b) {r("330")} m',
        'La aceleración es la pendiente del gráfico v–t: a(3) = 0; a(7) = (40 − 20)/5 = <b>4 m/s²</b>; a(12) = (0 − 40)/4 = <b>−10 m/s²</b>.<br>'
        'La distancia es el área bajo la curva: 20·5 + (20 + 40)/2·5 + 40·4/2 = 100 + 150 + 80 = <b>330 m</b>.<br>v(t): 20 en [0,5]; 20 + 4(t − 5) en [5,10]; 40 − 10(t − 10) en [10,14].', EJ,
        img='quiz/img/fisica1/grafico-v-t.png'),
    una('En un gráfico posición–tiempo, ¿qué representa la pendiente de la recta tangente en un instante?', ['*La velocidad instantánea', 'La aceleración', 'La distancia recorrida', 'El tiempo transcurrido'],
        'v = dx/dt: la pendiente de x(t). Pendiente constante → MRU; pendiente cero (máximo o mínimo) → v = 0; pendiente negativa → se mueve hacia −x.', PRAC),
    una('En un gráfico velocidad–tiempo, ¿qué representa el área bajo la curva?', ['*El desplazamiento', 'La aceleración', 'La velocidad media', 'La fuerza'],
        'Δx = ∫v dt: el área bajo v(t). Si v es negativa en algún tramo, esa área resta en el desplazamiento (pero suma en la distancia recorrida). La pendiente de v(t) es la aceleración.', PRAC),
    una('En un movimiento curvo, ¿qué hace cada componente de la aceleración?', ['*La tangencial cambia el módulo de la velocidad; la centrípeta (normal) cambia su dirección y apunta al centro de curvatura', 'La tangencial cambia la dirección; la centrípeta cambia el módulo', 'Las dos cambian solo el módulo', 'La centrípeta solo existe si la rapidez cambia'],
        'a = a_t + a_c. a_t = dv/dt, tangente a la trayectoria: acelera o frena. a_c = v²/R, perpendicular (hacia el centro): curva. En un MRU las dos son cero; en un MRUV solo hay a_t; en un MCU solo a_c.', PRAC),
    vf('En un movimiento circular uniforme la aceleración es cero, porque la rapidez es constante.', False,
       'La rapidez es constante, pero la <b>dirección</b> de la velocidad cambia todo el tiempo: hay aceleración centrípeta a_c = v²/R = ω²R, hacia el centro.', PRAC),
    una('En un tiro oblicuo (sin rozamiento con el aire), en el punto de altura máxima…', ['*La velocidad vertical es cero, la horizontal sigue siendo v₀·cos θ y la aceleración es g hacia abajo', 'La velocidad y la aceleración son cero', 'La velocidad es cero y la aceleración es g', 'La aceleración es cero porque el cuerpo se detiene'],
        'En x es un MRU (vₓ = v₀ cos θ siempre); en y es un MRUV con a = −g. Arriba solo se anula v_y: el cuerpo sigue moviéndose en x y la aceleración sigue siendo g.', PRAC),
    una('Si se dispara desde el piso y se vuelve al mismo nivel, ¿con qué ángulo se logra el mayor alcance (sin aire)?', ['*45°', '30°', '60°', '90°'],
        'R = v₀² · sen(2θ) / g, máximo cuando sen(2θ) = 1 → θ = 45°. Para llegar más lejos con el mismo ángulo hay que aumentar v₀ (o disparar desde más alto). 30° y 60° dan el mismo alcance.', PRAC),
    una('Arrojás una piedra hacia arriba. La fuerza gravitatoria actúa sobre la piedra…', ['*En todos los puntos de la trayectoria, también en el más alto', 'En todos los puntos menos en el más alto', 'En ningún punto de la trayectoria', 'Solo mientras baja'],
        'El peso (m g) actúa siempre. En el punto más alto la velocidad es cero, pero la aceleración sigue siendo g hacia abajo: por eso la piedra empieza a bajar.', T17),
    una('Si se suelta una pelota de tenis y una bola de hierro desde la misma altura (sin rozamiento con el aire)…', ['*Llegan al mismo tiempo: las dos caen con la misma aceleración g', 'Llega primero la de hierro, porque pesa más', 'Llega primero la de tenis', 'Depende de la altura'],
        'En caída libre todos los cuerpos caen con a = g ≈ 9,8 m/s², sin importar la masa: y = y₀ − ½ g t².', PRAC),
    modelo('Escribí las ecuaciones cinemáticas generales. ¿Por qué se llaman así? ¿Sirven si la aceleración varía con el tiempo? ¿Y si es nula?',
           'x = x₀ + v₀ t + ½ a t² · v = v₀ + a t · v² = v₀² + 2 a (x − x₀). Valen para cualquier movimiento con <b>aceleración constante</b> (MRUV, caída libre, cada eje del tiro oblicuo). Si a varía con el tiempo, no: hay que integrar (v = ∫a dt, x = ∫v dt). Si a = 0 sí: quedan v = v₀ y x = x₀ + v t (MRU).',
           'Se llaman «generales» porque de ellas salen los casos particulares: con a = 0 el MRU, con a = −g la caída libre y el tiro vertical, y aplicadas a cada eje, el tiro oblicuo.', T18),
    num('Un móvil tiene este gráfico x–t: A(0 s; 1 m), B(1; 1), C(3; 7), D(4,5; 9) que es un máximo, E(6; 7), F(9; 2) y G(12; 2), con rectas en AB, BC, EF y FG y curva en CDE. Calculá la velocidad media en AB, DE y BG y la velocidad en D.',
        f'v_AB = {r("0")}; v_DE = {r("−1,33")} m/s; v_BG = {r("0,09")} m/s; en D, v = {r("0")}',
        'v media = Δx/Δt.<br>AB: (1 − 1)/(1 − 0) = <b>0</b> (reposo).<br>DE: (7 − 9)/(6 − 4,5) = <b>−1,33 m/s</b>.<br>BG: (2 − 1)/(12 − 1) = <b>0,09 m/s</b>.<br>'
        'En D la tangente es horizontal: <b>v = 0</b>. Tramos: AB reposo; BC uniforme (3 m/s); CD desacelerado; DE acelerado hacia −x; EF uniforme (−1,67 m/s); FG reposo.', T22B),
]))

U.append(('Leyes de Newton', 'Las tres leyes, diagrama de cuerpo libre, rozamiento, planos inclinados y dinámica del movimiento circular', [
    num('Tres carritos unidos por cuerdas: <b>m₁ = 9 kg</b>, <b>m₂ = 5 kg</b> y <b>m₃ = 2 kg</b>. Se tira del carrito 3 con <b>F = 16 N</b> horizontal, sin rozamiento. Calculá la aceleración y las tensiones de las cuerdas 1–2 y 2–3.',
        f'a = {r("1")} m/s²; T₁₂ = {r("9")} N; T₂₃ = {r("14")} N',
        '1) Los tres se mueven juntos: F = (m₁ + m₂ + m₃) a → a = 16/16 = <b>1 m/s²</b>.<br>2) La cuerda 1–2 solo arrastra al carrito 1: T₁₂ = m₁ a = <b>9 N</b>.<br>3) La cuerda 2–3 arrastra a los carritos 1 y 2: T₂₃ = (m₁ + m₂) a = <b>14 N</b>.<br>Control con el carrito 3: F − T₂₃ = m₃ a → 16 − 14 = 2 · 1 ✓.', T1),
    num('Un bloque de <b>15 kg</b> baja acelerado por un plano inclinado <b>30°</b> y actúa una fuerza de rozamiento de <b>30 N</b>. Calculá la aceleración y el coeficiente de rozamiento (g = 9,8 m/s²).',
        f'a = {r("2,9")} m/s²; μ = {r("0,24")}',
        f'DCL: peso P = m g = 147 N (vertical), normal N (perpendicular al plano), rozamiento f = 30 N (hacia arriba del plano).<br>Eje del plano: m g sen 30° − f = m a → 73,5 − 30 = 15 a → <b>a = 2,9 m/s²</b>.<br>'
        f'Eje perpendicular: N = m g cos 30° = {c(N_BLQ, 1)} N.<br>μ = f/N = 30/{c(N_BLQ, 1)} = <b>{c(MU_BLQ, 3)}</b>.', T2),
    modelo('Escribí la segunda ley de Newton, explicá qué dice y por qué es tan importante, y da un ejemplo con un bloque en una pendiente.',
           'ΣF = m · a. La fuerza neta sobre un cuerpo le produce una aceleración en su misma dirección, proporcional a la fuerza e inversamente proporcional a la masa (la masa mide la inercia). Es la base de la dinámica: conociendo las fuerzas se obtiene la aceleración y, con la cinemática, todo el movimiento. Ejemplo: un bloque en una pendiente de ángulo θ sin rozamiento. DCL: peso y normal. En el eje del plano: m g sen θ = m a → a = g sen θ; en el perpendicular: N = m g cos θ.',
           'Con rozamiento, en el eje del plano queda m g sen θ − μ N = m a.', T1),
    modelo('Escribí la segunda ley de Newton, explicá qué dice y da un ejemplo de su uso con un objeto que gira con MCU.',
           'ΣF = m · a. En un MCU la aceleración es centrípeta (a_c = v²/R, hacia el centro), así que la fuerza neta también apunta al centro: ΣF = m v²/R. Ejemplo: una piedra atada a una cuerda que gira en un plano horizontal: la tensión es la fuerza centrípeta, T = m v²/R. Si se corta la cuerda, sale por la tangente (primera ley).',
           '«Fuerza centrípeta» no es una fuerza nueva: es la resultante de las que hay (tensión, normal, rozamiento, peso) en la dirección al centro.', T2),
    una('¿Qué dice la primera ley de Newton (inercia)?', ['*Si la fuerza neta es cero, el cuerpo sigue en reposo o en movimiento rectilíneo uniforme', 'Si la fuerza neta es cero, el cuerpo se detiene', 'Toda fuerza tiene una reacción igual y opuesta', 'La fuerza es proporcional a la velocidad'],
        'Sin fuerza neta no hay aceleración: la velocidad no cambia (ni en módulo ni en dirección). Para mantener un MRU no hace falta ninguna fuerza neta.', PRAC),
    una('¿Es posible que un cuerpo se mueva si la suma de las fuerzas sobre él es nula? ¿Y que esté quieto con fuerzas actuando?', ['*Sí a las dos: con ΣF = 0 puede moverse en MRU, y puede estar quieto si las fuerzas se anulan', 'No a las dos', 'Sí a la primera y no a la segunda', 'No a la primera y sí a la segunda'],
        'ΣF = 0 significa a = 0, no v = 0: puede ir en MRU. Y un libro sobre la mesa tiene peso y normal, pero se anulan y queda quieto.', T18),
    vf('El peso de un libro apoyado en una mesa y la normal que le hace la mesa son un par de acción y reacción.', False,
       'Actúan sobre el <b>mismo</b> cuerpo (el libro), así que no son un par de acción y reacción (esos actúan sobre cuerpos distintos). La reacción del peso es la fuerza con que el libro atrae a la Tierra; la de la normal, la fuerza que el libro hace sobre la mesa.', PRAC),
    una('Sobre el rozamiento, ¿qué es correcto?', ['*El estático vale lo que haga falta hasta μₛ·N; el cinético vale μₖ·N, y normalmente μₖ < μₛ', 'El rozamiento siempre vale μ·N, aunque el cuerpo esté quieto', 'El rozamiento depende del área de contacto', 'El cinético es mayor que el estático máximo'],
        'Quieto: fₛ ≤ μₛ N (se ajusta a la fuerza aplicada). Deslizando: fₖ = μₖ N. Por eso cuesta más arrancar a mover un mueble que mantenerlo en movimiento.', PRAC),
    num('Un bloque baja por un plano inclinado <b>37°</b> con <b>velocidad constante</b>. ¿Cuánto vale el coeficiente de rozamiento cinético?',
        f'μₖ = tg 37° ≈ {r("0,75")}',
        'Velocidad constante → a = 0 → ΣF = 0.<br>Eje del plano: m g sen 37° = fₖ = μₖ N. Eje perpendicular: N = m g cos 37°.<br>μₖ = sen 37°/cos 37° = <b>tg 37° ≈ 0,75</b> (no depende de la masa).<br>Si el bloque estaba sostenido por una soga y quieto, la resultante también era cero, con la tensión hacia arriba del plano.', T18),
    una('Un objeto de masa m gira atado a una cuerda (péndulo cónico) con rapidez constante. ¿Cuál es la fuerza neta?', ['*Horizontal, hacia el centro de la circunferencia, de módulo m v²/R', 'Cero, porque la rapidez es constante', 'Vertical hacia abajo: es el peso', 'Hacia afuera: es la fuerza centrífuga'],
        'Actúan el peso y la tensión. La componente vertical de la tensión equilibra el peso (T cos β = m g) y la horizontal es la fuerza neta, centrípeta: T sen β = m v²/R. No existe una «fuerza centrífuga» en el DCL.', T22B),
    num('Un auto de masa m toma una curva peraltada sin rozamiento, de radio <b>R = 50 m</b> y peralte <b>β = 15°</b>. ¿A qué rapidez puede tomarla sin derrapar?',
        f'v = √(R g tg β) = {r("11,5")} m/s ≈ 41 km/h',
        'DCL: peso (vertical) y normal (perpendicular a la ruta). La resultante es horizontal, hacia el centro.<br>Vertical: N cos β = m g. Horizontal: N sen β = m v²/R.<br>Dividiendo: tg β = v²/(R g) → v = √(R g tg β) = √(50 · 9,8 · 0,268) = <b>11,5 m/s</b>. No depende de la masa. (En el teórico 2022 se pide en letras: v = √(R g tg β).)', PRAC),
    num('En una máquina de Atwood (polea y cuerda sin masa) cuelgan <b>m₁ = 2 kg</b> y <b>m₂ = 3 kg</b>. Calculá la aceleración del sistema y la tensión (g = 9,8 m/s²).',
        f'a = {r("1,96")} m/s²; T = {r("23,5")} N',
        'm₂ baja y m₁ sube. Segunda ley para cada uno:<br>m₁: T − m₁ g = m₁ a.<br>m₂: m₂ g − T = m₂ a.<br>Sumando: a = (m₂ − m₁) g/(m₁ + m₂) = 1 · 9,8/5 = <b>1,96 m/s²</b>.<br>T = m₁ (g + a) = 2 · 11,76 = <b>23,5 N</b>.', PRAC),
    num('Dos cajas en reposo sobre hielo (sin rozamiento): <b>m₁ = 12 kg</b> y <b>m₂ = 30 kg</b>, pegadas. Se empuja la caja 1 con <b>50 N</b>, de modo que empuja a la 2. ¿Cuánto vale la aceleración y la fuerza entre las cajas?',
        f'a = {r("1,19")} m/s²; fuerza de contacto = {r("35,7")} N',
        f'Juntas: F = (m₁ + m₂) a → a = 50/42 = <b>{c(A_CAJAS, 2)} m/s²</b>.<br>Caja 2: la única fuerza horizontal es la que le hace la 1: F₁₂ = m₂ a = 30 · 1,19 = <b>{c(F_CONT, 1)} N</b>.<br>Caja 1: 50 − F₂₁ = 12 · 1,19 → F₂₁ = 35,7 N (acción y reacción).', T22A),
    una('¿Quién ejerce la fuerza normal que dibujamos en el DCL de un cuerpo apoyado? ¿Es siempre igual al peso?', ['*La superficie de apoyo, perpendicular a ella; no siempre vale lo mismo que el peso', 'La Tierra; siempre es igual al peso', 'El propio cuerpo; siempre es igual al peso', 'La superficie; siempre es igual al peso'],
        'La normal la hace la superficie que sostiene al cuerpo, perpendicular a ella. Vale lo que haga falta para que el cuerpo no la atraviese: en un plano inclinado N = m g cos θ; si lo empujás hacia abajo es mayor; si tirás de él hacia arriba, menor; en un ascensor que acelera hacia arriba, N = m (g + a).', T17),
    una('¿Cuál es la diferencia entre masa y peso?', ['*La masa mide la inercia (kg) y no cambia; el peso es la fuerza con que la Tierra atrae al cuerpo, P = m g (N)', 'Son lo mismo, en unidades distintas', 'El peso no cambia y la masa depende de g', 'La masa se mide en newton y el peso en kilogramos'],
        'En la Luna la masa es la misma, pero el peso es unas seis veces menor. 1 N = 1 kg · m/s².', PRAC),
]))

U.append(('Trabajo y energía', 'Trabajo de una fuerza, energía cinética, teorema trabajo–energía, potencia y energía mecánica', [
    modelo('¿Qué es el trabajo W en física? ¿Cómo se define matemáticamente? ¿En qué unidades se mide en el SI? ¿Puede ser negativo?',
           'El trabajo de una fuerza mide la energía que transfiere al cuerpo al desplazarlo. Para una fuerza constante: W = F · d · cos θ (θ: ángulo entre la fuerza y el desplazamiento); en general, W = ∫F · dr. Se mide en <b>joule</b> (1 J = 1 N · m). Sí, puede ser negativo: cuando la fuerza tiene una componente opuesta al desplazamiento (θ > 90°), como el rozamiento, que le saca energía al cuerpo.',
           'Si θ = 90° (la normal, la fuerza centrípeta) el trabajo es cero. Si no hay desplazamiento, tampoco hay trabajo.', T1),
    modelo('¿Qué es la energía cinética? ¿Cómo se define? ¿En qué unidades se mide en el SI? ¿Puede ser negativa?',
           'Es la energía que tiene un cuerpo por estar en movimiento: K = ½ m v². Se mide en <b>joule</b>. No puede ser negativa: la masa es positiva y v² nunca es negativa (vale cero si el cuerpo está quieto).',
           'Se relaciona con el trabajo por el teorema trabajo–energía: W_neto = ΔK.', T2),
    vf('Un gimnasta sostiene inmóvil una pesa de 100 kg sobre su cabeza: está haciendo trabajo mecánico sobre la pesa.', False,
       'W = F · d · cos θ y no hay desplazamiento (d = 0): <b>W = 0</b>, ni del gimnasta ni de la gravedad. Se cansa porque sus músculos gastan energía química, pero eso no es trabajo mecánico sobre la pesa.', T18),
    una('Un hombre empuja un auto con fuerza pero no logra moverlo ni un milímetro. ¿Qué fuerzas hacen trabajo?', ['*Ninguna: no hay desplazamiento, así que el trabajo del hombre, del peso y de la normal es cero', 'Solo el hombre', 'El hombre y el peso', 'Solo la normal'],
        'Sin desplazamiento no hay trabajo de ninguna fuerza. Además, el peso y la normal son perpendiculares a cualquier desplazamiento horizontal: aunque el auto se moviera, no harían trabajo.', T22A),
    vf('La energía cinética puede ser negativa, pero la energía potencial gravitatoria no.', False,
       'Es al revés: K = ½ m v² ≥ 0 siempre. U = m g h depende del nivel de referencia que se elige como h = 0: si el cuerpo está por debajo, U es negativa. Lo que importa físicamente son las diferencias de U.', T18),
    una('¿Qué dice el teorema del trabajo y la energía cinética?', ['*El trabajo de la fuerza neta es igual a la variación de la energía cinética: W_neto = ½ m v_f² − ½ m v_i²', 'El trabajo de cada fuerza es igual a la energía cinética final', 'La energía cinética siempre se conserva', 'El trabajo es igual a la variación de la energía potencial'],
        'Si el trabajo neto es positivo el cuerpo acelera; si es negativo (por ejemplo, frenando con rozamiento) pierde energía cinética. Ejemplo: un auto que frena: el rozamiento hace trabajo negativo y K baja hasta cero.', T22B),
    una('Un skater sube y baja en una rampa (medio caño) y la única fuerza que hace trabajo es el peso. ¿Qué pasa con su energía?', ['*Arriba la potencial es máxima y la cinética cero; abajo la cinética es máxima; la energía mecánica se mantiene constante', 'La energía cinética es la misma en todos los puntos', 'La energía mecánica es máxima abajo', 'La energía potencial es máxima abajo'],
        'E = K + U = constante. Se va pasando energía de potencial (arriba, donde se frena) a cinética (abajo, donde va más rápido) y al revés.', T22A),
    num('Un estudiante sube lentamente una piedra de <b>20 kg</b> hasta <b>3 m</b> de altura y después la piedra rueda hasta abajo. a) ¿Qué trabajo hace el estudiante? b) ¿Y el peso al subir? c) ¿Con qué energía cinética llega abajo (solo actúa el peso)?',
        f'a) {r("588")} J; b) {r("−588")} J; c) {r("588")} J',
        'a) Subiéndola despacio, la fuerza del estudiante equilibra el peso: W = m g h = 20 · 9,8 · 3 = <b>588 J</b>.<br>b) El peso apunta al revés del desplazamiento: W = <b>−588 J</b>.<br>'
        'c) Arriba: U = m g h = 588 J, K = 0. Abajo: U = 0 y, como E se conserva, <b>K = 588 J</b>. (En el teórico 2022 se pide en letras: W = m g h, W_peso = −m g h, E = m g h.)', PRAC),
    una('¿Qué es la potencia?', ['*El trabajo hecho por unidad de tiempo: P = W/t = F · v, en watt (J/s)', 'La fuerza por la distancia', 'La energía total de un cuerpo', 'El trabajo hecho por unidad de distancia'],
        'Dos motores pueden hacer el mismo trabajo; el más potente lo hace en menos tiempo. 1 W = 1 J/s.', PRAC),
    una('Si la fuerza varía con la posición, ¿cómo se calcula su trabajo con el gráfico F(x)?', ['*Es el área bajo la curva F(x) entre la posición inicial y la final', 'Es la pendiente de la curva', 'Es la fuerza máxima por la distancia', 'No se puede calcular'],
        'W = ∫F dx = área bajo F(x). Ejemplo: el resorte, F = k x: el área es un triángulo, W = ½ k x².', PRAC),
    num('Sobre un bloque de <b>2 kg</b>, quieto en un piso sin rozamiento, se aplica una fuerza horizontal de <b>10 N</b> a lo largo de <b>4 m</b>. ¿Con qué velocidad termina? (Usá el teorema trabajo–energía.)',
        f'v = {r("6,32")} m/s',
        'W_neto = F · d = 10 · 4 = 40 J (el peso y la normal no hacen trabajo).<br>W_neto = ΔK → 40 = ½ · 2 · v² → v² = 40 → <b>v = 6,32 m/s</b>.', PRAC),
    num('Se suelta un cuerpo desde <b>5 m</b> de altura. Sin rozamiento, ¿con qué velocidad llega al piso?',
        f'v = √(2 g h) = {r("9,9")} m/s',
        'Se conserva la energía mecánica: m g h = ½ m v² → v = √(2 · 9,8 · 5) = <b>9,9 m/s</b>. No depende de la masa (igual que en caída libre).', PRAC),
    una('Un cuerpo gira con MCU atado a una cuerda. ¿Qué trabajo hace la tensión en una vuelta?', ['*Cero: la tensión es perpendicular a la velocidad en todo momento', 'Positivo, porque mantiene el movimiento', 'Negativo, porque apunta hacia el centro', 'Depende del radio'],
        'W = F · d · cos 90° = 0 en cada tramo. Por eso en un MCU la energía cinética no cambia: la rapidez es constante.', PRAC),
]))


GLOSARIO = [
    dict(t='Apreciación', sig='resolución', que='La mínima división que se puede leer en un instrumento. Si todas las medidas dan igual, el error es la apreciación.', re=r'apreciaci|calibre', i=True),
    dict(t='Error del promedio', sig='E', que='E = σ/√N, con σ = √(Σd²/N) el error cuadrático medio y dᵢ = xᵢ − x̄. El resultado se informa x̄ ± E.', re=r'valor medio|promedio|Σd|arandela', i=True),
    dict(t='Error relativo', que='Δx/x (o en %, Δx/x · 100). En productos y cocientes se suman los errores relativos; en sumas y restas, los absolutos.', re=r'relativ|incerteza|ancho|área con', i=True),
    dict(t='Índice de refracción', sig='n', que='n = c/v: cuántas veces más lenta va la luz en el medio. Vacío 1; agua 1,33; vidrio ≈ 1,5.', re=r'índice|refracci', i=True),
    dict(t='Ley de Snell', que='n₁ · sen θ₁ = n₂ · sen θ₂, con los ángulos medidos desde la normal.', re=r'snell|refracci|vidrio', i=True),
    dict(t='Ángulo crítico', sig='θc', que='sen θc = n₂/n₁ (con n₁ > n₂). Con incidencias mayores hay reflexión interna total.', re=r'crític|interna total|fibra|prisma', i=True),
    dict(t='Ecuación de lentes y espejos', que='1/s + 1/s\' = 1/f; aumento m = −s\'/s. En un espejo esférico f = R/2.', re=r'lente|espejo', i=True),
    dict(t='MRU y MRUV', que='MRU: x = x₀ + v t. MRUV: x = x₀ + v₀ t + ½ a t²; v = v₀ + a t; v² = v₀² + 2 a Δx.', re=r'ecuaci|MRU|encuentr|frena|atleta|ecuacion', i=True),
    dict(t='Tiro horizontal y oblicuo', que='En x, MRU: x = v₀ₓ t. En y, MRUV con a = −g: y = y₀ + v₀ᵧ t − ½ g t². La trayectoria es una parábola.', re=r'tiro|bolita|altura máxima|alcance|plataforma', i=True),
    dict(t='Movimiento circular', sig='MCU', que='ω = v/r [rad/s]; f = ω/2π [Hz]; rpm = f · 60; T = 1/f; a_c = v²/r = ω² r, hacia el centro.', re=r'MCU|circular|carrete|rpm|centrípet|gira', i=True),
    dict(t='Gráficos x–t y v–t', que='Pendiente de x(t) = velocidad. Pendiente de v(t) = aceleración. Área bajo v(t) = desplazamiento.', re=r'gráfico', i=True),
    dict(t='Diagrama de cuerpo libre', sig='DCL', que='El cuerpo solo, con todas las fuerzas que actúan sobre él (peso, normal, tensión, rozamiento, aplicadas). Después se plantea ΣF = m a en cada eje.', re=r'DCL|diagrama de cuerpo|plano|cuerda|tensi|carrito|caja|Atwood', i=True),
    dict(t='Plano inclinado', que='Con los ejes sobre el plano: componente del peso a lo largo P sen θ, perpendicular P cos θ; N = m g cos θ si no hay otras fuerzas perpendiculares.', re=r'inclinad|pendiente|plano|peralt', i=True),
    dict(t='Rozamiento', que='Estático: fₛ ≤ μₛ N. Cinético: fₖ = μₖ N, opuesto al deslizamiento.', re=r'rozamiento|fricci', i=True),
    dict(t='Trabajo', sig='W', que='W = F · d · cos θ [J]. Positivo si la fuerza ayuda al movimiento, negativo si se opone, cero si es perpendicular o no hay desplazamiento.', re=r'trabajo', i=True),
    dict(t='Energía cinética y potencial', que='K = ½ m v² (nunca negativa). U = m g h (depende de la referencia). Resorte: U = ½ k x². E = K + U se conserva si solo trabajan el peso y los resortes.', re=r'energ', i=True),
    dict(t='Potencia', sig='P', que='P = W/t = F · v, en watt (1 W = 1 J/s).', re=r'potencia', i=True),
]


def armar():
    secs = [seccion(*s) for s in U]
    return {'fisica1-1er-parcial': dict(
        titulo='Física 1 · 1º parcial',
        descripcion='Mediciones y errores, óptica, cinemática, leyes de Newton y trabajo y energía: los problemas y las preguntas del 1º parcial 1K13 2023 y de otros años, con la resolución.',
        secciones=secs, glosario=GLOSARIO)}


# ───────────────────────── Los parciales resueltos (PDF) ─────────────────────────
CSS = CSS_BASE + """
.cab { background: linear-gradient(120deg, #1e3a8a, #0e7490); }
h2 { background: #1e3a8a; }
.enun b.t { color: #1e3a8a; }
.dos { flex-wrap: nowrap; }
.dos > div { flex: 1 1 0; min-width: 0; }
pre.cuenta { white-space: pre-wrap; }
.dos pre.cuenta { font-size: 8.2pt; }
.enun { break-inside: avoid; }
.nota { font-size: 8.6pt; color: #475569; }
.teo { border-left: 3pt solid #0e7490; padding: 2pt 0 2pt 10pt; margin: 6pt 0; }
table.med { margin: 4pt auto; } table.med td:nth-child(3n+1), table.med th:nth-child(3n+1) { border-left: 2px solid #94a3b8; }
"""


def enun(titulo, items, extra=''):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    return f'<div class="enun"><b class="t">{titulo}</b>{extra}<ol type="a">{lis}</ol></div>'


def doc_1k13():
    h = f'''<div class="cab"><small>Física 1 · 1º parcial · 1K13 · 2023</small><h1>Temas 1 y 2 resueltos</h1>
      <p>Tres problemas (cinemática, movimiento circular y dinámica) y dos preguntas de teoría por tema, paso a paso</p></div>
    <p class="tip">Cómo es el parcial: tres problemas y dos preguntas teóricas cortas (segunda ley de Newton y trabajo o energía cinética). Se usa g = 9,8 m/s². Conviene escribir siempre las ecuaciones con letras y reemplazar al final.</p>
    <h2>Tema 1 · Problema 1 · Encuentro de dos atletas (MRU)</h2>
    {enun('Dos atletas corren en sentido contrario sobre una pista recta. A arranca en −35 m y B en 45 m (respecto de la marca de 0 m). Corren con rapidez constante: A a 4,25 m/s y B a 3,75 m/s.',
          ['Plantear las ecuaciones de movimiento de ambos corredores.', 'Calcular la posición del encuentro.', 'Calcular el instante en que ocurre el encuentro.', 'Graficar esquemáticamente la posición en función del tiempo de ambos corredores en un mismo gráfico.'])}
    {img(fig_atletas(), '86%')}
    <h3>a) Ecuaciones</h3><div class="paso">Eje x hacia la derecha. A va hacia +x y B hacia −x (su velocidad es negativa). MRU: x = x₀ + v·t.</div>
    <pre class="cuenta">x_A(t) = −35 m + 4,25 m/s · t
x_B(t) =  45 m − 3,75 m/s · t</pre>
    <h3>c) Instante del encuentro</h3><div class="paso">Se encuentran cuando están en el mismo lugar: x_A = x_B.</div>
    <pre class="cuenta">−35 + 4,25 t = 45 − 3,75 t  →  8 t = 80  →  t = 10 s</pre>
    <h3>b) Posición del encuentro</h3>
    <pre class="cuenta">x = −35 + 4,25 · 10 = 7,5 m        (control: 45 − 3,75 · 10 = 7,5 m ✓)</pre>
    <div class="paso"><span class="res">t = 10 s · x = 7,5 m</span></div>
    <h3>d) Gráfico x–t</h3><div class="paso">Dos rectas: la de A sube (pendiente +4,25) y la de B baja (pendiente −3,75). Se cortan en el encuentro.</div>
    {img(fig_xt_atletas(), '62%')}

    <h2>Tema 1 · Problema 2 · Carrete (movimiento circular)</h2>
    {enun('Sobre un carrete de 15 cm de radio se arrolla hilo a una velocidad lineal (tangencial) constante de 0,75 m/s. Calcular:',
          ['La frecuencia con que gira el carrete.', 'Las rpm a las que gira el carrete.', 'Los metros de hilo enrollados cada 33,3̂ s.', 'La aceleración centrípeta que sufre un punto de la periferia del carrete.'])}
    <div class="dos"><div>
    <div class="paso">Pasamos el radio a metros: r = 0,15 m. Primero la velocidad angular:</div>
    <pre class="cuenta">ω = v / r = 0,75 / 0,15 = 5 rad/s</pre>
    <h3>a) Frecuencia</h3><pre class="cuenta">f = ω / 2π = 5 / 2π = {c(F_CAR, 3)} Hz ≈ 0,8 Hz</pre>
    <h3>b) rpm</h3><pre class="cuenta">rpm = f · 60 = {c(RPM_CAR, 2)} rpm</pre>
    </div><div>{img(fig_carrete(), '100%')}</div></div>
    <h3>c) Hilo enrollado en 33,3̂ s</h3><div class="paso">El hilo entra a la velocidad tangencial: L = v · t.</div>
    <pre class="cuenta">L = 0,75 m/s · 33,33… s = 25 m</pre>
    <h3>d) Aceleración centrípeta</h3>
    <pre class="cuenta">a_c = v² / r = 0,75² / 0,15 = 3,75 m/s²       (o ω² · r = 25 · 0,15 = 3,75 m/s²)</pre>
    <div class="paso"><span class="res">f ≈ 0,80 Hz · 47,7 rpm · 25 m · a_c = 3,75 m/s²</span></div>

    <h2>Tema 1 · Problema 3 · Tres carritos (segunda ley de Newton)</h2>
    {enun('Las masas de los carritos son m₁ = 9 kg, m₂ = 5 kg y m₃ = 2 kg, y la fuerza horizontal aplicada al carrito 3 es F = 16 N. Despreciando el rozamiento y la inercia por la rotación de las ruedas, calcular:',
          ['La aceleración de los tres carritos.', 'La fuerza que realiza la cuerda que une el carro 1 y 2.', 'La fuerza que realiza la cuerda que une el carro 2 y 3.'])}
    {img(fig_carritos(), '90%')}
    <h3>a) Aceleración</h3><div class="paso">Los tres se mueven juntos. Tomando el sistema completo, las tensiones son internas y se cancelan:</div>
    <pre class="cuenta">F = (m₁ + m₂ + m₃) · a  →  a = 16 N / 16 kg = 1 m/s²</pre>
    <h3>b) Cuerda 1–2</h3><div class="paso">DCL del carrito 1: la única fuerza horizontal es T₁₂.</div>
    <pre class="cuenta">T₁₂ = m₁ · a = 9 · 1 = 9 N</pre>
    <h3>c) Cuerda 2–3</h3><div class="paso">DCL de los carritos 1 y 2 juntos (o del 2: T₂₃ − T₁₂ = m₂ a):</div>
    <pre class="cuenta">T₂₃ = (m₁ + m₂) · a = 14 · 1 = 14 N
Control con el carrito 3:  F − T₂₃ = m₃ · a  →  16 − 14 = 2 · 1 ✓</pre>
    <div class="paso"><span class="res">a = 1 m/s² · T₁₂ = 9 N · T₂₃ = 14 N</span></div>

    <h2>Tema 1 · Pregunta 4 · Segunda ley de Newton</h2>
    <div class="enun">Escribir la segunda ley de Newton, explicar qué dice y por qué es tan importante; dar un ejemplo de su uso en un bloque en una pendiente.</div>
    <div class="teo"><b>ΣF = m · a.</b> La fuerza neta (la suma vectorial de todas las fuerzas) produce una aceleración en su misma dirección, proporcional a la fuerza e inversamente proporcional a la masa, que mide la inercia del cuerpo.
    <br>Es importante porque es la base de la dinámica: si se conocen las fuerzas, se obtiene la aceleración y, con las ecuaciones de la cinemática, todo el movimiento. Con ΣF = 0 se recupera la primera ley (reposo o MRU).
    <br><b>Ejemplo:</b> un bloque en una pendiente de ángulo θ, sin rozamiento. Fuerzas: el peso P = m g y la normal N. Con un eje a lo largo del plano y otro perpendicular:
    <br>eje del plano: m g sen θ = m a → a = g sen θ · eje perpendicular: N − m g cos θ = 0 → N = m g cos θ.
    <br>Con rozamiento: m g sen θ − μ N = m a.</div>

    <h2>Tema 1 · Pregunta 5 · Trabajo</h2>
    <div class="enun">¿Qué es el trabajo W en física (su interpretación física)? ¿Cómo se define matemáticamente? ¿En qué unidades se mide en el SI? ¿Puede ser negativo? ¿Por qué?</div>
    <div class="teo">El trabajo de una fuerza mide la energía que esa fuerza le transfiere a un cuerpo al desplazarlo.
    <br><b>Fuerza constante:</b> W = F · d · cos θ, con θ el ángulo entre la fuerza y el desplazamiento. <b>En general:</b> W = ∫ F · dr (el área bajo la curva F(x)).
    <br><b>Unidad:</b> joule, 1 J = 1 N · m.
    <br><b>Sí, puede ser negativo:</b> cuando la fuerza tiene una componente opuesta al desplazamiento (90° &lt; θ ≤ 180°, cos θ &lt; 0). Por ejemplo, el rozamiento: le quita energía al cuerpo. Si θ = 90° (la normal, una fuerza centrípeta) o no hay desplazamiento, W = 0.</div>

    <h2>Tema 2 · Problema 1 · Auto que frena (MRUV)</h2>
    {enun('Un auto viaja en línea recta por una ruta a 72 km/h cuando observa un obstáculo delante de él a 50 m.',
          ['¿Cómo deben ser los sentidos de los vectores aceleración y velocidad para que el auto frene?', 'Plantear las ecuaciones de movimiento del automóvil.', '¿Cuál es la aceleración mínima que debe imprimirse al automóvil para no chocar con el obstáculo?', 'Graficar la situación calculada en un gráfico posición vs. tiempo.'])}
    <div class="paso">Unidades: 72 km/h = 72 / 3,6 = 20 m/s.</div>
    <h3>a) Sentidos</h3><div class="paso">Para que frene, la aceleración tiene que tener <b>sentido opuesto</b> a la velocidad (si tuvieran el mismo sentido, aceleraría).</div>
    <h3>b) Ecuaciones (eje x en el sentido del movimiento, a = módulo de la desaceleración)</h3>
    <pre class="cuenta">x(t) = 20 t − ½ a t²
v(t) = 20 − a t</pre>
    <h3>c) Aceleración mínima</h3><div class="paso">La mínima es la que lo detiene justo en 50 m (v = 0 en x = 50 m). Sin el tiempo:</div>
    <pre class="cuenta">v² = v₀² − 2 a d  →  0 = 20² − 2 · a · 50  →  a = 400 / 100 = 4 m/s²
Tiempo hasta frenar:  0 = 20 − 4 t  →  t = 5 s     (control: x(5) = 100 − 50 = 50 m ✓)</pre>
    <div class="paso"><span class="res">a = 4 m/s² opuesta a la velocidad (a = −4 m/s² con el eje del movimiento)</span></div>
    <h3>d) Gráfico x–t</h3><div class="paso">Una parábola cóncava hacia abajo que arranca con pendiente 20 m/s y llega a 50 m en t = 5 s con pendiente cero (v = 0).</div>
    {img(fig_frenado(), '58%')}

    <h2>Tema 2 · Problema 2 · Bolita que cae de una plataforma (tiro horizontal)</h2>
    {enun('Una pequeña bolita rueda horizontalmente con una rapidez v₀ y cae desde la parte superior de una plataforma de 2,75 m de alto. Se pide:',
          ['Plantear las ecuaciones de movimiento de la bolita.', '¿Cuál será la velocidad v₀ si queremos que la bolita caiga a los 2,00 m de la base de la plataforma?', 'Escribir la ecuación de la trayectoria de la bolita y graficarla.'])}
    <div class="dos"><div>
    <h3>a) Ecuaciones (origen al pie de la plataforma)</h3><div class="paso">En x, MRU; en y, caída libre desde 2,75 m (sale horizontal: v₀ᵧ = 0).</div>
    <pre class="cuenta">x(t) = v₀ · t
y(t) = 2,75 − ½ · 9,8 · t² = 2,75 − 4,9 t²
vₓ = v₀       v_y = −9,8 t</pre>
    <h3>b) Velocidad v₀</h3><div class="paso">Primero el tiempo de caída (y = 0), después v₀ con el alcance:</div>
    <pre class="cuenta">0 = 2,75 − 4,9 t²  →  t = √(2,75/4,9) = {c(T_BOL, 3)} s
v₀ = x / t = 2,00 / {c(T_BOL, 3)} = {c(V0_BOL, 2)} m/s</pre>
    </div><div>{img(fig_bolita(), '100%')}</div></div>
    <h3>c) Trayectoria</h3><div class="paso">Se despeja t de x(t) y se reemplaza en y(t):</div>
    <pre class="cuenta">t = x / v₀  →  y = 2,75 − g x² / (2 v₀²) = 2,75 − 0,6875 x²     (0 ≤ x ≤ 2 m)</pre>
    <div class="paso">Es una parábola con vértice en (0; 2,75). Control: con x = 2, y = 2,75 − 0,6875 · 4 = 0 ✓. <span class="res">v₀ = 2,67 m/s</span></div>

    <h2>Tema 2 · Problema 3 · Bloque en un plano inclinado con rozamiento</h2>
    {enun('Un bloque de 15 kg cae acelerado por un plano inclinado de 30°. Sabiendo que está actuando sobre el bloque una fuerza de rozamiento de 30 N, se pide (considerar g = 9,8 m/s²):',
          ['Realizar el diagrama de cuerpo libre del bloque.', 'Calcular la aceleración con la que cae el bloque.', 'Calcular el coeficiente de rozamiento entre el bloque y el piso de la pendiente.'])}
    <div class="dos"><div>
    <h3>a) Diagrama de cuerpo libre</h3><div class="paso">Tres fuerzas: el <b>peso</b> P = m g = 147 N (vertical, hacia abajo), la <b>normal</b> N (perpendicular al plano) y el <b>rozamiento</b> f = 30 N (paralelo al plano, hacia arriba, porque el bloque baja).
    Ejes: x a lo largo del plano (hacia abajo), y perpendicular. El peso se descompone en P sen 30° (a lo largo) y P cos 30° (perpendicular).</div>
    </div><div>{img(fig_plano(), '100%')}</div></div>
    <h3>b) Aceleración</h3>
    <pre class="cuenta">Eje x:  m g sen 30° − f = m a  →  15 · 9,8 · 0,5 − 30 = 15 a  →  73,5 − 30 = 15 a  →  a = 2,9 m/s²</pre>
    <h3>c) Coeficiente de rozamiento</h3>
    <pre class="cuenta">Eje y:  N − m g cos 30° = 0  →  N = 15 · 9,8 · 0,866 = {c(N_BLQ, 1)} N
f = μ · N  →  μ = 30 / {c(N_BLQ, 1)} = {c(MU_BLQ, 3)}</pre>
    <div class="paso"><span class="res">a = 2,9 m/s² · μ ≈ 0,24</span></div>

    <h2>Tema 2 · Pregunta 4 · Segunda ley de Newton y MCU</h2>
    <div class="enun">Escribir la segunda ley de Newton, explicar qué dice y por qué es tan importante; dar un ejemplo de su uso en un objeto que gira con un MCU.</div>
    <div class="teo"><b>ΣF = m · a</b> (lo que dice y por qué importa: igual que en el tema 1).
    <br><b>Ejemplo con MCU:</b> en un movimiento circular uniforme la rapidez es constante, pero la velocidad cambia de dirección: hay aceleración centrípeta a_c = v²/R = ω² R, dirigida al centro. Por la segunda ley, la fuerza neta también apunta al centro: <b>ΣF = m v²/R</b>.
    <br>Una piedra atada a una cuerda que gira en un plano horizontal: la tensión es la fuerza neta, T = m v²/R. Un auto en una curva plana: el rozamiento hace de fuerza centrípeta, f = m v²/R. Si la fuerza desaparece (se corta la cuerda), el cuerpo sale por la tangente (primera ley).</div>

    <h2>Tema 2 · Pregunta 5 · Energía cinética</h2>
    <div class="enun">¿Qué es la energía cinética (su interpretación física)? ¿Cómo se define matemáticamente? ¿En qué unidades se mide en el SI? ¿Puede ser negativa? ¿Por qué?</div>
    <div class="teo">Es la energía que tiene un cuerpo por estar en movimiento: la capacidad de hacer trabajo por su velocidad.
    <br><b>Definición:</b> K = ½ m v². <b>Unidad:</b> joule (J = kg · m²/s²).
    <br><b>No puede ser negativa:</b> la masa es positiva y v² ≥ 0; vale cero solo si el cuerpo está quieto.
    <br>Se relaciona con el trabajo por el teorema trabajo–energía: el trabajo de la fuerza neta es igual a la variación de la energía cinética, W_neto = ΔK.</div>
    '''
    return h


def doc_otros():
    filas = ''.join(f'<tr><td>{i}</td><td>{c(x, 2)}</td><td>{c(d, 3)}</td><td>{c(d * d, 6)}</td></tr>' for i, (x, d) in enumerate(zip(ARANDELA, DES_AR), 1))
    h = f'''<div class="cab"><small>Física 1 · 1º parcial · otros años</small><h1>Parcial de ejemplo y teóricos resueltos</h1>
      <p>Un parcial práctico (mediciones, óptica y cinemática) y los teóricos 2017, 2018 y 2022, con las respuestas</p></div>
    <p class="tip">Los teóricos de 2022 piden dibujar diagramas de cuerpo libre y explicar con palabras: acá están las respuestas que alcanzan para el parcial. Ojo: según lo que avisó la cátedra en 2023, en la U4 no hay preguntas de fuerza gravitatoria y en la U5 no entran las fuerzas conservativas y no conservativas.</p>

    <h2>Parcial de ejemplo · Problema 1 · Mediciones</h2>
    {enun('Considere los conjuntos de valores obtenidos en la medición del espesor de una arandela (en mm). Exprese el resultado de la medición para cada conjunto de valores.',
          ['1,65; 1,77; 1,54; 1,79; 1,58; 1,72.', '1,67; 1,67; 1,67; 1,67; 1,67; 1,67.'])}
    <h3>a) Seis valores distintos</h3>
    <div class="dos"><div><table><tr><th>i</th><th>xᵢ [mm]</th><th>dᵢ = xᵢ − x̄</th><th>dᵢ²</th></tr>{filas}
    <tr><th>Σ</th><td>10,05</td><td>0</td><td>{c(SD2_AR, 5)}</td></tr></table></div><div>
    <div class="paso">1) Valor medio. 2) Desvío de cada medida respecto del medio y su cuadrado (la suma de los desvíos da 0: sirve de control). 3) Error cuadrático medio σ y error del promedio E.</div>
    <div class="paso">El error se informa con una cifra significativa y el valor medio se redondea a la misma posición decimal.</div></div></div>
    <pre class="cuenta">x̄ = Σxᵢ / N = 10,05 / 6 = 1,675 mm
σ = √(Σd² / N) = √({c(SD2_AR, 5)} / 6) = {c(SIG_AR, 4)} mm
E = σ / √N = {c(SIG_AR, 4)} / √6 = {c(E_AR, 4)} mm ≈ 0,04 mm</pre>
    <div class="paso"><span class="res">x = (1,68 ± 0,04) mm</span> · error relativo E/x̄ ≈ 2,3 %</div>
    <div class="nota">Se usan las fórmulas del laboratorio de la cátedra: σ = √(Σd²/N) y E = σ/√N.</div>
    <h3>b) Seis valores iguales</h3>
    <div class="paso">Todos los desvíos son cero, así que σ = 0 y E = 0. Pero una medición nunca tiene error cero: queda la <b>apreciación del instrumento</b>, que se ve en los datos (dos decimales: 0,01 mm). <span class="res">x = (1,67 ± 0,01) mm</span></div>

    <h2>Parcial de ejemplo · Problema 2 · Bloque de vidrio sumergido (reflexión interna total)</h2>
    <div class="enun">La figura muestra un bloque de vidrio sumergido en agua (n<sub>agua</sub> = 1,33). ¿Cuál es el índice de refracción n<sub>vidrio</sub> del bloque de vidrio, si para un ángulo de incidencia de 45° resulta una reflexión interna total en la superficie lateral derecha?</div>
    <div class="dos"><div>
    <h3>Cara de arriba (agua → vidrio): Snell</h3>
    <pre class="cuenta">1,33 · sen 45° = n · sen θr
n · sen θr = 0,9405</pre>
    <h3>Cara lateral (vidrio → agua): ángulo crítico</h3>
    <div class="paso">Las dos caras son perpendiculares, así que el rayo llega a la lateral con θ = 90° − θr. En el ángulo crítico:</div>
    <pre class="cuenta">n · sen(90° − θr) = 1,33
n · cos θr = 1,33</pre>
    <h3>Juntando las dos (sen² + cos² = 1)</h3>
    <pre class="cuenta">n² = 0,9405² + 1,33² = 2,653
n = {c(N_VID, 3)}
θr = {c(TR_VID, 1)}°     θc = {c(TC_VID, 1)}°</pre>
    </div><div>{img(fig_vidrio(), '100%')}</div></div>
    <div class="paso"><span class="res">n<sub>vidrio</sub> ≈ 1,63</span> Es el valor mínimo: con un índice mayor el ángulo crítico es menor y también hay RIT.</div>

    <h2>Parcial de ejemplo · Problema 3 · Gráfico velocidad–tiempo</h2>
    {enun('El gráfico corresponde a la velocidad en función del tiempo de un cuerpo en movimiento rectilíneo: 20 m/s de 0 a 5 s, sube en línea recta hasta 40 m/s en t = 10 s y baja en línea recta hasta 0 en t = 14 s.',
          ['Escriba la velocidad como función del tiempo v(t) (una expresión para cada tramo continuo: [0,5]; [5,10] y [10,14]).', '¿Cuánto vale la aceleración del móvil para t = 3 s, t = 7 s y t = 12 s?', '¿Cuánto vale la distancia total recorrida por el móvil en el intervalo [0,14]?', 'Sabiendo que la posición en t = 3 s es x = 0 m, grafique la posición como función del tiempo en el intervalo [0,14].'])}
    <h3>a) v(t) por tramos (pendiente = aceleración)</h3>
    <pre class="cuenta">[0, 5]:   v = 20 m/s                  (a = 0)
[5, 10]:  v = 20 + 4 (t − 5)          (a = 20/5 = 4 m/s²)
[10, 14]: v = 40 − 10 (t − 10)        (a = −40/4 = −10 m/s²)</pre>
    <div class="dos"><div>
    <h3>b) Aceleraciones</h3>
    <pre class="cuenta">a(3) = 0
a(7) = 4 m/s²
a(12) = −10 m/s²</pre>
    <h3>c) Distancia: área bajo v(t)</h3>
    <pre class="cuenta">20·5 + (20 + 40)/2·5 + 40·4/2
= 100 + 150 + 80 = 330 m</pre>
    </div><div>{img(fig_vt_ej(), '100%')}</div></div>
    <h3>d) Posición (con x(3) = 0)</h3>
    <pre class="cuenta">[0, 5]:   x = 20 (t − 3)                       x(0) = −60 m, x(5) = 40 m
[5, 10]:  x = 40 + 20 (t − 5) + 2 (t − 5)²      x(10) = 190 m
[10, 14]: x = 190 + 40 (t − 10) − 5 (t − 10)²   x(14) = 270 m</pre>
    <div class="paso">Recta en el primer tramo, parábola cóncava hacia arriba en el segundo (acelera) y cóncava hacia abajo en el tercero (frena), que termina con tangente horizontal (v = 0). Control: 270 − (−60) = 330 m ✓.</div>
    {img(fig_xt_ej(), '62%')}

    <h2>Teórico 2018 · Tema único</h2>
    <div class="enun"><b class="t">Tema a desarrollar: disparo de proyectiles</b>Vectores posición y velocidad en 2D (en los puntos importantes de la trayectoria), ángulo de disparo, altura máxima y alcance horizontal; cómo alcanzar un objetivo más lejano; deducción de la ecuación de la trayectoria; vector aceleración en componentes tangencial y centrípeta. Ejemplo a explicar: disparo desde una altura.</div>
    <div class="teo">El movimiento se separa en dos ejes independientes: en x un <b>MRU</b> y en y un <b>MRUV</b> con a = −g.
    <pre class="cuenta">r(t) = (x₀ + v₀ cos θ · t ; y₀ + v₀ sen θ · t − ½ g t²)
v(t) = (v₀ cos θ ; v₀ sen θ − g t)         a = (0 ; −g)</pre>
    <b>Puntos importantes:</b> al salir, v = v₀ con ángulo θ; en la altura máxima v_y = 0 y la velocidad es solo horizontal (v₀ cos θ); al volver al nivel de salida, la rapidez es v₀ otra vez, con ángulo −θ.
    <br><b>Altura máxima</b> (v_y = 0): t = v₀ sen θ/g → h_máx = v₀² sen² θ/(2g). <b>Alcance</b> (mismo nivel): R = v₀² sen(2θ)/g, máximo con θ = 45°. Para llegar más lejos: más v₀, un ángulo más cercano a 45° o disparar desde más alto.
    <br><b>Trayectoria:</b> de x = v₀ cos θ · t se despeja t y se reemplaza en y: y = y₀ + x · tg θ − g x²/(2 v₀² cos² θ): una parábola.
    <br><b>Aceleración:</b> siempre g hacia abajo, pero se puede descomponer en una tangencial (cambia la rapidez: frena al subir y acelera al bajar) y una centrípeta (curva la trayectoria). En la altura máxima la tangencial es cero y g es toda centrípeta.
    <br><b>Disparo desde una altura h</b> (horizontal): x = v₀ t, y = h − ½ g t²; llega al piso en t = √(2h/g) y a x = v₀ √(2h/g). Es el problema de la bolita del tema 2 de 2023.</div>
    <h3>1 · Ecuaciones cinemáticas generales</h3>
    <div class="teo">x = x₀ + v₀ t + ½ a t² · v = v₀ + a t · v² = v₀² + 2 a Δx. Se llaman generales porque de ellas salen todos los casos con aceleración constante: con a = 0 el MRU, con a = −g la caída libre y el tiro vertical, y aplicadas a cada eje el tiro oblicuo. <b>Si la aceleración varía con el tiempo no sirven</b>: hay que integrar (v = ∫ a dt, x = ∫ v dt). <b>Si la aceleración es nula, sí</b>: quedan v = v₀ y x = x₀ + v t.</div>
    <h3>2 · Objeto que gira con velocidad angular constante, colgado de un hilo (péndulo cónico)</h3>
    <div class="dos"><div><div class="teo">DCL: el <b>peso</b> (vertical) y la <b>tensión</b> del hilo. La fuerza neta no es cero aunque la rapidez sea constante: es <b>horizontal, hacia el centro</b> de la circunferencia, F_neta = m ω² R = m v²/R. Vertical: T cos β = m g; horizontal: T sen β = m v²/R. No se dibuja «fuerza centrífuga».</div></div><div>{img(fig_pendulo_conico(), '90%')}</div></div>
    <h3>3 · Bloque en un plano de 37°, sostenido por una soga; después se corta la soga</h3>
    <div class="teo"><b>Quieto con la soga:</b> peso, normal y tensión (hacia arriba del plano). Resultante <b>cero</b>: T = m g sen 37° (si no hay rozamiento), N = m g cos 37°.
    <br><b>Se corta la soga y baja con velocidad constante:</b> peso, normal y rozamiento cinético (hacia arriba del plano). Como v es constante, a = 0 y la resultante <b>también es cero</b>: f = m g sen 37° y N = m g cos 37°, de donde μₖ = tg 37° ≈ 0,75.</div>
    <h3>4 · ¿Puede moverse un cuerpo con ΣF = 0? ¿Puede no moverse con fuerzas actuando?</h3>
    <div class="teo">Sí a las dos. ΣF = 0 implica a = 0, no v = 0: el cuerpo puede moverse con MRU (primera ley). Y un cuerpo puede estar quieto con fuerzas actuando si se anulan entre sí (un libro sobre la mesa: peso y normal).</div>
    <h3>5 · Gimnasta que sostiene inmóvil una pesa de 100 kg</h3>
    <div class="teo">No hace trabajo mecánico sobre la pesa, y la gravedad tampoco: no hay desplazamiento (W = F · d · cos θ con d = 0). Se cansa porque sus músculos consumen energía química, pero eso no es trabajo sobre la pesa.</div>
    <h3>6 · ¿Puede ser negativa la energía cinética? ¿Y la potencial gravitatoria?</h3>
    <div class="teo">La cinética no: K = ½ m v² ≥ 0. La potencial gravitatoria sí: U = m g h depende de dónde se ponga h = 0, y un cuerpo por debajo de esa referencia tiene U negativa. Lo que tiene sentido físico son las <b>diferencias</b> de energía potencial.</div>

    <h2>Teórico 2017 · lo que no estaba en el de 2018</h2>
    <div class="paso">El teórico 2017 del 1T1 es casi igual al de 2018 (el tiro oblicuo, las ecuaciones cinemáticas, el péndulo cónico, el bloque en el plano, el gimnasta y la energía). Estas dos preguntas son nuevas:</div>
    <h3>4 · ¿Quién ejerce la fuerza normal que dibujamos en el DCL de un cuerpo apoyado? ¿Es siempre igual al peso? Ejemplo</h3>
    <div class="teo">La ejerce la <b>superficie de apoyo</b>, perpendicular a ella. <b>No</b> es siempre igual al peso: vale lo que haga falta para que el cuerpo no atraviese la superficie. En un plano inclinado N = m g cos θ; si empujás el cuerpo contra el piso, N es mayor que el peso; si tirás de él hacia arriba con una cuerda inclinada, menor; en un ascensor que acelera hacia arriba, N = m (g + a). Además, peso y normal no son acción y reacción (actúan sobre el mismo cuerpo).</div>
    <h3>6 · Arrojás una piedra hacia arriba; la fuerza gravitatoria actúa sobre la piedra: a) en todos los puntos; b) en todos menos en el más alto; c) en ninguno</h3>
    <div class="teo"><b>a) En todos los puntos de la trayectoria.</b> En el punto más alto la velocidad es cero, pero el peso sigue actuando y la aceleración sigue siendo g hacia abajo: por eso empieza a bajar.</div>

    <h2>Teórico 2022 · Tema 1</h2>
    <h3>1 · Gráfico posición–tiempo de un movimiento rectilíneo</h3>
    <div class="enun">El gráfico x–t sube desde 0 hasta un máximo de unos 160 m en t = 15 s, baja hasta unos 50 m y queda plano. Se pide completar lo que pregunta el dibujo, decir en cada intervalo si el movimiento es uniforme, acelerado o desacelerado, y estimar la velocidad instantánea en t = 15 s.</div>
    {img(fig_t1_2022(), '82%')}
    <div class="teo">La <b>pendiente</b> del gráfico x–t es la velocidad.
    <br>• Al aumentar la pendiente, la velocidad <b>aumenta</b> (acelerado). • Pendiente constante: velocidad <b>constante</b> (uniforme). • Al disminuir la pendiente, la velocidad <b>disminuye</b> (desacelerado). • En el máximo la pendiente es cero: <b>v = 0</b>. • Con pendiente negativa la velocidad es <b>negativa</b>: vuelve hacia el origen, primero cada vez más rápido (acelerado) • y al aplanarse la curva la velocidad <b>tiende a cero</b> (desacelerado). • Al final, recta horizontal: el móvil está <b>en reposo</b>.
    <br><b>c)</b> t = 15 s es el máximo: <b>v ≈ 0</b> (tangente horizontal).</div>
    <h3>2 · Dos cajas en reposo sobre hielo, empujadas con 50 N</h3>
    <div class="enun">m₂ = 30 kg y m₁ = 12 kg, pegadas, sobre hielo (sin rozamiento). Se aplica F = 50 N sobre la caja 1, que empuja a la 2. Dibujar el DCL de cada caja y plantear las leyes de Newton.</div>
    <div class="teo"><b>Caja 1:</b> F = 50 N, la fuerza de contacto que le hace la caja 2 (F₂₁, opuesta a F), su peso P₁ y la normal N₁. <b>Caja 2:</b> la fuerza de contacto F₁₂ (en el sentido de F), P₂ y N₂.
    <pre class="cuenta">Caja 1:  F − F₂₁ = m₁ a       N₁ − m₁ g = 0
Caja 2:  F₁₂ = m₂ a           N₂ − m₂ g = 0          |F₁₂| = |F₂₁| (acción y reacción)
Sumando: a = F / (m₁ + m₂) = 50 / 42 = {c(A_CAJAS, 2)} m/s²     F₁₂ = 30 · {c(A_CAJAS, 2)} = {c(F_CONT, 1)} N</pre></div>
    <h3>3 · El automovilista que empuja el auto sin moverlo</h3>
    <div class="teo">No hace trabajo: el auto no se desplaza (d = 0). El peso y la normal tampoco: no hay desplazamiento y, además, son perpendiculares a cualquier movimiento horizontal (cos 90° = 0).</div>
    <h3>4 · Skater en una rampa, solo con la fuerza gravitatoria</h3>
    <div class="teo">En los puntos altos (donde se detiene un instante) la energía potencial es <b>máxima</b> y la cinética es <b>cero</b>. Abajo la potencial es <b>mínima</b> y la cinética <b>máxima</b>. Como solo trabaja el peso, la energía mecánica E = K + U es <b>constante</b> en todos los puntos: lo que pierde de una la gana de la otra.</div>
    <h3>5 · Auto en una curva peraltada, sin fricción</h3>
    <div class="dos"><div><div class="teo">DCL: <b>peso</b> (vertical) y <b>normal</b> (perpendicular a la ruta, inclinada un ángulo β). Sí hay fuerza resultante: es <b>horizontal y hacia el centro</b> de la curva (la componente horizontal de la normal).
    <pre class="cuenta">Vertical:   N cos β = m g
Horizontal: N sen β = m v² / R
Dividiendo: tg β = v² / (R g)
v = √(R g tg β)</pre>
    Sin rozamiento es la única rapidez a la que puede tomar la curva sin derrapar (más rápido se iría hacia afuera; más lento, hacia adentro). No depende de la masa.</div></div><div>{img(fig_peralte(), '95%')}</div></div>

    <h2>Teórico 2022 · Tema 2</h2>
    <h3>1 · Gráfico x–t con los puntos A a G</h3>
    {img(fig_t2_2022(), '66%')}
    <div class="teo"><b>a) Velocidades medias</b> (Δx/Δt):
    <pre class="cuenta">AB: (1 − 1) / (1 − 0)   = 0
DE: (7 − 9) / (6 − 4,5) = −1,33 m/s
BG: (2 − 1) / (12 − 1)  = 0,09 m/s</pre>
    <b>b) Intervalos:</b> AB reposo · BC uniforme (v = 3 m/s) · CD desacelerado · DE acelerado (hacia −x) · EF uniforme (v = −1,67 m/s) · FG reposo.
    <br><b>c)</b> En D la tangente es horizontal: <b>v = 0</b>.</div>
    <h3>2 · Objeto de masa m que gira a una distancia R con rapidez v constante (péndulo cónico)</h3>
    <div class="teo">DCL: peso y tensión (como en el teórico 2018). La fuerza neta es <b>horizontal, hacia el centro</b> de la circunferencia, de módulo <b>m v²/R</b> (= m g tg β).</div>
    <h3>3 · Máquina de Atwood: DCL, segunda ley y aceleración</h3>
    <div class="dos"><div><div class="teo">Cada cuerpo tiene su peso (hacia abajo) y la tensión (hacia arriba); con polea y cuerda ideales, la tensión es la misma de los dos lados. Si m₂ &gt; m₁, m₂ baja y m₁ sube con la misma aceleración:
    <pre class="cuenta">m₁:  T − m₁ g = m₁ a
m₂:  m₂ g − T = m₂ a
Sumando:  a = (m₂ − m₁) g / (m₁ + m₂)
          T = 2 m₁ m₂ g / (m₁ + m₂)</pre></div></div><div>{img(fig_atwood(), '90%')}</div></div>
    <h3>4 · Teorema del trabajo y la energía cinética</h3>
    <div class="teo"><b>W_neto = ΔK = ½ m v_f² − ½ m v_i².</b> El trabajo de la fuerza neta sobre un cuerpo es igual a cuánto cambia su energía cinética: si es positivo el cuerpo acelera, si es negativo frena. Ejemplo: un auto que frena; el rozamiento hace un trabajo negativo igual a −½ m v_i² hasta que se detiene.</div>
    <h3>5 · El estudiante que sube una piedra de masa m hasta una altura h</h3>
    <div class="teo"><b>a)</b> Subiéndola a velocidad constante, la fuerza del estudiante equilibra el peso: W_est = <b>m g h</b> (positivo).
    <br><b>b)</b> El peso apunta al revés del desplazamiento: W_peso = <b>−m g h</b> al subir (y +m g h cuando la piedra rueda hacia abajo).
    <br><b>c)</b> En la cima: U = m g h, K = 0, E = m g h. Al llegar al piso (solo actúa el peso): U = 0, K = m g h, E = m g h. La energía mecánica se conserva mientras baja.</div>
    '''
    return h


# ───────────────────────── TP 1 de laboratorio resuelto (mediciones y errores) ─────────────────────────
# Las 30 medidas del diámetro y de la altura de un cilindro que tomó el grupo con calibre (apreciación 0,1 mm)
TP1_D = [50, 49.8, 49.9, 49.9, 50, 50, 50, 49.8, 49.8, 50, 50.1, 50, 50.1, 50, 49.9, 50, 50, 49.9, 50.1, 50, 50, 49.9, 49.8, 50, 50, 50, 50, 49.9, 50, 50]
TP1_H = [45, 44.9, 44.9, 44.8, 45, 45, 45, 44.9, 44.9, 44.9, 44.9, 44.8, 45, 44.9, 45, 45, 44.9, 44.9, 44.9, 44.9, 44.8, 44.9, 44.8, 44.9, 44.9, 45, 45, 44.9, 45, 44.9]
TP1_AP = 0.1


def estad(xs):
    n = len(xs); m = sum(xs) / n
    sd2 = sum((x - m) ** 2 for x in xs)
    sd = math.sqrt(sd2 / (n - 1)); e = sd / math.sqrt(n)
    return n, m, sd2, sd, e


def tp1_cuentas():
    d1, h1 = TP1_D[0], TP1_H[0]
    v1 = math.pi / 4 * d1 ** 2 * h1
    dv1 = v1 * (2 * TP1_AP / d1 + TP1_AP / h1)
    d2err = 2 * d1 * TP1_AP; area = math.pi / 4 * d1 ** 2; darea = math.pi / 4 * d2err
    nD, mD, s2D, sD, eD = estad(TP1_D); nH, mH, s2H, sH, eH = estad(TP1_H)
    v = math.pi / 4 * mD ** 2 * mH; dv = v * (2 * eD / mD + eH / mH)
    return dict(d1=d1, h1=h1, v1=v1, dv1=dv1, d2err=d2err, area=area, darea=darea, mD=mD, s2D=s2D, sD=sD, eD=eD, mH=mH, s2H=s2H, sH=sH, eH=eH, v=v, dv=dv)


def comprobar_tp1():
    k = tp1_cuentas()
    assert abs(sum(TP1_D) - 1498.9) < 1e-9 and abs(sum(TP1_H) - 1347.6) < 1e-9
    assert abs(k['mD'] - 49.9633) < 1e-4 and abs(k['s2D'] - 0.20967) < 1e-5 and abs(k['sD'] - 0.0850) < 1e-4 and abs(k['eD'] - 0.0155) < 1e-4
    assert abs(k['mH'] - 44.92) < 1e-9 and abs(k['s2H'] - 0.128) < 1e-9 and abs(k['sH'] - 0.0664) < 1e-4 and abs(k['eH'] - 0.0121) < 1e-4
    assert abs(k['v1'] - 88357.3) < 0.1 and abs(k['dv1'] - 549.8) < 0.1 and abs(k['area'] * TP1_H[0] - k['v1']) < 1e-6
    assert abs(k['area'] * TP1_AP + TP1_H[0] * k['darea'] - k['dv1']) < 1e-6
    assert abs(k['v'] - 88070.9) < 0.1 and abs(k['dv'] - 78.5) < 0.1


def fig_hist(xs, titulo, color):
    vals = sorted(set(xs)); cnt = [xs.count(v) for v in vals]
    s = Dib(300, 210); W0, H0, bw = 40, 170, 52
    top = max(cnt)
    s.linea((W0 - 6, H0), (W0 + len(vals) * (bw + 10) + 6, H0), color='#334155')
    for i, (v, c_) in enumerate(zip(vals, cnt)):
        x = W0 + i * (bw + 10); h = c_ / top * 130
        s.rect(x, H0 - h, bw, h, fondo=color, rx=2)
        s.texto(x + bw / 2, H0 - h - 6, str(c_), size=12)
        s.texto(x + bw / 2, H0 + 16, c(v, 1), size=11, peso=400)
    s.texto(150, 16, titulo, size=12)
    s.texto(150, 204, 'mm', size=10, peso=400, color='#475569')
    return s


def doc_tp1():
    k = tp1_cuentas()
    def fila_frec(xs, m):
        vals = sorted(set(xs)); out = ''
        for v in vals:
            f = xs.count(v); d = v - m
            out += f'<tr><td>{c(v, 1)}</td><td>{f}</td><td>{c(d, 3)}</td><td>{c(d * d, 5)}</td><td>{c(f * d * d, 5)}</td></tr>'
        return out
    tabla_med = '<tr>' + '<th>#</th><th>D</th><th>h</th>' * 3 + '</tr>' + ''.join(
        '<tr>' + ''.join(f'<td>{i + 1}</td><td>{c(TP1_D[i], 1)}</td><td>{c(TP1_H[i], 1)}</td>' for i in (r, r + 10, r + 20)) + '</tr>' for r in range(10))
    h = f"""<div class="cab"><small>Física 1 · Trabajo práctico de laboratorio 1</small><h1>Mediciones y errores · resuelto</h1>
      <p>Las dos partes del TP: medir un cilindro, propagar errores y hacer el tratamiento estadístico</p></div>
    <p class="tip">Las medidas son las que tomó el grupo con calibre (apreciación 0,1 mm). Si te toca hacer el TP, cambiá los números por los tuyos y seguí los mismos pasos. Este TP se entrega: no lo toma el parcial, pero sin él no se regulariza.</p>
    <h2>Parte 1 · Medir el cilindro y propagar errores</h2>
    <div class="enun">Medir 30 veces el diámetro D y la altura h de un cilindro, anotando el error de cada medición. Después: ¿hace falta propagar errores para calcular el volumen? Calcular el volumen con una sola medición, el error de D², el área de la tapa y el volumen con su error.</div>
    <h3>1 y 2) Las 30 mediciones, en mm (error de cada una: 0,1 mm)</h3>
    <table class="med">{tabla_med}</table>
    <h3>3) ¿Hace falta propagar errores para el volumen?</h3>
    <div class="paso">Sí. El volumen no se mide: se calcula con D y h (es una <b>medición indirecta</b>), y como D y h tienen incerteza, esa incerteza pasa al volumen.</div>
    <h3>4) Volumen con una sola medición</h3>
    <div class="paso">Con la primera: D = (50,0 ± 0,1) mm y h = (45,0 ± 0,1) mm. El error de una medición sola es la apreciación del instrumento.</div>
    <pre class="cuenta">V = π/4 · D² · h = π/4 · 50,0² · 45,0 = {c(k['v1'], 0)} mm³
ΔV/V = 2·ΔD/D + Δh/h = 2·0,1/50 + 0,1/45 = 0,0062
ΔV = {c(k['dv1'], 0)} mm³ ≈ 0,5·10³ mm³</pre>
    <div class="paso"><span class="res">V = (88,4 ± 0,5)·10³ mm³</span></div>
    <h3>5) Error de D² (potencia)</h3>
    <pre class="cuenta">Δ(D²) = 2·D·ΔD = 2 · 50,0 · 0,1 = {c(k['d2err'], 0)} mm²
D² = (2500 ± 10) mm²</pre>
    <h3>6) Área de la tapa (constante × medida)</h3>
    <pre class="cuenta">A = π/4 · D² = {c(k['area'], 1)} mm²
ΔA = π/4 · Δ(D²) = {c(k['darea'], 2)} mm²
A = (1963 ± 8) mm²</pre>
    <h3>7) Volumen = área × altura (producto)</h3>
    <pre class="cuenta">V = A · h = {c(k['v1'], 0)} mm³
ΔV = A·Δh + h·ΔA = 1963,5·0,1 + 45,0·7,85 = {c(k['dv1'], 0)} mm³</pre>
    <div class="paso">Da lo mismo que en el punto 4, como tiene que ser. <span class="res">V = (88,4 ± 0,5)·10³ mm³</span></div>
    <p class="nota">En el informe original del grupo se usaron los promedios y un error de 0,01 mm. Acá se hizo como pide la consigna: con una sola medición y la apreciación del calibre.</p>

    <h2>Parte 2 · Tratamiento estadístico</h2>
    <div class="enun">Con las mismas mediciones: media muestral, desvío estándar, error estándar de la media, el resultado de D y h con su error, el volumen con propagación, el histograma y si las mediciones se pueden mejorar.</div>
    <h3>1 y 2) Media muestral: x̄ = Σxᵢ / N</h3>
    <pre class="cuenta">D̄ = 1498,9 / 30 = {c(k['mD'], 3)} mm        h̄ = 1347,6 / 30 = {c(k['mH'], 3)} mm</pre>
    <h3>3) Desvíos dᵢ = xᵢ − x̄ y sus cuadrados (agrupados por valor)</h3>
    <div class="dos"><div><table><tr><th>D [mm]</th><th>veces</th><th>dᵢ</th><th>dᵢ²</th><th>veces·dᵢ²</th></tr>{fila_frec(TP1_D, k['mD'])}
      <tr><th colspan="4">Σdᵢ² =</th><td><b>{c(k['s2D'], 5)}</b></td></tr></table></div>
    <div><table><tr><th>h [mm]</th><th>veces</th><th>dᵢ</th><th>dᵢ²</th><th>veces·dᵢ²</th></tr>{fila_frec(TP1_H, k['mH'])}
      <tr><th colspan="4">Σdᵢ² =</th><td><b>{c(k['s2H'], 5)}</b></td></tr></table></div></div>
    <div class="paso">La suma de los desvíos da 0 (sirve de control).</div>
    <h3>4) Desvío estándar de la muestra: s = √(Σdᵢ² / (N − 1))</h3>
    <pre class="cuenta">s_D = √({c(k['s2D'], 5)} / 29) = {c(k['sD'], 3)} mm        s_h = √({c(k['s2H'], 3)} / 29) = {c(k['sH'], 3)} mm</pre>
    <h3>5 y 6) Error estándar de la media: E = s / √N</h3>
    <pre class="cuenta">E_D = {c(k['sD'], 3)} / √30 = {c(k['eD'], 4)} mm ≈ 0,02 mm        E_h = {c(k['sH'], 3)} / √30 = {c(k['eH'], 4)} mm ≈ 0,01 mm</pre>
    <h3>7) Resultado de cada medición</h3>
    <div class="paso"><span class="res">D = (49,96 ± 0,02) mm</span> &nbsp; <span class="res">h = (44,92 ± 0,01) mm</span></div>
    <h3>8, 9 y 10) Volumen con propagación de errores</h3>
    <div class="paso">Sí hay que propagar: el volumen se calcula con D y h, que tienen error.</div>
    <pre class="cuenta">V = π/4 · D̄² · h̄ = π/4 · {c(k['mD'], 3)}² · {c(k['mH'], 2)} = {c(k['v'], 0)} mm³
ΔV = V · (2·E_D/D̄ + E_h/h̄) = {c(k['v'], 0)} · (2·{c(k['eD'], 4)}/{c(k['mD'], 3)} + {c(k['eH'], 4)}/{c(k['mH'], 2)}) = {c(k['dv'], 0)} mm³</pre>
    <div class="paso"><span class="res">V = (88,07 ± 0,08)·10³ mm³ = (88,07 ± 0,08) cm³</span> · con 30 mediciones el error es unas 7 veces menor que con una sola.</div>
    <h3>11) Histogramas</h3>
    <div class="dos"><div>{img(fig_hist(TP1_D, 'Diámetro D', '#93c5fd'), '100%')}</div><div>{img(fig_hist(TP1_H, 'Altura h', '#fcd34d'), '100%')}</div></div>
    <h3>12) ¿Las mediciones se pueden mejorar?</h3>
    <div class="teo">Sí. Con un instrumento de mejor apreciación (un micrómetro, 0,01 mm) baja el error de cada lectura. Tomando más mediciones baja el error de la media, que va como 1/√N. También conviene medir en distintas posiciones y orientaciones del cilindro, mirar de frente para evitar el error de paralaje y controlar el cero del calibre, que es un error sistemático que no se va promediando.</div>
    """
    return h


def pdf_con_anexo(doc, destino, anexo, pie, titulo):
    """Como html_a_pdf, pero agrega al final las hojas de otro PDF (la consigna original para completar) y numera todo junto"""
    import pymupdf, subprocess, tempfile
    from aco import chromium
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'doc.html'); open(h, 'w', encoding='utf-8').write(doc)
        crudo = os.path.join(tmp, 'doc.pdf')
        subprocess.run([chromium(), '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                        '--allow-file-access-from-files', '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
        d = pymupdf.open(crudo)
        extra = pymupdf.open(anexo)
        for p in extra:
            nueva = d.new_page(width=595.28, height=841.89)
            nueva.show_pdf_page(pymupdf.Rect(20, 16, 575.28, 808), extra, p.number)
        for i, pag in enumerate(d):
            r = pag.rect
            pag.insert_text((40, r.height - 22), pie + (' · consigna original' if i >= len(d) - len(extra) else ''), fontsize=6.5, color=(.39, .45, .55))
            t = f'{i + 1} / {len(d)}'
            pag.insert_text((r.width - 40 - pymupdf.get_text_length(t, fontsize=6.5), r.height - 22), t, fontsize=6.5, color=(.39, .45, .55))
        d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
        d.del_xml_metadata()
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        d.save(destino, garbage=4, deflate=True)
        return len(d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los parciales resueltos en PDF')
    a = ap.parse_args()
    comprobar(); comprobar_tp1()
    for nombre, q in armar().items():
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        total = sum(len(s['preguntas']) for s in q['secciones'])
        print(f'quiz/{nombre}.json', total, 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        css = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
        for nombre, doc, pie in (('1k13-2023-resuelto.pdf', doc_1k13(), 'Física 1 · 1º parcial 1K13 2023 · temas 1 y 2 resueltos'),
                                 ('otros-anos-resueltos.pdf', doc_otros(), 'Física 1 · 1º parcial · ejemplo y teóricos 2018 y 2022 resueltos')):
            destino = os.path.join(MAT, 'p1', 'parciales', nombre)
            n = html_a_pdf(css + doc + '</body></html>', destino, pie, pie)
            print(os.path.relpath(destino, RAIZ), n, 'páginas')
        destino = os.path.join(MAT, 'tp', 'tp1-mediciones-y-errores-resuelto.pdf')
        n = pdf_con_anexo(css + doc_tp1() + '</body></html>', destino, os.path.join(AQUI, 'fuentes', 'fisica-tp1-consigna.pdf'),
                          'Física 1 · TP 1 de laboratorio · mediciones y errores, resuelto', 'Física 1 · TP 1 · Mediciones y errores resuelto')
        print(os.path.relpath(destino, RAIZ), n, 'páginas (con la consigna original al final)')


if __name__ == '__main__':
    main()
