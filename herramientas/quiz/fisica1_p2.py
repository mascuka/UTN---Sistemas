#!/usr/bin/env python3
"""Física 1 · 2º parcial: el quiz y los parciales de otros años resueltos.

Arma:
- quiz/fisica1-2do-parcial.json
- material/fisica-1/p2/parciales/otros-anos-resueltos.pdf

De dónde sale: los enunciados del 2º parcial que guardó el dueño (prácticos 1Q1 y 1S4 de 2014, 1Q1 y 1D4 de 2015; teóricos
de 2016 a 2018 y un recuperatorio de 2017). Varios cursos repetían problemas: acá van una sola vez, con los cursos en que
salió. Cada cuenta se verifica al correr el script (g = 9,8 m/s²). De fluidos, en la cursada 2023 se vieron hidrostática y el
principio de Pascal (clases 34 y 35 de la lista); Bernoulli salió en teóricos de otros años.

Desde la raíz:  python3 herramientas/quiz/fisica1_p2.py [--pdf]
"""
import argparse, json, math, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fisica1 import (Dib, Graf, img, c, r, num, modelo, una, vf, seccion, html_a_pdf, enun, CSS, RAIZ, PRAC, G,  # noqa: E402
                     AZUL, ROJO, VERDE, VIOLETA, NARANJA)

MAT = os.path.join(RAIZ, 'material', 'fisica-1')
S, C_, R_ = math.sin, math.cos, math.radians
P14Q, P14S, P15Q, P15D = '2º parcial 1Q1 · 2014', '2º parcial 1S4 · 2014', '2º parcial 1Q1 · 2015', '2º parcial 1D4 · 2015'
T18, T17, TREC = 'Teórico 2º parcial · 2018', 'Teórico 2º parcial · 2016–2017', 'Recuperatorio teórico · 2017'


# ───────────────────────── Las cuentas ─────────────────────────
def k_poleas_plano():          # 1D4 2015 P1: m1 en el plano de 30°, m2 arriba en horizontal, μ = 0,1
    m1, m2, mu, a_ = 20, 10, 0.1, R_(30)
    f1 = mu * m1 * G * C_(a_); f2 = mu * m2 * G
    a = (m1 * G * S(a_) - f1 - f2) / (m1 + m2); T = f2 + m2 * a
    return dict(m1=m1, m2=m2, f1=f1, f2=f2, a=a, T=T, P1x=m1 * G * S(a_))


def k_disparo():               # 1D4 2015 P2: 0,5 kg hacia arriba de un plano de 25° a 10 m/s, μk = 0,15
    m, v0, mu, a_ = 0.5, 10, 0.15, R_(25)
    a = G * (S(a_) + mu * C_(a_)); d = v0 ** 2 / (2 * a); h = d * S(a_)
    return dict(a=a, d=d, h=h, mus=math.tan(a_))


def k_disco_cadena():          # 1D4 2015 P3: disco 30 kg, R 0,5 m, de 0 a 20 rev/s en 15 s
    M, R, f, t = 30, 0.5, 20, 15
    w = 2 * math.pi * f; al = w / t; I = M * R * R / 2; tau = I * al; th = al * t * t / 2; K = I * w * w / 2
    return dict(w=w, al=al, I=I, tau=tau, th=th, vueltas=th / (2 * math.pi), K=K, W=tau * th)


def k_fuerza_horizontal():     # 1Q1 2014/2015 P1: 3 kg, plano 37°, F = 40 N horizontal, μ = 0,1, d = 2 m
    m, F, mu, d, a_ = 3, 40, 0.1, 2, R_(37)
    N = m * G * C_(a_) + F * S(a_); f = mu * N
    WF = F * d * C_(a_); Wf = -f * d; WP = -m * G * d * S(a_)
    return dict(N=N, f=f, WF=WF, Wf=Wf, WP=WP, dK=WF + Wf + WP, Fpar=F * C_(a_), Fperp=F * S(a_))


def k_bala():                  # 2014 y 2015 P2: bala 12 g, bloque 100 g, k = 150 N/m, x = 0,8 m
    m, M, k, x = 0.012, 0.1, 150, 0.8
    V = x * math.sqrt(k / (m + M)); v0 = (m + M) * V / m
    Ki = m * v0 ** 2 / 2; Ue = k * x * x / 2
    return dict(V=V, v0=v0, Ki=Ki, Ue=Ue, Q=Ki - Ue)


def k_polea_masa():            # 1Q1 2014 P3: 400 g cuelga de una polea de 15 cm, baja 2 m en 3,5 s
    m, rr, h, t = 0.4, 0.15, 2, 3.5
    a = 2 * h / t ** 2; T = m * (G - a); tau = T * rr; al = a / rr
    return dict(a=a, T=T, tau=tau, al=al, I=tau / al)


def k_rueda():                 # 1Q1 2015 y 1S4 2014 P3: disco 7 cm, 2 kg, torque 0,6 N·m, hasta 1200 rpm
    R, M, tau = 0.07, 2, 0.6
    I = M * R * R / 2; al = tau / I; w = 1200 * 2 * math.pi / 60; t = w / al; th = w * w / (2 * al)
    return dict(I=I, al=al, w=w, t=t, th=th, vueltas=th / (2 * math.pi), K=I * w * w / 2)


def k_A_B():                   # 1S4 2014 P1: A 50 kg en el plano de 37° (μ = 0,25), B 100 kg colgando
    mA, mB, mu, a_ = 50, 100, 0.25, R_(37)
    fA = mu * mA * G * C_(a_); PAx = mA * G * S(a_)
    a = (mB * G - PAx - fA) / (mA + mB); T = mB * (G - a)
    return dict(fA=fA, PAx=PAx, a=a, T=T, dK=mA * a * 20)


def comprobar():
    k = k_poleas_plano(); assert abs(k['a'] - 2.374) < 1e-3 and abs(k['T'] - 33.54) < 1e-2
    assert abs(k['P1x'] - k['f1'] - k['T'] - k['m1'] * k['a']) < 1e-9
    k = k_disparo(); assert abs(k['a'] - 5.474) < 1e-3 and abs(k['d'] - 9.134) < 1e-3 and abs(k['h'] - 3.860) < 1e-3 and abs(k['mus'] - 0.4663) < 1e-4
    k = k_disco_cadena(); assert abs(k['tau'] - 31.42) < 1e-2 and abs(k['vueltas'] - 150) < 1e-9 and abs(k['K'] - k['W']) < 1e-6 and abs(k['K'] - 29609) < 1
    k = k_fuerza_horizontal(); assert abs(k['WF'] - 63.89) < 1e-2 and abs(k['N'] - 47.55) < 1e-2 and abs(-k['Wf'] - 9.51) < 1e-2 and abs(k['dK'] - 18.99) < 1e-2
    k = k_bala(); assert abs(k['V'] - 29.28) < 1e-2 and abs(k['v0'] - 273.2) < 0.1 and abs(k['Ue'] - 48) < 1e-9 and abs(k['Q'] - 400) < 1e-6
    k = k_polea_masa(); assert abs(k['a'] - 0.3265) < 1e-4 and abs(k['T'] - 3.789) < 1e-3 and abs(k['I'] - 0.2611) < 1e-4
    k = k_rueda(); assert abs(k['I'] - 0.0049) < 1e-12 and abs(k['t'] - 1.026) < 1e-3 and abs(k['vueltas'] - 10.26) < 1e-2 and abs(k['K'] - 38.69) < 1e-2
    assert abs(k['K'] - 0.6 * k['th']) < 1e-9
    k = k_A_B(); assert abs(k['a'] - 3.915) < 1e-3 and abs(k['T'] - 588.5) < 0.1 and abs(k['dK'] - 3915) < 1


# ───────────────────────── Dibujos ─────────────────────────
def plano(s, x0, y0, largo, ang, izq=True, fondo='#f1f5f9'):
    """Triángulo del plano: vértice del ángulo en (x0, y0); devuelve el punto alto"""
    a = R_(ang); xs = x0 + largo * C_(a) if izq else x0 - largo * C_(a); ys = y0 - largo * S(a)
    s.poligono([(x0, y0), (xs, y0), (xs, ys)], fondo=fondo)
    return xs, ys


def bloque_en_plano(s, x0, y0, ang, dist, w=44, h=30, color='#bfdbfe', texto='', sentido=1):
    """Bloque apoyado en un plano que sube hacia la derecha (sentido=1) o hacia la izquierda (sentido=-1)"""
    a = R_(ang); u = (sentido * C_(a), -S(a)); n = (-sentido * S(a) * 1, -C_(a))
    if sentido == -1: n = (S(a), -C_(a))
    b = (x0 + dist * u[0], y0 + dist * u[1])
    pts = [b, (b[0] + w * u[0], b[1] + w * u[1]), (b[0] + w * u[0] + h * n[0], b[1] + w * u[1] + h * n[1]), (b[0] + h * n[0], b[1] + h * n[1])]
    s.poligono(pts, fondo=color)
    cx = b[0] + w / 2 * u[0] + h / 2 * n[0]; cy = b[1] + w / 2 * u[1] + h / 2 * n[1]
    if texto: s.texto(cx, cy + 4, texto, size=11)
    return (cx, cy), u, n


def fig_poleas_plano():
    s = Dib(420, 210)
    s.poligono([(20, 190), (200, 190), (200, 86)], fondo='#f1f5f9')
    s.rect(200, 86, 200, 104, fondo='#f1f5f9', rx=0)
    s.texto(66, 183, '30°', size=11)
    (cx, cy), u, n = bloque_en_plano(s, 20, 190, 30, 70, color='#86efac', texto='m₁')
    s.circulo(200, 78, 9, fondo='#e2e8f0')
    s.linea((cx + 22 * u[0] + 5, cy + 22 * u[1] - 6), (196, 72))
    s.rect(290, 56, 52, 30, fondo='#86efac'); s.texto(316, 76, 'm₂', size=11)
    s.linea((206, 70), (290, 70))
    s.texto(316, 46, '10 kg', size=10, peso=400); s.texto(60, 120, '20 kg', size=10, peso=400)
    s.flecha(330, 30, 260, 30, color=VERDE, etiqueta='a', dx=-10, dy=4)
    s.texto(210, 206, 'μ = 0,1 en las dos superficies', size=10, peso=400, color='#475569')
    return s


def fig_disparo():
    s = Dib(360, 200)
    plano(s, 30, 180, 320, 25)
    (cx, cy), u, n = bloque_en_plano(s, 30, 180, 25, 40, color='#86efac', texto='0,5 kg')
    s.flecha(cx + 30 * u[0], cy + 30 * u[1], cx + 90 * u[0], cy + 90 * u[1], color=ROJO, etiqueta='v₀ = 10 m/s', dx=10, dy=-6, size=11)
    s.texto(90, 174, '25°', size=11)
    s.linea((300, 180), (300, 180 - 140 * S(R_(25)) - 50), color=VIOLETA, guion='4 3'); s.texto(306, 120, 'h ?', anchor='start', size=11, color=VIOLETA)
    return s


def fig_disco_cadena():
    s = Dib(360, 170)
    s.circulo(110, 85, 70, fondo='#e2e8f0'); s.circulo(110, 85, 6, fondo='#334155')
    s.circulo(290, 120, 16, fondo='#334155'); s.texto(290, 160, 'motor', size=10, peso=400)
    s.linea((110, 15), (290, 104), color='#0f172a', ancho=2); s.linea((110, 155), (290, 136), color='#0f172a', ancho=2)
    s.texto(200, 50, 'cadena', size=10, peso=400)
    s.texto(110, 70, 'M = 30 kg', size=11); s.texto(110, 108, 'R = 50 cm', size=11, peso=400)
    s.add('<path d="M 60 40 A 66 66 0 0 1 160 40" fill="none" stroke="#2563eb" stroke-width="2"/>'); s.flecha(150, 33, 162, 42, color=AZUL)
    return s


def fig_fuerza_horizontal():
    s = Dib(380, 230)
    plano(s, 20, 210, 340, 37)
    (cx, cy), u, n = bloque_en_plano(s, 20, 210, 37, 140, w=50, h=34, texto='3 kg')
    s.flecha(cx - 90, cy, cx - 6, cy, color=ROJO, ancho=2.4, etiqueta='F = 40 N', dx=-70, dy=-8, size=11)
    s.flecha(cx, cy, cx + 60 * n[0], cy + 60 * n[1], color=AZUL, etiqueta='N', dx=-8, dy=-4)
    s.flecha(cx, cy, cx, cy + 62, color='#334155', etiqueta='P', dx=10, dy=0)
    s.flecha(cx, cy, cx - 46 * u[0], cy - 46 * u[1], color=NARANJA, etiqueta='f', dx=-6, dy=14)
    s.texto(80, 203, '37°', size=11)
    return s


def fig_bala():
    s = Dib(380, 120)
    s.rect(330, 20, 14, 80, fondo='#cbd5e1', rx=0)
    s.linea((10, 100), (344, 100), color='#334155')
    s.add('<polyline points="250,70 262,70 270,55 286,85 302,55 318,85 324,70 330,70" fill="none" stroke="#334155" stroke-width="2"/>')
    s.rect(190, 45, 60, 55, fondo='#fde68a'); s.texto(220, 78, '100 g', size=11)
    s.rect(60, 66, 22, 8, fondo='#475569', rx=3); s.texto(70, 58, '12 g', size=10, peso=400)
    s.flecha(92, 70, 170, 70, color=ROJO, etiqueta='v₀ ?', dx=-40, dy=-10, size=11)
    s.texto(290, 46, 'k = 150 N/m', size=10, peso=400)
    s.texto(190, 116, 'después del choque comprimen el resorte 80 cm', size=10, peso=400, color='#475569')
    return s


def fig_polea_masa():
    s = Dib(220, 220)
    s.linea((60, 20), (160, 20), color='#334155', ancho=3)
    s.linea((110, 20), (110, 50)); s.circulo(110, 70, 22, fondo='#e2e8f0'); s.circulo(110, 70, 3, fondo='#0f172a')
    s.texto(146, 64, 'r = 15 cm', anchor='start', size=10, peso=400)
    s.linea((132, 70), (132, 130)); s.rect(116, 130, 32, 30, fondo='#fde68a'); s.texto(132, 150, 'm', size=11)
    s.flecha(170, 140, 170, 200, color=VERDE, etiqueta='a', dx=10, dy=0)
    s.linea((60, 205), (200, 205), color='#334155'); s.texto(80, 190, 'h = 2 m', size=10, peso=400)
    return s


def fig_A_B():
    s = Dib(400, 210)
    xs, ys = plano(s, 20, 190, 330, 37)
    (cx, cy), u, n = bloque_en_plano(s, 20, 190, 37, 150, w=54, h=34, texto='A · 50 kg')
    s.circulo(xs, ys - 8, 10, fondo='#e2e8f0')
    s.linea((cx + 27 * u[0] + 6, cy + 27 * u[1] - 4), (xs - 4, ys - 16))
    s.linea((xs + 10, ys - 8), (xs + 10, ys + 50)); s.rect(xs - 6, ys + 50, 34, 34, fondo='#fde68a'); s.texto(xs + 11, ys + 72, 'B', size=12)
    s.texto(xs + 34, ys + 72, '100 kg', anchor='start', size=10, peso=400)
    s.flecha(cx - 30, cy - 40, cx - 30 + 50 * u[0], cy - 40 + 50 * u[1], color=VERDE, etiqueta='a', dx=-6, dy=-6)
    s.texto(80, 183, '37°', size=11)
    return s


def fig_oscilador():
    g = Graf(420, 220, 0, 4.2, -2.4, 2.4, [0, 1, 2, 3, 4], [-2, -1, 0, 1, 2], ey='x [m]')
    g.curva(lambda t: 2 * math.cos(3 * t), 0, 4.2, n=200, color=AZUL, ancho=2.4)
    T = 2 * math.pi / 3
    g.punto(T, 2, 'T = 2π/3 ≈ 2,09 s', dx=6, dy=-8)
    X, Y = g.px(0.1, 2.2); g.texto(X, Y, 'A = 2 m', anchor='start', size=10)
    return g


# ───────────────────────── PDF ─────────────────────────
def doc():
    pp, di, dc, fh, ba, pm, ru, ab = k_poleas_plano(), k_disparo(), k_disco_cadena(), k_fuerza_horizontal(), k_bala(), k_polea_masa(), k_rueda(), k_A_B()
    h = f'''<div class="cab"><small>Física 1 · 2º parcial · otros años</small><h1>Parciales de 2014 a 2018 resueltos</h1>
      <p>Los problemas (sin repetir) y los teóricos del 2º parcial, paso a paso · g = 9,8 m/s²</p></div>
    <p class="tip">Varios cursos repetían los mismos problemas (la bala y el resorte salió en tres; la rueda con torque, en dos): acá van una vez, con los cursos en que salieron. Los parciales prácticos traían tres problemas: uno de dinámica con rozamiento o trabajo y energía, uno de choque y uno de rotación. De fluidos, en la cursada se vieron hidrostática y el principio de Pascal; Bernoulli salió en teóricos de otros años.</p>

    <h2>Problema · Bloques unidos en un plano y una mesa (1D4 2015)</h2>
    {enun('Los bloques se mueven unidos por una cuerda inextensible de masa despreciable, con un coeficiente de rozamiento de 0,1. m₁ = 20 kg está en un plano de 30° y m₂ = 10 kg arriba, en la parte horizontal. La inercia de la polea es despreciable.',
          ['Hacer los diagramas de cuerpo libre de ambos bloques.', 'Calcular la aceleración del sistema.', 'Calcular las tensiones de la cuerda.'])}
    <div class="dos"><div>
    <h3>a) DCL</h3><div class="paso"><b>m₁</b> (en el plano): peso (con P sen 30° a lo largo del plano, hacia abajo, y P cos 30° contra el plano), normal N₁, tensión T hacia la polea y rozamiento f₁ hacia abajo del plano (m₁ baja). <b>m₂</b>: peso, normal N₂ = m₂g, tensión T hacia la polea y rozamiento f₂ en contra.</div>
    </div><div>{img(fig_poleas_plano(), '100%')}</div></div>
    <h3>b) Aceleración</h3>
    <pre class="cuenta">m₁g sen 30° = 20 · 9,8 · 0,5 = 98 N        (lo que tira)
f₁ = μ m₁g cos 30° = {c(pp['f1'], 2)} N      f₂ = μ m₂g = {c(pp['f2'], 2)} N
a = (98 − {c(pp['f1'], 2)} − {c(pp['f2'], 2)}) / (20 + 10) = {c(pp['a'], 2)} m/s²</pre>
    <h3>c) Tensión (con polea ideal es la misma en toda la cuerda)</h3>
    <pre class="cuenta">m₂:  T − f₂ = m₂a  →  T = {c(pp['f2'], 2)} + 10 · {c(pp['a'], 3)} = {c(pp['T'], 1)} N
control con m₁:  98 − {c(pp['f1'], 2)} − {c(pp['T'], 2)} = 20 · {c(pp['a'], 3)} ✓</pre>
    <div class="paso"><span class="res">a ≈ 2,37 m/s² · T ≈ 33,5 N</span></div>

    <h2>Problema · Bloque lanzado hacia arriba de un plano (1D4 2015)</h2>
    {enun('Un bloque de 500 g se dispara hacia arriba sobre un plano inclinado de 25° con una rapidez inicial de 10 m/s.',
          ['¿Hasta qué altura llegará el bloque, hasta detenerse, si el coeficiente de rozamiento dinámico es 0,15?', '¿Cuál es el mínimo coeficiente de rozamiento estático que impide que vuelva a bajar luego de detenerse?'])}
    <div class="dos"><div>
    <h3>a) Altura</h3><div class="paso">Subiendo, el peso (componente sobre el plano) y el rozamiento apuntan hacia abajo del plano: lo frenan.</div>
    <pre class="cuenta">a = g (sen 25° + μ cos 25°) = {c(di['a'], 2)} m/s²
d = v₀² / (2a) = 100 / {c(2 * di['a'], 2)} = {c(di['d'], 2)} m
h = d · sen 25° = {c(di['h'], 2)} m</pre>
    <div class="paso">(Con energía: ½mv₀² = m g h + μ m g cos 25° · d da lo mismo.) <span class="res">h ≈ 3,86 m</span></div>
    <h3>b) μ estático mínimo</h3><div class="paso">Quieto arriba, el rozamiento estático tiene que equilibrar m g sen 25° con a lo sumo μₛ m g cos 25°:</div>
    <pre class="cuenta">μₛ ≥ tg 25° = {c(di['mus'], 3)}</pre>
    </div><div>{img(fig_disparo(), '100%')}</div></div>

    <h2>Problema · Disco movido por una cadena (1D4 2015)</h2>
    {enun('Un disco uniforme de M = 30 kg y R = 50 cm gira impulsado por una cadena conectada a un motor, sin rozamiento. Parte del reposo y, acelerando uniformemente, llega a 20 revoluciones por segundo a los 15 s. En ese instante calcular:',
          ['El torque ejercido por la cadena sobre el disco.', 'El trabajo del torque aplicado.', '¿Cuántas vueltas giró el disco?', '¿Cuánta energía cinética adquirió el disco en esos 15 s?'])}
    <div class="dos"><div>
    <pre class="cuenta">ω = 20 rev/s · 2π = {c(dc['w'], 1)} rad/s
α = ω / t = {c(dc['w'], 2)} / 15 = {c(dc['al'], 3)} rad/s²
I = ½ M R² = ½ · 30 · 0,5² = {c(dc['I'], 2)} kg·m²</pre>
    <h3>a) Torque</h3><pre class="cuenta">τ = I α = {c(dc['I'], 2)} · {c(dc['al'], 3)} = {c(dc['tau'], 1)} N·m</pre>
    <h3>c) Vueltas</h3><pre class="cuenta">θ = ½ α t² = {c(dc['th'], 1)} rad  →  {c(dc['vueltas'], 0)} vueltas</pre>
    <h3>b) y d) Trabajo y energía cinética</h3><pre class="cuenta">W = τ θ = {c(dc['W'], 0)} J      K = ½ I ω² = {c(dc['K'], 0)} J</pre>
    <div class="paso">Son iguales: el trabajo del torque es la energía cinética que gana el disco (no hay rozamiento). <span class="res">≈ 29,6 kJ</span></div>
    </div><div>{img(fig_disco_cadena(), '100%')}</div></div>

    <h2>Problema · Bloque empujado con una fuerza horizontal (1Q1 2014 y 2015)</h2>
    {enun('Un bloque de 3,00 kg sube 2,00 m por una pendiente de 37° bajo la acción de una fuerza externa constante de 40,0 N, horizontal (como en la figura). El coeficiente de fricción es 0,1. Calcular:',
          ['El trabajo hecho por la fuerza externa.', 'La energía que se pierde por fricción.', 'El cambio de energía cinética del bloque.'])}
    <div class="dos"><div>
    <div class="paso">Ojo: la fuerza es <b>horizontal</b>, así que una parte empuja el bloque contra el plano y aumenta la normal.</div>
    <pre class="cuenta">F paralela al plano = F cos 37° = {c(fh['Fpar'], 2)} N
F contra el plano = F sen 37° = {c(fh['Fperp'], 2)} N
N = m g cos 37° + F sen 37° = {c(fh['N'], 2)} N
f = μ N = {c(fh['f'], 3)} N</pre>
    <h3>a) Trabajo de F</h3><pre class="cuenta">W_F = F · d · cos 37° = {c(fh['WF'], 2)} J</pre>
    <h3>b) Energía perdida por fricción</h3><pre class="cuenta">f · d = {c(-fh['Wf'], 2)} J       (W_f = −{c(-fh['Wf'], 2)} J)</pre>
    <h3>c) Cambio de energía cinética (teorema trabajo–energía)</h3>
    <pre class="cuenta">W_P = −m g d sen 37° = {c(fh['WP'], 2)} J
ΔK = W_F + W_P + W_f = {c(fh['WF'], 2)} − {c(-fh['WP'], 2)} − {c(-fh['Wf'], 2)} = {c(fh['dK'], 2)} J</pre>
    <div class="paso"><span class="res">W_F ≈ 63,9 J · pérdida ≈ 9,5 J · ΔK ≈ 19,0 J</span> (la normal no trabaja: es perpendicular al desplazamiento)</div>
    </div><div>{img(fig_fuerza_horizontal(), '100%')}</div></div>

    <h2>Problema · Bala que se incrusta en un bloque con resorte (1Q1 2014, 1S4 2014 y 1Q1 2015)</h2>
    {enun('Una bala de 12,0 g se dispara horizontalmente contra un bloque de madera de 100,0 g unido a un resorte de constante 150 N/m, en reposo. La bala queda incrustada y el sistema bala-bloque comprime el resorte 80 cm (sin rozamiento).',
          ['¿Cuál es la velocidad inicial de la bala?', '¿Cuánta energía mecánica se transformó en calor?'])}
    {img(fig_bala(), '62%')}
    <div class="paso">Se resuelve en dos etapas: el <b>choque</b> (plástico: se conserva la cantidad de movimiento, no la energía) y después la <b>compresión</b> del resorte (se conserva la energía).</div>
    <pre class="cuenta">Compresión:  ½ (m + M) V² = ½ k x²  →  V = x √(k / (m + M)) = 0,8 · √(150 / 0,112) = {c(ba['V'], 2)} m/s
Choque:      m v₀ = (m + M) V  →  v₀ = 0,112 · {c(ba['V'], 2)} / 0,012 = {c(ba['v0'], 1)} m/s</pre>
    <h3>b) Energía transformada en calor (en el choque)</h3>
    <pre class="cuenta">K antes = ½ m v₀² = {c(ba['Ki'], 1)} J      K después = ½ k x² = {c(ba['Ue'], 1)} J
Q = {c(ba['Ki'], 1)} − {c(ba['Ue'], 1)} = {c(ba['Q'], 0)} J</pre>
    <div class="paso"><span class="res">v₀ ≈ 273 m/s · Q = 400 J</span> (casi el 90 % de la energía de la bala se pierde en el choque)</div>

    <h2>Problema · Masa que cuelga de una polea con inercia (1Q1 2014)</h2>
    {enun('Una masa m = 400 g cuelga de una polea de radio r = 15 cm; parte del reposo desde 2 m de altura y tarda 3,5 s en llegar al piso.',
          ['Realizar los diagramas de cuerpo libre de la polea y de la masa.', 'Calcular el torque aplicado a la polea.', 'Calcular el momento de inercia de la polea.', 'Calcular la aceleración de la masa.'])}
    <div class="dos"><div>
    <h3>a) DCL</h3><div class="paso"><b>Masa:</b> peso m g hacia abajo y tensión T hacia arriba. <b>Polea:</b> la tensión T tangente al borde (hace el torque), su peso y la reacción del eje (no hacen torque respecto del eje).</div>
    <h3>d) Aceleración (MRUV desde el reposo)</h3><pre class="cuenta">h = ½ a t²  →  a = 2h / t² = 4 / 12,25 = {c(pm['a'], 4)} m/s²</pre>
    <h3>b) Torque</h3><pre class="cuenta">masa:  m g − T = m a  →  T = 0,4 (9,8 − {c(pm['a'], 3)}) = {c(pm['T'], 3)} N
τ = T · r = {c(pm['tau'], 3)} N·m</pre>
    <h3>c) Momento de inercia</h3><pre class="cuenta">α = a / r = {c(pm['al'], 3)} rad/s²      I = τ / α = {c(pm['I'], 3)} kg·m²</pre>
    </div><div>{img(fig_polea_masa(), '80%')}</div></div>

    <h2>Problema · Rueda que arranca con un torque constante (1Q1 2015 y 1S4 2014)</h2>
    {enun('Una rueda en forma de disco de 7,0 cm de radio y 2,0 kg empieza a moverse desde el reposo bajo un momento torsor constante de 0,60 N·m.',
          ['¿Cuánto tarda en alcanzar 1200 rpm?', '¿Cuántas vueltas dio hasta ese instante?', '¿Qué energía cinética adquirió el disco?'])}
    <pre class="cuenta">I = ½ M R² = ½ · 2 · 0,07² = {c(ru['I'], 4)} kg·m²      α = τ / I = {c(ru['al'], 1)} rad/s²
ω = 1200 rpm = 1200 · 2π / 60 = {c(ru['w'], 1)} rad/s
a) t = ω / α = {c(ru['t'], 2)} s
b) θ = ω² / (2α) = {c(ru['th'], 1)} rad  →  {c(ru['vueltas'], 2)} vueltas
c) K = ½ I ω² = {c(ru['K'], 1)} J        (= τ θ ✓)</pre>

    <h2>Problema · Bloque en un plano con rozamiento y otro colgando (1S4 2014)</h2>
    {enun('Dos bloques A y B de 50,0 kg y 100,0 kg se conectan como en la figura. El coeficiente de fricción entre A y la pendiente (37°) es 0,25. Se desprecian la inercia de la polea y la masa de la cuerda.',
          ['Hacer los diagramas de cuerpo libre de ambos bloques.', 'Calcular la aceleración del sistema.', 'Determinar el cambio de energía cinética del bloque A cuando se mueve de C a D, una distancia de 20 m.'])}
    <div class="dos"><div>
    <div class="paso"><b>DCL.</b> A: peso (P sen 37° hacia abajo del plano), normal, tensión hacia la polea y rozamiento hacia abajo del plano (A sube porque B es más pesado). B: peso y tensión.</div>
    <pre class="cuenta">B:  m_B g − T = m_B a
A:  T − m_A g sen 37° − μ m_A g cos 37° = m_A a
a = (980 − {c(ab['PAx'], 1)} − {c(ab['fA'], 1)}) / 150 = {c(ab['a'], 2)} m/s²
T = m_B (g − a) = {c(ab['T'], 1)} N
c) ΔK_A = (fuerza neta sobre A) · d = m_A a d = 50 · {c(ab['a'], 3)} · 20 = {c(ab['dK'], 0)} J</pre>
    </div><div>{img(fig_A_B(), '100%')}</div></div>
    '''
    h += '''
    <h2>Teóricos · temas para desarrollar</h2>
    <h3>Momento de inercia (1D4 2018, 1T1 2018 y 2016–2017)</h3>
    <div class="teo"><b>Definición:</b> I = Σ mᵢ rᵢ² para partículas (rᵢ, la distancia de cada una al eje) e I = ∫ r² dm para un sólido. Se mide en kg·m².
    <br><b>Interpretación:</b> es la <b>inercia de rotación</b>: cuánto le cuesta a un cuerpo cambiar su velocidad angular. Igual que la masa en la traslación (F = m a ↔ τ = I α; p = m v ↔ L = I ω; K = ½ m v² ↔ K = ½ I ω²).
    <br><b>Diferencias con la masa:</b> la masa es una sola para el cuerpo; I depende de cómo está repartida la masa <b>respecto del eje</b>: cambia si se cambia el eje (y más lejos del eje, más I). Ejemplos: disco ½ M R², aro M R², barra respecto del centro M L²/12 y respecto de un extremo M L²/3, esfera maciza 2/5 M R².
    <br><b>2ª ley para un sólido que gira:</b> Στ = I α (τ = r × F).
    <br><b>¿Si cambiamos el eje cambia I?</b> Sí. Con un eje paralelo al que pasa por el centro de masa, <b>teorema de Steiner</b>: I = I_cm + M d². Es útil cuando el cuerpo no gira alrededor de su centro de masa (una puerta en sus bisagras, un péndulo físico, una barra que gira por un extremo): I_extremo = M L²/12 + M (L/2)² = M L²/3.</div>
    <h3>Impulso y cantidad de movimiento (1D5 2018 y 1T1 2017)</h3>
    <div class="teo"><b>Cantidad de movimiento:</b> p = m v (vector, kg·m/s). <b>Impulso:</b> J = ∫ F dt = F_media · Δt (N·s), el área bajo la curva F(t).
    <br><b>Teorema del impulso:</b> J = Δp. Ejemplo de la pelota que rebota en una pared con la misma rapidez: Δp = m v − (−m v) = 2 m v hacia afuera de la pared; la fuerza media es 2 m v / Δt (cuanto menos dura el choque, mayor la fuerza).
    <br><b>2ª ley en función de p:</b> ΣF = dp/dt (así la escribió Newton; vale también si la masa cambia, como en un cohete).
    <br><b>Conservación:</b> si la fuerza externa neta sobre un sistema es cero, la cantidad de movimiento total se conserva: Σp antes = Σp después (choques y explosiones; las fuerzas internas se anulan de a pares).
    <br><b>Relación con la energía cinética:</b> K = p² / (2m) (o p = √(2 m K)). En un choque plástico se conserva p pero no K.</div>
    <h3>Centro de masa (recuperatorio 2017)</h3>
    <div class="teo"><b>Partículas:</b> r_cm = Σ mᵢ rᵢ / M (en coordenadas: x_cm = Σ mᵢ xᵢ / M, etc.). <b>Sólido:</b> r_cm = (1/M) ∫ r dm; en cuerpos homogéneos y simétricos está en el centro de simetría.
    <br><b>Movimiento:</b> v_cm = Σ mᵢ vᵢ / M = P/M y a_cm = Σ mᵢ aᵢ / M. <b>2ª ley para el sistema:</b> ΣF_ext = M a_cm.
    <br><b>Conclusión:</b> el centro de masa se mueve como una partícula con toda la masa sobre la que actúan solo las fuerzas externas (las internas se anulan). Ej.: una granada que explota en el aire: su centro de masa sigue la misma parábola.</div>
    <h2>Teóricos · preguntas</h2>
    <h3>¿Cuál de estas magnitudes es un vector? Velocidad angular, impulso, aceleración angular, cantidad de movimiento, momento cinético, torque</h3>
    <div class="teo"><b>Todas.</b> Las angulares (ω, α, L, τ) tienen la dirección del eje de giro, con el sentido de la regla de la mano derecha.</div>
    <h3>Newton escribió su 2ª ley así: ΣF = dp/dt. ¿Cómo se interpreta? Ejemplo</h3>
    <div class="teo">La fuerza neta es la rapidez con que cambia la cantidad de movimiento. Si la masa es constante, dp/dt = m dv/dt = m a. Ejemplos: frenar con una colchoneta en lugar de contra el piso (más tiempo, menos fuerza para el mismo Δp); un cohete que pierde masa.</div>
    <h3>Si un sólido gira, ¿necesariamente hay un torque neto? ¿Tiene energía cinética?</h3>
    <div class="teo">No: si gira con ω constante (sin rozamiento) el torque neto es cero, igual que un cuerpo en MRU no necesita fuerza neta. El torque hace falta para <b>cambiar</b> ω (Στ = I α). Sí tiene energía cinética: K = ½ I ω².</div>
    <h3>¿Qué es la cantidad de movimiento angular o momento cinético? Dirección y sentido. ¿Se conserva?</h3>
    <div class="teo">L = r × p para una partícula; para un sólido que gira alrededor de un eje fijo, L = I ω. Dirección: la del eje, con el sentido de la regla de la mano derecha (los dedos siguen el giro, el pulgar marca L). Se conserva cuando el <b>torque externo neto es cero</b> (Στ = dL/dt). Ej.: la patinadora que cierra los brazos: baja I, sube ω para que I ω siga igual.</div>
    <h3>El momento de inercia de un sólido, ¿de qué depende? ¿Es constante?</h3>
    <div class="teo">Depende de la masa, de cómo está repartida y del eje de giro. Para un cuerpo rígido y un eje dado es constante; cambia si cambia el eje o si el cuerpo cambia la distribución de su masa (la patinadora).</div>
    <h3>La 2ª ley de Newton para un sistema de partículas</h3>
    <div class="teo">ΣF_ext = M a_cm: solo las fuerzas externas cambian el movimiento del centro de masa; las internas se anulan de a pares (acción y reacción).</div>
    <h3>¿De qué depende la energía mecánica de un oscilador armónico ideal? ¿Es constante?</h3>
    <div class="teo">E = ½ k A²: depende de la constante del resorte y de la amplitud. Es constante (sin rozamiento): se va pasando de potencial elástica (máxima en los extremos, donde v = 0) a cinética (máxima en el equilibrio, donde x = 0).</div>
    <h3>Ecuación de la posición de un oscilador masa-resorte con A = 2 m, k = 9 N/m, m = 1 kg y fase 0. Graficar</h3>
    '''
    h += f'''<div class="dos"><div><pre class="cuenta">ω = √(k/m) = √(9/1) = 3 rad/s
x(t) = A cos(ω t + φ) = 2 cos(3 t)   [m]
T = 2π/ω = {c(2 * math.pi / 3, 2)} s      f = 1/T = {c(3 / (2 * math.pi), 2)} Hz</pre></div><div>{img(fig_oscilador(), '100%')}</div></div>'''
    h += '''
    <h3>Fluidos · la fuerza de empuje, ¿de qué depende?</h3>
    <div class="teo">Del principio de Arquímedes: E = ρ_fluido · V_sumergido · g. Depende de la densidad del fluido y del volumen sumergido; no depende del material ni de la masa del objeto, ni de la profundidad (si está totalmente sumergido).</div>
    <h3>Fluidos · ¿qué expresa P + ½ ρ v² + ρ g h = constante y para qué fluidos vale?</h3>
    <div class="teo">Es la <b>ecuación de Bernoulli</b>: la conservación de la energía por unidad de volumen a lo largo de una línea de corriente (presión + energía cinética + energía potencial por unidad de volumen). Vale para un fluido <b>ideal</b>: incompresible, no viscoso, en flujo estacionario (laminar) e irrotacional.</div>
    <h3>Fluidos · ¿por qué una bolita de metal de 10 g se hunde y un barco de 10 t flota?</h3>
    <div class="teo">Flota lo que puede desalojar un peso de agua igual a su propio peso antes de quedar sumergido. La bolita es maciza y más densa que el agua: el empuje de su volumen es menor que su peso. El barco es hueco: su densidad media (con el aire de adentro) es menor que la del agua, así que se hunde solo hasta que el agua desalojada pesa 10 t.</div>
    '''
    return h


# ───────────────────────── Quiz ─────────────────────────
def preguntas():
    pp, di, dc, fh, ba, pm, ru, ab = k_poleas_plano(), k_disparo(), k_disco_cadena(), k_fuerza_horizontal(), k_bala(), k_polea_masa(), k_rueda(), k_A_B()
    U = []
    U.append(('Trabajo y energía', 'Trabajo de fuerzas, rozamiento, teorema trabajo–energía y energía mecánica', [
        num('Un bloque de <b>3 kg</b> sube <b>2 m</b> por un plano de <b>37°</b> empujado por una fuerza <b>horizontal de 40 N</b>; μ = 0,1. Calculá el trabajo de F, la energía perdida por fricción y el cambio de energía cinética.',
            f'W_F = {r("63,9")} J; pérdida = {r("9,5")} J; ΔK = {r("19,0")} J',
            f'F es horizontal: su componente sobre el plano es F cos 37° y la que empuja contra el plano, F sen 37°.<br>N = m g cos 37° + F sen 37° = {c(fh["N"], 2)} N → f = μN = {c(fh["f"], 2)} N.<br>W_F = F d cos 37° = {c(fh["WF"], 2)} J. Pérdida = f d = {c(-fh["Wf"], 2)} J. W_P = −m g d sen 37° = {c(fh["WP"], 2)} J.<br>ΔK = W_F + W_P + W_f = <b>{c(fh["dK"], 2)} J</b>.', P14Q),
        num('Un bloque de <b>500 g</b> se lanza hacia arriba de un plano de <b>25°</b> a <b>10 m/s</b>, con μ<sub>k</sub> = 0,15. ¿Hasta qué altura llega? ¿Qué μ<sub>s</sub> mínimo hace falta para que no vuelva a bajar?',
            f'h = {r("3,86")} m; μs ≥ {r("0,47")}',
            f'a = g (sen 25° + μ cos 25°) = {c(di["a"], 2)} m/s²; d = v₀²/(2a) = {c(di["d"], 2)} m; h = d sen 25° = <b>{c(di["h"], 2)} m</b>.<br>Para quedar quieto: μₛ ≥ tg 25° = <b>{c(di["mus"], 3)}</b>.', P15D),
        vf('Si sobre un cuerpo actúa rozamiento, su energía mecánica se conserva.', False,
           'Con rozamiento la energía mecánica disminuye: lo que se pierde es el trabajo del rozamiento (se transforma en calor). E final = E inicial + W_roz, con W_roz &lt; 0.', PRAC),
        una('En el plano inclinado con una fuerza <b>horizontal</b> que empuja el bloque hacia arriba, ¿cómo es la normal?', ['*Mayor que m g cos θ: una parte de la fuerza aprieta el bloque contra el plano', 'Igual a m g cos θ siempre', 'Menor que m g cos θ', 'Igual al peso'],
            'N = m g cos θ + F sen θ. Por eso el rozamiento es mayor que si la fuerza fuera paralela al plano. Es el error más común en este problema.', P15Q),
    ]))
    U.append(('Sistemas de partículas y choques', 'Cantidad de movimiento, impulso, choques, centro de masa y sistemas con poleas', [
        num('Una bala de <b>12 g</b> se incrusta en un bloque de <b>100 g</b> unido a un resorte de <b>k = 150 N/m</b>, y juntos lo comprimen <b>80 cm</b>. ¿Cuál era la velocidad de la bala? ¿Cuánta energía se transformó en calor?',
            f'v₀ = {r("273")} m/s; Q = {r("400")} J',
            f'Compresión (se conserva E): ½(m+M)V² = ½kx² → V = {c(ba["V"], 2)} m/s.<br>Choque plástico (se conserva p): m v₀ = (m+M) V → v₀ = <b>{c(ba["v0"], 1)} m/s</b>.<br>Calor = ½ m v₀² − ½ k x² = {c(ba["Ki"], 1)} − 48 = <b>400 J</b>.', P14Q),
        num('Bloques unidos por una cuerda: <b>m₁ = 20 kg</b> en un plano de <b>30°</b> y <b>m₂ = 10 kg</b> arriba, en la horizontal; μ = 0,1 en las dos superficies. Calculá la aceleración y la tensión.',
            f'a = {r("2,37")} m/s²; T = {r("33,5")} N',
            f'Tira m₁ g sen 30° = 98 N; frenan f₁ = μ m₁ g cos 30° = {c(pp["f1"], 2)} N y f₂ = μ m₂ g = 9,8 N.<br>a = (98 − {c(pp["f1"], 2)} − 9,8)/30 = <b>{c(pp["a"], 2)} m/s²</b>; T = f₂ + m₂ a = <b>{c(pp["T"], 1)} N</b>.', P15D),
        num('El bloque A (<b>50 kg</b>) está en un plano de <b>37°</b> con μ = 0,25, unido por una polea a B (<b>100 kg</b>) que cuelga. Calculá la aceleración y el cambio de energía cinética de A en <b>20 m</b>.',
            f'a = {r("3,92")} m/s²; ΔK_A = {r("3915")} J',
            f'a = (m_B g − m_A g sen 37° − μ m_A g cos 37°)/(m_A + m_B) = (980 − {c(ab["PAx"], 1)} − {c(ab["fA"], 1)})/150 = <b>{c(ab["a"], 2)} m/s²</b>.<br>ΔK_A = m_A a d = 50 · {c(ab["a"], 3)} · 20 = <b>{c(ab["dK"], 0)} J</b> (T = {c(ab["T"], 1)} N).', P14S),
        modelo('Definí impulso y cantidad de movimiento, enunciá el teorema del impulso (con el ejemplo de una pelota que rebota en una pared) y la conservación de la cantidad de movimiento.',
               'p = m v; J = ∫F dt = F_media Δt. Teorema: J = Δp. La pelota que rebota con la misma rapidez: Δp = 2 m v (hacia afuera de la pared), F_media = 2 m v / Δt. Si la fuerza externa neta es cero, la cantidad de movimiento total del sistema se conserva (choques, explosiones).',
               'La 2ª ley en función de p: ΣF = dp/dt.', T18),
        una('¿Qué relación hay entre la cantidad de movimiento y la energía cinética de un cuerpo?', ['*K = p² / (2m)', 'K = p · m', 'K = p / 2', 'No hay relación'],
            'K = ½ m v² y p = m v → K = p²/(2m). Dos cuerpos con la misma p: el de menos masa tiene más energía cinética.', T18),
        vf('En un choque plástico (los cuerpos quedan pegados) se conservan la cantidad de movimiento y la energía cinética.', False,
           'Se conserva la cantidad de movimiento (las fuerzas del choque son internas), pero no la energía cinética: parte se transforma en calor y deformación. En la bala que se incrusta se pierde casi el 90 %.', PRAC),
        modelo('¿Qué es el centro de masa de un sistema de partículas y cómo se mueve? Escribí la 2ª ley de Newton para un sistema de partículas.',
               'r_cm = Σ mᵢ rᵢ / M (para un sólido, ∫ r dm / M). v_cm = P/M. ΣF_ext = M a_cm: el centro de masa se mueve como una partícula con toda la masa sobre la que actúan solo las fuerzas externas; las internas se anulan.',
               'Ej.: una granada que explota en el aire: su centro de masa sigue la misma parábola.', TREC),
    ]))
    U.append(('Rotación del sólido rígido', 'Momento de inercia, Steiner, torque, energía de rotación y momento angular', [
        num('Un disco de <b>30 kg</b> y <b>R = 50 cm</b> parte del reposo y, acelerando uniformemente, llega a <b>20 rev/s</b> en <b>15 s</b>. Calculá el torque, las vueltas y la energía cinética.',
            f'τ = {r("31,4")} N·m; {r("150")} vueltas; K = {r("29,6")} kJ',
            f'ω = 20·2π = {c(dc["w"], 1)} rad/s; α = ω/t = {c(dc["al"], 3)} rad/s²; I = ½MR² = 3,75 kg·m².<br>τ = Iα = <b>{c(dc["tau"], 1)} N·m</b>; θ = ½αt² = {c(dc["th"], 1)} rad = <b>150 vueltas</b>; K = ½Iω² = <b>{c(dc["K"], 0)} J</b> (= τθ, el trabajo del torque).', P15D),
        num('Una rueda (disco) de <b>7 cm</b> y <b>2 kg</b> arranca del reposo con un torque constante de <b>0,6 N·m</b>. ¿Cuánto tarda en llegar a <b>1200 rpm</b>? ¿Cuántas vueltas da? ¿Qué energía cinética tiene?',
            f't = {r("1,03")} s; {r("10,3")} vueltas; K = {r("38,7")} J',
            f'I = ½MR² = {c(ru["I"], 4)} kg·m²; α = τ/I = {c(ru["al"], 1)} rad/s²; ω = 1200 rpm = {c(ru["w"], 1)} rad/s.<br>t = ω/α = <b>{c(ru["t"], 2)} s</b>; θ = ω²/(2α) = {c(ru["th"], 1)} rad = <b>{c(ru["vueltas"], 2)} vueltas</b>; K = ½Iω² = <b>{c(ru["K"], 1)} J</b>.', P15Q),
        num('Una masa de <b>400 g</b> cuelga de una polea de <b>r = 15 cm</b>; parte del reposo y baja <b>2 m</b> en <b>3,5 s</b>. Calculá la aceleración, el torque sobre la polea y su momento de inercia.',
            f'a = {r("0,327")} m/s²; τ = {r("0,568")} N·m; I = {r("0,261")} kg·m²',
            f'a = 2h/t² = <b>{c(pm["a"], 4)} m/s²</b>. T = m(g − a) = {c(pm["T"], 3)} N; τ = T r = <b>{c(pm["tau"], 3)} N·m</b>.<br>α = a/r = {c(pm["al"], 3)} rad/s²; I = τ/α = <b>{c(pm["I"], 3)} kg·m²</b>.', P14Q),
        modelo('Momento de inercia: definición, interpretación física, similitudes y diferencias con la masa, y la 2ª ley de Newton para un sólido que gira.',
               'I = Σ mᵢ rᵢ² (o ∫ r² dm). Es la inercia de rotación: lo que cuesta cambiar ω (τ = Iα, como F = ma). A diferencia de la masa, depende de cómo está repartida la masa respecto del eje: cambia con el eje. 2ª ley para la rotación: Στ = I α.',
               'Disco ½MR², aro MR², barra (centro) ML²/12, barra (extremo) ML²/3.', T18),
        una('¿En qué casos es útil el teorema de Steiner (ejes paralelos)?', ['*Cuando el cuerpo gira alrededor de un eje paralelo al que pasa por su centro de masa: I = I_cm + M d²', 'Para calcular la masa de un sólido', 'Solo cuando el eje pasa por el centro de masa', 'Para calcular el torque'],
            'Ej.: una barra que gira por un extremo: I = ML²/12 + M(L/2)² = ML²/3. Una puerta en sus bisagras, un péndulo físico.', T18),
        una('Un sólido gira con velocidad angular constante, sin rozamiento. ¿Hay un torque neto? ¿Tiene energía cinética?', ['*No hay torque neto; sí tiene energía cinética, ½ I ω²', 'Hay torque neto y tiene energía cinética', 'No hay torque y no tiene energía cinética', 'Hay torque neto pero no energía cinética'],
            'El torque hace falta para cambiar ω (Στ = Iα); con ω constante, α = 0. Igual que un MRU no necesita fuerza neta.', T18),
        modelo('¿Qué es la cantidad de movimiento angular (momento cinético)? ¿Cómo se determina su dirección y sentido? ¿Cuándo se conserva?',
               'L = r × p; para un sólido con eje fijo, L = I ω. Dirección: la del eje de giro, sentido por la regla de la mano derecha. Se conserva si el torque externo neto es cero (Στ = dL/dt): la patinadora que cierra los brazos baja I y sube ω.',
               'Es la versión rotacional de la cantidad de movimiento.', T18),
        una('¿Cuáles de estas magnitudes son vectores: velocidad angular, impulso, aceleración angular, cantidad de movimiento, momento cinético y torque?', ['*Todas', 'Solo el impulso y la cantidad de movimiento', 'Ninguna de las angulares', 'Solo el torque'],
            'Las angulares (ω, α, L, τ) tienen la dirección del eje, con el sentido de la regla de la mano derecha.', T17),
    ]))
    U.append(('Movimiento oscilatorio', 'Movimiento armónico simple: posición, período y energía', [
        num('Un oscilador masa-resorte ideal tiene <b>A = 2 m</b>, <b>k = 9 N/m</b>, <b>m = 1 kg</b> y fase 0. Escribí x(t) y calculá el período.',
            f'x(t) = 2 cos(3t) m; T = {r("2,09")} s',
            'ω = √(k/m) = 3 rad/s → x(t) = A cos(ωt + φ) = <b>2 cos(3t)</b>. T = 2π/ω = <b>2,09 s</b>; f = 0,48 Hz.', T18),
        modelo('¿De qué depende la energía mecánica de un oscilador armónico ideal? ¿Es constante?',
               'E = ½ k A²: depende de la constante del resorte y de la amplitud. Es constante: se pasa de potencial elástica (máxima en los extremos) a cinética (máxima en el equilibrio).',
               'En los extremos v = 0; en x = 0 la velocidad es máxima: v_máx = A ω.', T18),
        una('Si se cuadruplica la masa de un oscilador masa-resorte, el período…', ['*Se duplica', 'Se cuadruplica', 'Se reduce a la mitad', 'No cambia'],
            'T = 2π √(m/k): con 4m, T es √4 = 2 veces mayor. La amplitud no influye en el período.', PRAC),
    ]))
    U.append(('Estática', 'Condiciones de equilibrio, torque y cuerpos apoyados', [
        una('¿Cuáles son las condiciones para que un cuerpo rígido esté en equilibrio?', ['*Que la suma de las fuerzas y la suma de los torques (respecto de cualquier punto) sean cero', 'Que la suma de las fuerzas sea cero', 'Que la suma de los torques sea cero', 'Que no actúe ninguna fuerza'],
            'ΣF = 0 (no se traslada con aceleración) y Στ = 0 (no empieza a girar). Con ΣF = 0 solo, un par de fuerzas podría hacerlo girar.', PRAC),
        num('Una barra de <b>2 m</b> y peso despreciable está apoyada en sus extremos A y B. Se cuelga una carga de <b>300 N</b> a <b>0,5 m</b> de A. ¿Cuánto vale la reacción en cada apoyo?',
            f'R_A = {r("225")} N; R_B = {r("75")} N',
            'Torques respecto de A: R_B · 2 − 300 · 0,5 = 0 → R_B = <b>75 N</b>. Fuerzas: R_A + R_B = 300 → R_A = <b>225 N</b>. El apoyo más cercano a la carga soporta más.', PRAC),
        una('Al plantear Στ = 0, ¿respecto de qué punto conviene tomar los torques?', ['*Respecto del punto donde hay más fuerzas desconocidas: su torque es cero y desaparecen de la ecuación', 'Siempre respecto del centro de masa', 'Siempre respecto de un extremo', 'Da distinto según el punto, por eso hay uno solo correcto'],
            'En equilibrio la suma de torques es cero respecto de cualquier punto; elegir el punto de una incógnita la saca de la ecuación.', PRAC),
    ]))
    U.append(('Fluidos', 'Hidrostática, Pascal, empuje y Bernoulli', [
        num('¿Qué presión hay a <b>10 m</b> de profundidad en agua (ρ = 1000 kg/m³), sumando la atmosférica (101 300 Pa)?',
            f'P = {r("199 300")} Pa ≈ 2 atm',
            'Teorema fundamental de la hidrostática: P = P₀ + ρ g h = 101 300 + 1000 · 9,8 · 10 = <b>199 300 Pa</b> (casi el doble de la atmosférica).', PRAC),
        num('En una prensa hidráulica, el pistón chico tiene <b>10 cm²</b> y el grande <b>500 cm²</b>. ¿Qué fuerza hay que hacer en el chico para levantar <b>5000 N</b> en el grande?',
            f'F = {r("100")} N',
            'Principio de Pascal: la presión se transmite igual: F₁/A₁ = F₂/A₂ → F₁ = 5000 · 10/500 = <b>100 N</b>. Lo que se gana en fuerza se pierde en recorrido: el pistón chico baja 50 veces más.', PRAC),
        modelo('La fuerza de empuje que ejerce un fluido sobre un objeto completamente sumergido, ¿de qué depende?',
               'E = ρ_fluido · V_sumergido · g (Arquímedes): de la densidad del fluido y del volumen sumergido. No depende de la masa ni del material del objeto, ni de la profundidad.', '', T18),
        modelo('¿Qué expresa la ecuación P + ½ρv² + ρgh = constante y en qué fluidos vale?',
               'Es la ecuación de Bernoulli: la conservación de la energía por unidad de volumen a lo largo de una línea de corriente. Vale para fluidos ideales: incompresibles, no viscosos, en flujo estacionario e irrotacional.', '', T18),
        modelo('¿Por qué una bolita de metal de 10 g se hunde en el agua y un barco de 10 toneladas flota?',
               'La bolita es más densa que el agua: el empuje de su volumen es menor que su peso. El barco es hueco: su densidad media es menor que la del agua y se hunde solo hasta desalojar un peso de agua igual al suyo.', '', TREC),
    ]))
    orden = ['Trabajo y energía', 'Sistemas de partículas y choques', 'Rotación del sólido rígido', 'Estática', 'Movimiento oscilatorio', 'Fluidos']
    U.sort(key=lambda x: orden.index(x[0]))
    return U


GLOSARIO = [
    dict(t='Cantidad de movimiento', sig='p', que='p = m v [kg·m/s]. Se conserva si la fuerza externa neta es cero.', re=r'cantidad de movimiento|bala|choque|incrust', i=True),
    dict(t='Impulso', sig='J', que='J = F_media Δt = Δp [N·s]: el área bajo F(t).', re=r'impulso', i=True),
    dict(t='Choque plástico', que='Los cuerpos quedan pegados: se conserva p, no la energía cinética.', re=r'incrust|plástico|choque', i=True),
    dict(t='Momento de inercia', sig='I', que='I = Σ m r². Disco ½MR², aro MR², barra ML²/12 (centro) o ML²/3 (extremo). Steiner: I = I_cm + M d².', re=r'inercia|disco|rueda|polea|Steiner', i=True),
    dict(t='Dinámica de la rotación', que='Στ = I α; τ = r F sen θ; K = ½ I ω²; W = τ θ; L = I ω.', re=r'torque|torsor|gira|rpm|rev', i=True),
    dict(t='Cinemática de la rotación', que='ω = ω₀ + α t; θ = ω₀ t + ½ α t²; ω² = ω₀² + 2 α θ; v = ω r; a = α r; 1 vuelta = 2π rad.', re=r'rpm|vueltas|rev/s|acelerando', i=True),
    dict(t='Oscilador armónico', que='x = A cos(ωt + φ), ω = √(k/m), T = 2π/ω, E = ½ k A².', re=r'oscil|resorte|armónic', i=True),
    dict(t='Trabajo y energía', que='W = F d cos θ; ΔK = W_neto; con rozamiento E_final = E_inicial + W_roz.', re=r'trabajo|energ|fricción|rozamiento', i=True),
]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--pdf', action='store_true'); a = ap.parse_args()
    comprobar()
    U = preguntas()
    q = dict(titulo='Física 1 · 2º parcial', descripcion='Trabajo y energía, choques y sistemas, rotación del sólido y oscilaciones: los problemas y teóricos del 2º parcial de 2014 a 2018, con la resolución.',
             secciones=[seccion(*s) for s in U], glosario=GLOSARIO)
    with open(os.path.join(RAIZ, 'quiz', 'fisica1-2do-parcial.json'), 'w', encoding='utf-8') as f:
        json.dump(q, f, ensure_ascii=False, indent=1)
    print('quiz/fisica1-2do-parcial.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        css = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
        destino = os.path.join(MAT, 'p2', 'parciales', 'otros-anos-resueltos.pdf')
        pie = 'Física 1 · 2º parcial · parciales de 2014 a 2018 resueltos'
        n = html_a_pdf(css + doc() + '</body></html>', destino, pie, pie)
        print(os.path.relpath(destino, RAIZ), n, 'páginas')


if __name__ == '__main__':
    main()
