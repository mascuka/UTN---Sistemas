#!/usr/bin/env python3
"""Figuras de preguntas del quiz que en el campus van con un esquema (se dibujan de nuevo, no se recortan):
- quiz/img/aga/plano-paralelo-al-eje-z.png y quiz/img/aga/plano-horizontal.png (AGA, planos en el espacio)
- quiz/img/am2/esfera.png (AM2, la esfera como gráfica de z = f(x; y))
- quiz/img/fisica1/grafico-v-t.png (Física 1, el gráfico v–t del móvil)

Desde la raíz:
  python3 herramientas/quiz/figuras_3d.py
"""
import io, os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.normpath(os.path.join(AQUI, '..', '..', 'quiz', 'img'))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12})


def guardar(fig, ruta):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=110, bbox_inches='tight', pad_inches=0.05, facecolor='white'); plt.close(fig)
    im = Image.open(buf).convert('RGB').quantize(colors=96, method=Image.Quantize.MEDIANCUT)
    os.makedirs(os.path.dirname(os.path.join(IMG, ruta)), exist_ok=True)
    im.save(os.path.join(IMG, ruta), optimize=True)
    print('quiz/img/' + ruta, im.size)


def ejes(ax, L=4.2):
    for v, nombre in (((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')):
        ax.quiver(0, 0, 0, *v, color='black', arrow_length_ratio=0.06, lw=1.2)
        ax.text(*(1.08 * np.array(v)), nombre, fontsize=14)
    ax.set_axis_off(); ax.set_box_aspect((1, 1, 1))
    ax.set_xlim(0, L); ax.set_ylim(0, L); ax.set_zlim(0, L)
    ax.view_init(elev=20, azim=25)


def plano_paralelo_z():
    fig = plt.figure(figsize=(4.2, 4.2)); ax = fig.add_subplot(projection='3d')
    a, b = 3.0, 2.6  # corta al eje x en a y al eje y en b; no depende de z
    t = np.linspace(0, 1, 2); z = np.linspace(0, 3.4, 2)
    T, Z = np.meshgrid(t, z)
    ax.plot_surface(a * (1 - T), b * T, Z, color='#a5d8ff', alpha=0.6, edgecolor='#1c7ed6', lw=1, shade=False)
    ax.plot([a, 0], [0, b], [0, 0], color='#1c7ed6', lw=2)
    ax.scatter([a, 0], [0, b], [0, 0], color='#1c7ed6', s=18)
    ax.text(a * 0.45, b * 0.55, 3.55, 'π₁', fontsize=15, color='#1c7ed6')
    ejes(ax)
    guardar(fig, 'aga/plano-paralelo-al-eje-z.png')


def plano_horizontal():
    fig = plt.figure(figsize=(4.2, 4.2)); ax = fig.add_subplot(projection='3d')
    c = 2.4
    X, Y = np.meshgrid(np.linspace(0, 3.3, 2), np.linspace(0, 3.3, 2))
    ax.plot_surface(X, Y, np.full_like(X, c), color='#ffe066', alpha=0.55, edgecolor='#e67700', lw=1, shade=False)
    ax.scatter([0], [0], [c], color='#e67700', s=18)
    ax.text(3.0, 3.2, c + 0.15, 'π', fontsize=15, color='#e67700')
    ejes(ax)
    guardar(fig, 'aga/plano-horizontal.png')


def esfera():
    fig = plt.figure(figsize=(4.0, 4.0)); ax = fig.add_subplot(projection='3d')
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 48), np.linspace(0, np.pi, 24))
    ax.plot_surface(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color='#b2f2bb', alpha=0.6, edgecolor='#2b8a3e', lw=0.3)
    L = 2.2
    for vec, nombre in (((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')):
        ax.quiver(0, 0, 0, *vec, color='black', arrow_length_ratio=0.07, lw=1.2)
        ax.text(*(1.12 * np.array(vec)), nombre, fontsize=14)
    ax.set_axis_off(); ax.set_box_aspect((1, 1, 1)); ax.view_init(elev=18, azim=40)
    for f in (ax.set_xlim, ax.set_ylim, ax.set_zlim): f(-1.7, 1.7)
    guardar(fig, 'am2/esfera.png')


def grafico_vt():
    fig, ax = plt.subplots(figsize=(5.0, 3.0))
    t, v = [0, 5, 10, 14], [20, 20, 40, 0]
    ax.plot(t, v, color='#1c7ed6', lw=2.2)
    for x, y in zip(t, v):
        ax.plot([x, x], [0, y], ls=':', color='#868e96', lw=1); ax.plot([0, x], [y, y], ls=':', color='#868e96', lw=1)
    ax.set_xticks(t); ax.set_yticks([0, 20, 40]); ax.set_xlim(0, 15.5); ax.set_ylim(0, 46)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.set_xlabel('t (s)'); ax.set_ylabel('v (m/s)')
    guardar(fig, 'fisica1/grafico-v-t.png')


if __name__ == '__main__':
    plano_paralelo_z(); plano_horizontal(); esfera(); grafico_vt()
