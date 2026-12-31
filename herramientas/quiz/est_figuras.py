#!/usr/bin/env python3
"""Probabilidad y Estadística: la figura de la pregunta del campus sobre la gráfica de la densidad exponencial, dibujada de nuevo.

Desde la raíz:
  python3 herramientas/quiz/est_figuras.py      (escribe quiz/img/est/densidad-con-joroba.png)
"""
import io, os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.normpath(os.path.join(AQUI, '..', '..', 'quiz', 'img', 'est'))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})


def main():
    os.makedirs(SALIDA, exist_ok=True)
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    x = np.linspace(0, 10, 400)
    ax.plot(x, x * np.exp(-x / 1.1), color='#343a40', lw=1.8)  # sube y después baja (una gamma de forma 2)
    ax.set_xlim(0, 10); ax.set_ylim(0, 0.46)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel('Variable'); ax.set_ylabel('Densidad')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=110, bbox_inches='tight', pad_inches=0.08, facecolor='white'); plt.close(fig)
    im = Image.open(buf).convert('RGB').quantize(colors=32, method=Image.Quantize.MEDIANCUT)
    im.save(os.path.join(SALIDA, 'densidad-con-joroba.png'), optimize=True)
    print('quiz/img/est/densidad-con-joroba.png', im.size)


if __name__ == '__main__':
    main()
