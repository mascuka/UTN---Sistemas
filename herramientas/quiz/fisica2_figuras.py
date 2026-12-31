#!/usr/bin/env python3
"""Física 2: las figuras de las preguntas del quiz que en el cuestionario del campus van con un dibujo.

Las figuras se dibujan de nuevo (no se recortan de los PDF de origen): el esquema del calorímetro, la recta pV–t, las
isotermas, el calorímetro con el termómetro, el ciclo en el diagrama p–V, las tres cargas, y las líneas de campo y
equipotenciales de dos cargas positivas y de un dipolo (calculadas con el campo de dos cargas puntuales).

Desde la raíz:
  python3 herramientas/quiz/fisica2_figuras.py      (escribe quiz/img/fisica2/*.png)
"""
import io, os

import contourpy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle, Arc, Polygon  # noqa: E402
from PIL import Image  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
SALIDA = os.path.join(RAIZ, 'quiz', 'img', 'fisica2')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'mathtext.fontset': 'dejavusans'})
ROJO, AZUL, CELESTE, GRIS = '#d6336c', '#1c7ed6', '#a5d8ff', '#495057'


def guardar(fig, nombre):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=110, bbox_inches='tight', pad_inches=0.08, facecolor='white')
    plt.close(fig)
    im = Image.open(buf).convert('RGB').quantize(colors=64, method=Image.Quantize.MEDIANCUT)
    im.save(os.path.join(SALIDA, nombre), optimize=True)
    print('quiz/img/fisica2/' + nombre, im.size)


def flecha(ax, a, b, color, lw=2.5, ms=16, **k):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=color, lw=lw, shrinkA=0, shrinkB=0, **k))


def esquema_calorimetro():
    fig, ax = plt.subplots(figsize=(6.2, 2.1)); ax.set_xlim(0, 12.4); ax.set_ylim(0, 4.2); ax.axis('off')
    for x0 in (3.2, 8.6):
        ax.add_patch(FancyBboxPatch((x0, 0.3), 3.2, 3.4, boxstyle='round,pad=0.05', fc='#dee2e6', ec=GRIS, lw=1.5))
        ax.add_patch(Rectangle((x0 + 0.25, 0.55), 2.7, 2.9, fc='white', ec=GRIS, lw=1))
    ax.text(4.8, 2.55, 'Hielo a\n0 °C', ha='center', va='center', fontsize=15, family='DejaVu Serif')
    ax.add_patch(Rectangle((4.4, 0.6), 0.8, 0.65, fc=CELESTE, ec=AZUL, lw=1.2))
    ax.text(1.4, 2.4, 'Metal,\n70 °C', ha='center', va='center', fontsize=15, family='DejaVu Serif')
    ax.plot([2.3, 4.45], [2.1, 1.1], color='black', lw=1)
    ax.add_patch(FancyArrowPatch((6.75, 2.0), (8.25, 2.0), arrowstyle='simple,head_width=1.1,head_length=0.9,tail_width=0.45', mutation_scale=22, fc='white', ec='black', lw=1.2))
    ax.add_patch(Rectangle((8.86, 0.56), 2.68, 0.55, fc=CELESTE, ec='none'))
    ax.plot([8.86, 11.54], [1.11, 1.11], color=AZUL, lw=1.5)
    ax.text(10.2, 2.45, 'Agua,\n40 °C', ha='center', va='center', fontsize=15, family='DejaVu Serif')
    guardar(fig, 'calorimetria-esquema.png')


def pv_t():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    t = np.array([-273, 300])
    for n in (1.0, 1.6):
        ax.plot(t, n * (t + 273) / 273, color='#4c6ef5', lw=1.6)
    ax.plot([-273], [0], 'o', color=ROJO, ms=5, zorder=5)
    ax.set_xlim(-320, 330); ax.set_ylim(0, 2.4)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.spines['left'].set_position(('data', 0)); ax.spines['bottom'].set_position(('data', 0))
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(-273, -0.12, '−273', ha='center', va='top'); ax.text(6, -0.12, '0', ha='left', va='top')
    ax.text(330, 0.08, 't (°C)', ha='right'); ax.text(8, 2.35, 'pV', va='top')
    ax.annotate('nR·273', xy=(0, 1.0), xytext=(18, 0.55), fontsize=11, arrowprops=dict(arrowstyle='-', color='black', lw=0.8))
    guardar(fig, 'pv-t.png')


def isotermas():
    fig, ax = plt.subplots(figsize=(4.2, 3.2))
    v = np.linspace(0.55, 5, 300)
    for i, c in enumerate((1.0, 1.6, 2.3, 3.1), 1):
        ax.plot(v, c / v, color='#1098ad', lw=2.2)
        x = 4.65 - 0.35 * (i - 1); yl = 0.95 + 0.35 * (i - 1)
        ax.plot([x, x], [c / x + 0.04, yl - 0.05], color='black', lw=0.9)
        ax.text(x, yl, f'$T_{i}$', ha='center', va='bottom', fontsize=12)
    ax.set_xlim(0, 5.6); ax.set_ylim(0, 5.6)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel('V', loc='right'); ax.set_ylabel('p', loc='top', rotation=0)
    ax.text(2.3, 4.9, '$T_4 > T_3 > T_2 > T_1$', fontsize=14)
    guardar(fig, 'isotermas.png')


def calorimetro_mezcla():
    fig, ax = plt.subplots(figsize=(5.6, 2.9)); ax.set_xlim(0, 11); ax.set_ylim(0, 5.6); ax.axis('off')
    ax.add_patch(Rectangle((0.6, 0.4), 3.6, 2.6, fc='#66d9e8', ec='none'))
    ax.plot([0.5, 0.5, 4.3, 4.3], [3.8, 0.3, 0.3, 3.8], color=GRIS, lw=6, solid_capstyle='butt')
    ax.text(1.2, 1.2, 'A', fontsize=14)
    ax.add_patch(Rectangle((2.25, 0.9), 0.32, 4.1, fc='white', ec='black', lw=1))
    ax.add_patch(Rectangle((2.32, 0.9), 0.18, 1.0, fc='#c92a2a', ec='none'))
    ax.add_patch(Circle((2.41, 0.8), 0.24, fc='#c92a2a', ec='black', lw=0.8))
    for k in range(11):
        y = 1.1 + k * 0.36
        ax.plot([2.57, 2.72], [y, y], color='black', lw=0.7)
        ax.text(2.8, y, str(k * 10), fontsize=7, va='center')
    ax.text(2.41, 5.15, 'B', ha='center', fontsize=12)
    ax.text(5.3, 2.6, r'$T = \dfrac{C_A\,T_A + C_B\,T_B}{C_A + C_B}$', fontsize=17, va='center')
    guardar(fig, 'calorimetro-mezcla.png')


def ciclo():
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    A, B = np.array([1.0, 3.2]), np.array([4.0, 1.9])
    u = np.linspace(0, 1, 120)
    arriba = np.c_[A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 0.55 * np.sin(np.pi * u)]
    abajo = np.c_[B[0] + (A[0] - B[0]) * u, B[1] + (A[1] - B[1]) * u - 0.9 * np.sin(np.pi * u)]
    ax.add_patch(Polygon(np.r_[arriba, abajo], closed=True, fc='#ffe3e3', ec='none'))
    ax.plot(arriba[:, 0], arriba[:, 1], color='#e03131', lw=2); ax.plot(abajo[:, 0], abajo[:, 1], color='#e03131', lw=2)
    for c, i in ((arriba, 55), (abajo, 60)):
        flecha(ax, c[i], c[i + 4], '#e03131', lw=1.5, ms=14)
    for (x, y), nombre in ((A, 'A'), (B, 'B')):
        ax.plot([x], [y], 'o', color='black', ms=4)
        ax.plot([0, x], [y, y], ls=':', color=GRIS, lw=1); ax.plot([x, x], [0, y], ls=':', color=GRIS, lw=1)
        ax.text(x, -0.12, f'$V_{nombre}$', ha='center', va='top'); ax.text(-0.08, y, f'$p_{nombre}$', ha='right', va='center')
    ax.text(A[0] + 0.08, A[1] + 0.12, '$A\\;(T_A)$', fontsize=11); ax.text(B[0] + 0.1, B[1] + 0.1, '$B\\;(T_B)$', fontsize=11)
    ax.set_xlim(0, 5); ax.set_ylim(0, 4.2)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel('V', loc='right'); ax.set_ylabel('p', loc='top', rotation=0)
    guardar(fig, 'ciclo.png')


def carga(ax, x, y, signo, r=0.17, txt=None):
    ax.add_patch(Circle((x, y), r, fc='#ffc078' if signo > 0 else '#a5d8ff', ec='#e8590c' if signo > 0 else '#1c7ed6', lw=1.5, zorder=6))
    ax.text(x, y - 0.01, '+' if signo > 0 else '−', ha='center', va='center', fontsize=13, weight='bold', zorder=7)


def tres_cargas():
    fig, ax = plt.subplots(figsize=(4.8, 4.0)); ax.set_xlim(-0.7, 4.6); ax.set_ylim(-0.45, 3.7); ax.set_aspect('equal'); ax.axis('off')
    ax.plot([0, 0], [0, 3.4], color='black', lw=1); ax.plot([0, 4.2], [0, 0], color='black', lw=1)
    ax.text(-0.12, 3.45, '$y$', ha='right', fontsize=14); ax.text(4.3, -0.05, '$x$', va='center', fontsize=14)
    ax.plot([0, 2], [0, 2], ls='--', color=GRIS, lw=1)
    ax.text(1.1, 0.75, r'$\sqrt{2}\,a$', fontsize=14); ax.text(-0.35, 1.0, '$a$', fontsize=14)
    ax.add_patch(Arc((0, 0), 1.4, 1.4, theta1=0, theta2=45, lw=1)); ax.text(0.8, 0.3, r'$\theta$', fontsize=14)
    f23, f13 = np.array([-1.55, 0]), np.array([0.8, 0.8]); f3 = f23 + f13; q3 = np.array([2, 2])
    ax.plot(*zip(q3 + f23, q3 + f3), ls='--', color=GRIS, lw=1); ax.plot(*zip(q3 + f13, q3 + f3), ls='--', color=GRIS, lw=1)
    for v in (f23, f13, f3):
        flecha(ax, q3, q3 + v, '#74c0fc', lw=3.2, ms=18)
    flecha(ax, q3, q3 + [0.5, 0.5], 'black', lw=2, ms=12); flecha(ax, q3, q3 + [0.7, 0], 'black', lw=2, ms=12)
    ax.add_patch(Arc(q3, 3.0, 3.0, theta1=0, theta2=np.degrees(np.arctan2(f3[1], f3[0])), ls='--', lw=1))
    ax.text(3.55, 2.75, r'$\phi$', fontsize=14)
    ax.text(*(q3 + f23 + [0.6, -0.45]), r'$\vec{F}_{23}$', fontsize=13); ax.text(*(q3 + f13 + [0.0, 0.12]), r'$\vec{F}_{13}$', fontsize=13)
    ax.text(*(q3 + f3 + [-0.1, 0.12]), r'$\vec{F}_{3}$', fontsize=13)
    ax.text(2.45, 2.3, r'$\hat{r}_{13}$', fontsize=11); ax.text(2.55, 1.6, r'$\hat{r}_{23}$', fontsize=11)
    carga(ax, 0, 0, 1); carga(ax, 0, 2, -1); carga(ax, 2, 2, 1)
    ax.text(-0.3, -0.05, '$q_1$', ha='right', va='center', fontsize=14); ax.text(-0.3, 2, '$q_2$', ha='right', va='center', fontsize=14)
    ax.text(2, 1.55, '$q_3$', ha='center', fontsize=14)
    guardar(fig, 'tres-cargas.png')


def campo(cargas, x, y):
    ex = ey = 0
    for cx, cy, q in cargas:
        dx, dy = x - cx, y - cy; r3 = (dx * dx + dy * dy) ** 1.5
        ex, ey = ex + q * dx / r3, ey + q * dy / r3
    return ex, ey


def linea(cargas, x, y, sentido, lim):
    pts = [(x, y)]
    for _ in range(4000):
        ex, ey = campo(cargas, x, y); n = (ex * ex + ey * ey) ** 0.5
        x, y = x + sentido * 0.012 * ex / n, y + sentido * 0.012 * ey / n
        pts.append((x, y))
        if not (-lim[0] < x < lim[0] and -lim[1] < y < lim[1]) or any((x - cx) ** 2 + (y - cy) ** 2 < 0.13 ** 2 for cx, cy, _ in cargas):
            break
    return np.array(pts)


def lineas_de_campo(nombre, cargas, niveles, rotulos):
    lim = (3.1, 2.25)
    fig, ax = plt.subplots(figsize=(5.6, 4.6)); ax.set_xlim(-lim[0], lim[0]); ax.set_ylim(-2.95, lim[1]); ax.set_aspect('equal'); ax.axis('off')
    X, Y = np.meshgrid(np.linspace(-lim[0], lim[0], 500), np.linspace(-lim[1], lim[1], 400))
    V = sum(q / np.hypot(X - cx, Y - cy) for cx, cy, q in cargas)
    gen = contourpy.contour_generator(X, Y, V)
    for nv in niveles:
        for seg in gen.lines(nv):
            ax.plot(seg[:, 0], seg[:, 1], color='#4dabf7', lw=1.3)
    for cx, cy, q in cargas:
        for ang in np.linspace(0, 2 * np.pi, 16, endpoint=False) + np.pi / 16:
            sentido = 1 if q > 0 else -1
            p = linea(cargas, cx + 0.14 * np.cos(ang), cy + 0.14 * np.sin(ang), sentido, lim)
            if q < 0 and any(qq > 0 and np.hypot(*(p[-1] - [xx, yy])) < 0.2 for xx, yy, qq in cargas):
                continue  # esa línea ya la dibuja la carga positiva
            ax.plot(p[:, 0], p[:, 1], color=ROJO, lw=1.3)
            i = len(p) // 2 if len(p) > 40 else len(p) - 2
            a, b = (p[i], p[i + 1]) if q > 0 else (p[i + 1], p[i])
            flecha(ax, a, a + 2.5 * (b - a), ROJO, lw=1, ms=11)
    for cx, cy, q in cargas:
        carga(ax, cx, cy, q, r=0.16)
    xs = np.linspace(-2.6, 2.6, len(rotulos))
    for xb, (txt, nv, ancla) in zip(xs, rotulos):
        segs = gen.lines(nv); pts = np.vstack(segs)
        p = pts[np.argmin(np.hypot(pts[:, 0] - ancla[0], pts[:, 1] - ancla[1]))]
        ax.plot([xb, p[0]], [-2.45, p[1]], color='black', lw=0.9)
        ax.plot([p[0]], [p[1]], 'o', color='black', ms=2.5)
        ax.text(xb, -2.7, txt, ha='center', va='center', fontsize=13, bbox=dict(boxstyle='square,pad=0.35', fc='white', ec='black', lw=1))
    guardar(fig, nombre)


def main():
    os.makedirs(SALIDA, exist_ok=True)
    esquema_calorimetro(); pv_t(); isotermas(); calorimetro_mezcla(); ciclo(); tres_cargas()
    lineas_de_campo('dos-positivas.png', [(-1, 0, 1), (1, 0, 1)], [1.0, 1.4, 2.0, 2.7, 3.6, 5.5],
                    [('$V_3$', 1.0, (-1.7, -1.3)), ('$V_4$', 2.0, (-0.25, -0.45)), ('$V_5$', 3.6, (1.2, -0.3))])
    lineas_de_campo('dipolo.png', [(-1, 0, -1), (1, 0, 1)], [-1.6, -0.75, -0.3, 0, 0.3, 0.75, 1.6],
                    [('$V_1$', -0.3, (-1.9, -1.3)), ('$V_2$', -0.75, (-1.4, -0.9)), ('$V_3$', -1.6, (-1.1, -0.55)), ('$V_4$', 0, (0, -1.9)),
                     ('$V_5$', 1.6, (1.1, -0.55)), ('$V_6$', 0.75, (1.4, -0.9)), ('$V_7$', 0.3, (1.9, -1.3))])


if __name__ == '__main__':
    main()
