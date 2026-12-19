#!/usr/bin/env python3
"""DSI · 1º parcial · práctico: los casos resueltos de la cátedra, anotados «a mano» con el paso a paso.

- material/.../p1/practico/guia-paso-a-paso.pdf
      el Consultorio de Salud Mental (ejercicio tipo 1º parcial de la cátedra) con el enunciado marcado con colores y,
      para cada diagrama, arriba cómo se llega y abajo la solución con lo que va siempre resaltado. Al final, el machete.
- material/.../p1/practico/caso-gestion-de-eventos-resuelto.pdf y caso-estrella-de-la-muerte-resuelto.pdf
      los otros dos casos, con las mismas marcas; la secuencia de cada uno va en una sola hoja larga.

Los PDF originales de la cátedra están en herramientas/quiz/fuentes/dsi-casos/. Las anotaciones se dibujan con anotar.py.
Las posiciones de los diagramas (que son imágenes) están medidas con el ancho de la imagen = 1000.

Desde la raíz:  python3 herramientas/quiz/dsi1_anotados.py
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import pymupdf  # noqa: E402
from anotar import (Hoja, armar, buscar, caja_de, anotar_pdf, AZUL, ROJO, VERDE, GRIS,  # noqa: E402
                    AMARILLO, VERDE_R, CELESTE_R, ROSA_R)

RAIZ = os.path.dirname(os.path.dirname(AQUI))
FUENTES = os.path.join(AQUI, 'fuentes', 'dsi-casos')
SALIDA = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p1', 'practico')
MARGEN = 205            # ancho de la franja de apuntes a la derecha de las hojas del enunciado


def imagen(doc, n_hoja, minimo=500):
    """los bytes de la imagen grande de una hoja (el diagrama)"""
    ims = [doc.extract_image(info['xref']) for info in doc[n_hoja].get_image_info(xrefs=True)]
    im = max(ims, key=lambda i: i['width'] * i['height'])
    if im['width'] < minimo:
        raise ValueError(f'la hoja {n_hoja + 1} no tiene imagen grande')
    return im['image'], im['width'], im['height']


class Diagrama:
    """ubica una imagen en la hoja y traduce las posiciones medidas (ancho de la imagen = 1000) a puntos"""

    def __init__(self, hoja, datos, x, y, ancho):
        self.h, self.x, self.y, self.k = hoja, x, y, ancho / 1000
        hoja.fondo = ('img', datos, (x, y, ancho))

    def p(self, nx, ny):
        return self.x + nx * self.k, self.y + ny * self.k

    def r(self, x0, y0, x1, y1):
        return (*self.p(x0, y0), *self.p(x1, y1))


def hoja_enunciado(src, n):
    """la hoja del enunciado tal cual, con la franja de apuntes a la derecha"""
    w, alto = src[n].rect.width, src[n].rect.height
    return Hoja(w + MARGEN, alto, ('pdf', src, n, (0, 0, 1)), margen=(w + 2, w + MARGEN))


def nota_margen(h, y, texto, desde=None, tam=14.5, color=AZUL, flecha_a=None, ancho=None):
    """una nota en la franja de apuntes; flecha_a = (x, y) a donde apunta"""
    x = h.W - MARGEN + 12
    h.nota(x, y, texto, tam, ancho=ancho or MARGEN - 20, color=color)
    if flecha_a:
        h.flecha(x - 2, y + tam * .55, flecha_a[0] + 3, flecha_a[1], color=color, curva=.12, ancho=1.2)
    return h


# ═════════════════════════ Guía paso a paso: Consultorio de Salud Mental ═════════════════════════
def guia_salud_mental():
    src = pymupdf.open(os.path.join(FUENTES, 'caso-salud-mental-resuelto.pdf'))
    hojas = []

    # ── 1 · cómo encarar el práctico ──
    h = Hoja(595, 842)
    h.titulo(62, 30, 'Paso a paso del práctico', 30, ancho_linea=250)
    h.nota(62, 84, 'Toman siempre lo mismo: un caso con glosario, <b>reglas de negocio (RN)</b> y la descripción de '
           'un <b>caso de uso (CU)</b>. Y tres consignas:', 16, ancho=480)
    h.nota(80, 128, '<ol><li><b>Máquina de estados</b> de UNA clase <span style="color:#64748b">(≈ 20 pts)</span></li>'
           '<li><b>Vista de análisis</b> = diagrama de clases <span style="color:#64748b">(≈ 25 pts)</span></li>'
           '<li><b>Diagrama de secuencia</b> del CU <span style="color:#64748b">(≈ 25 pts)</span> <i>← el que más pesa</i></li></ol>', 16, ancho=460)
    h.nota(62, 216, 'Se puede empezar por cualquiera, pero conviene este orden:', 16, ancho=480)
    for i, (t, y) in enumerate([('máquina de estados', 246), ('diagrama de clases', 272), ('diagrama de secuencia', 298),
                                ('volver a las clases: que tengan los <u>mismos métodos</u> que la secuencia', 324)], 1):
        h.numero(92, y + 10, i)
        h.nota(108, y, t, 16, ancho=420)
    h.titulo(62, 372, 'Cómo leer el enunciado (con colores)', 21, ancho_linea=300)
    filas = [(AMARILLO, 'la clase que piden y lo que va <b>siempre</b>'),
             (VERDE_R, 'los <b>estados</b> (salen de las RN y de la descripción)'),
             (CELESTE_R, 'los <b>pasos del CU</b> → los mensajes de la secuencia')]
    for i, (c, t) in enumerate(filas):
        y = 416 + i * 30
        h.resaltar([(80, y + 3, 128, y + 17)], c)
        h.nota(140, y - 2, t, 16, ancho=400)
    h.velo((78, 508, 130, 524)); h.caja((78, 508, 130, 524), GRIS, 1)
    h.nota(140, 502, 'lo que <b>no se usa</b> en el 1º parcial (objetivo, alcances, informes, flujos alternativos): '
           'se lee rápido y se sigue', 16, ancho=400)
    h.titulo(62, 572, 'Leer bien TODO', 21, ROJO, ancho_linea=150)
    h.nota(62, 606, 'Los estados y las transiciones salen <b>casi todos de las RN</b>, pero algunos están en la descripción '
           '(«se crean como libres», «se marca como no asistido»). Cada vez que leas <b>«queda / pasa a / se registra como / '
           'se marca como»</b>, marcalo en verde.', 16, ancho=480, color=ROJO)
    h.titulo(62, 700, 'Este ejemplo', 21, ancho_linea=130)
    h.nota(62, 734, 'Consultorio de Salud Mental (ejercicio tipo 1º parcial de la cátedra, 2025). Primero el enunciado marcado; '
           'después cada diagrama: <b>arriba cómo se llega</b> y <b>abajo la solución</b> de la cátedra con lo que va siempre resaltado.', 16, ancho=480)
    hojas.append(h)

    # ── 2 · enunciado, hoja 1 ──
    p = src[0]
    h = hoja_enunciado(src, 0)
    r = buscar(p, 'máquina de estados de la clase'); t = buscar(p, 'Turno', 0)
    h.resaltar(r + t)
    nota_margen(h, 120, '<b>① ¿De qué clase?</b> → <u>Turno</u>. Toda la máquina es de Turno.', flecha_a=(t[0][2], t[0][3] - 4))
    r = buscar(p, 'clases necesarias para dar soporte al')
    h.resaltar(r)
    nota_margen(h, 166, '<b>②</b> NO todo el dominio: solo las clases que usa el CU y la máquina.', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'Modele el escenario descripto en el caso de uso')
    h.resaltar(r)
    nota_margen(h, 212, '<b>③</b> el escenario = los pasos del CU (hoja 4).', flecha_a=(r[0][2], r[0][3] - 4))
    nota_margen(h, 304, 'Glosario y descripción → las <b>clases</b> y sus atributos (Profesional: nombre, apellido, matrícula…)', color=GRIS)
    r = buscar(p, 'se crean todos los turnos como libres')
    h.resaltar(r, VERDE_R)
    c = buscar(p, 'crean'); h.circulo(c[0], AZUL, 1.3, 3)
    nota_margen(h, 432, '<b>Estado inicial!</b> se crea → <u>Libre</u>. Con <b>new()</b>.', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'inhabilitar los turnos')
    h.resaltar(r, VERDE_R)
    nota_margen(h, 504, '→ Inhabilitado', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'como no disponibles'); h.resaltar(r, VERDE_R)
    r2 = buscar(p, 'los turnos se cancelan'); h.resaltar(r2, VERDE_R)
    r3 = buscar(p, 'Si estaban solicitados'); h.resaltar(r3, VERDE_R)
    nota_margen(h, 600, 'Libre → <b>NoDisponible</b><br>Solicitado → <b>Cancelado</b>', flecha_a=(r2[0][2], r2[0][3] - 4))
    r = buscar(p, 'cancelar turnos que han sido solicitados u ocupados'); h.resaltar(r, VERDE_R)
    nota_margen(h, 680, 'de <b>Solicitado</b> y de <b>Ocupado</b> se puede cancelar', flecha_a=(r[0][2], r[0][3] - 4))
    hojas.append(h)

    # ── 3 · enunciado, hoja 2 ──
    p = src[1]
    h = hoja_enunciado(src, 1)
    r = buscar(p, 'El turno se puede buscar por el nombre del profesional directamente o por servicio')
    h.resaltar(r, CELESTE_R)
    nota_margen(h, 160, 'Esto es el CU: servicio → profesional → día → turno → confirma.', flecha_a=(r[0][2], r[0][3] - 4))
    for f in ('Si confirma, el turno se registra como ocupado', 'Si indica que no podrá', 'asistir el turno se libera',
              'el turno queda como solicitado', 'donde se registra como ocupado'):
        h.resaltar(buscar(p, f), VERDE_R)
    r = buscar(p, 'Si confirma, el turno se registra como ocupado')
    nota_margen(h, 222, 'Solicitado → <b>Ocupado</b> /confirmar()<br>Solicitado → <b>Libre</b> /liberar()', flecha_a=(r[0][2], r[0][3] - 4))
    for f in ('actualizar los turnos como asistidos o no', 'el turno se marca como no asistido'):
        h.resaltar(buscar(p, f), VERDE_R)
    r = buscar(p, 'el turno se marca como no asistido')
    nota_margen(h, 330, 'Ocupado → <b>Asistido</b> o <b>NoAsistido</b>: depende de si el paciente vino → '
                '<i>condición</i> [presente = SÍ / NO]', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'Todos los usurios deberán iniciar sesión')
    h.resaltar(r, AMARILLO)
    nota_margen(h, 440, 'usuario logueado → en la secuencia se busca el paciente de la <b>Sesión</b>', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((34, 484, 566, 730))
    nota_margen(h, 560, 'Objetivo y alcances: <b>no se usan</b> para el 1º parcial. Se lee y se sigue.', color=GRIS)
    hojas.append(h)

    # ── 4 · enunciado, hoja 3 (las RN y el encabezado del CU) ──
    p = src[2]
    h = hoja_enunciado(src, 2)
    marcas = [('deberá cancelarlos', None), ('quedarán como no', None), ('el', 0), ('turno se libera', None),
              ('Si confirma, el turno se registra como', None), ('ocupado. Si indica que no podrá asistir el turno se libera', None),
              ('donde se registra como ocupado', None), ('se crean todos los turnos correspondientes', None),
              ('quedarán no disponibles directamente', None), ('se marca como no asistido', None)]
    for f, k in marcas:
        if f == 'el':
            continue
        h.resaltar(buscar(p, f), VERDE_R)
    r = buscar(p, 'Ocupación del turno')
    nota_margen(h, 112, 'Las <b>RN</b> repiten y completan la descripción: de acá salen las <b>transiciones</b> (de qué estado a cuál y por qué).')
    nota_margen(h, 300, 'Ojo: «tres días antes» y «a las 0 horas» son procesos automáticos → también son CU (Confirmar Turno).', color=ROJO)
    nota_margen(h, 480, 'Las RN que no hablan de estados (servicio, agenda) solo dan clases y atributos.', color=GRIS)
    r = buscar(p, 'Nombre del Caso de Uso: Solicitar Turno')
    h.resaltar(r, AMARILLO)
    nota_margen(h, 630, '<b>③</b> este es el escenario de la secuencia.', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'Actor Principal: Paciente'); h.resaltar(r, AMARILLO)
    r2 = buscar(p, 'Actor Secundario: Servidor de Correo'); h.resaltar(r2, AMARILLO)
    nota_margen(h, 690, 'actor principal = la 1ª línea de vida.<br>secundario (correo) → una <b>interfaz</b> al final.', flecha_a=(r2[0][2], r2[0][3] - 4))
    hojas.append(h)

    # ── 5 · enunciado, hoja 4 (los pasos del CU) ──
    p = src[3]
    h = hoja_enunciado(src, 3)
    for f in ('Paciente:',):
        h.resaltar(buscar(p, f), CELESTE_R)
    for f in ('Sistema:',):
        h.resaltar(buscar(p, f), AMARILLO)
    r = buscar(p, '1. Paciente: Selecciona la opción')
    nota_margen(h, 92, 'Paso 1: siempre igual → opción, habilitarVentana(), al gestor.', flecha_a=(290, r[0][3] - 4))
    nota_margen(h, 140, '<span style="background:#bae6fd">Paciente:</span> elige o ingresa → <b>tomarX()</b> (actor → pantalla → gestor)', tam=14)
    nota_margen(h, 196, '<span style="background:#fef08a">Sistema:</span> busca, muestra, pide → mensajes del <b>gestor</b> (pedirX(), buscarX()…)', tam=14)
    r = buscar(p, 'Busca los servicios y los muestra')
    nota_margen(h, 256, '«busca y muestra» → buscarX() + recorrer cada uno (*getNombre() o loop)', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    r = buscar(p, 'cambia su estado a “Solicitado”')
    h.resaltar(r, VERDE_R); h.circulo(r[0], ROJO, 1.4, 3)
    nota_margen(h, 360, '<i><b>Cambio de estado!</b></i> Es lo que une la máquina con la secuencia: Libre → Solicitado.', flecha_a=(r[0][2] + 4, r[0][3] - 2), color=ROJO)
    r = buscar(p, 'envía un correo electrónico')
    nota_margen(h, 440, 'correo → InterfazMail (actor secundario) · PDF → generarComprobantePDF()', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    r = buscar(p, 'Fin del CU'); h.resaltar(r, AMARILLO)
    nota_margen(h, 500, 'termina con <b>finCU()</b>', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((34, 494, 566, 656))
    nota_margen(h, 560, 'Flujos alternativos y observaciones: <b>no se dibujan</b>. (Las obs. son de colores de la pantalla.)', color=GRIS)
    hojas.append(h)

    # ── 6 · máquina de estados ──
    datos, *_ = imagen(src, 4)
    h = Hoja(900, 790, cuaderno=True)
    h.titulo(40, 22, '① Máquina de estados de Turno', 28, ancho_linea=330)
    h.nota(40, 70, '<b>Cómo se llega</b>', 19, color=ROJO)
    pasos = ['¿De qué clase? La consigna lo dice: <b>Turno</b>. Solo lo que le pasa a un turno.',
             'Los <b>estados</b> = lo marcado en verde: libre, solicitado, ocupado, cancelado, no disponible, inhabilitado, asistido, no asistido. '
             'Se escriben sin espacios y en participio (<b>NoDisponible</b>, <b>Cancelado</b>).',
             'El <b>inicial</b>: cuando se crea el objeto («se crean todos los turnos como libres») → <b>● ── 1. Crear Turno /new() ──▶ Liberado</b>.',
             'Por cada cambio, una flecha. Arriba el <b>CU que la dispara</b> (con su número), la <b>[condición]</b> si hace falta, y el <b>/método()</b>: '
             '<i>2. Solicitar Turno /solicitar()</i>.',
             'Si una regla dice «si pasa tal cosa va a A, si no a B» → condición entre [ ] y salen <b>2 flechas</b>: una por SÍ y otra por NO.',
             'Los estados de los que ya no se sale van al <b>final ◉</b>. Esas flechas no llevan método.']
    h.nota(62, 100, '<ol>' + ''.join(f'<li>{t}</li>' for t in pasos) + '</ol>', 16.5, ancho=800)
    d = Diagrama(h, datos, 20, 330, 860)
    h.circulo(d.r(25, 175, 50, 200), ROJO, 1.6, 4)
    h.resaltar([d.r(70, 160, 140, 198)], AMARILLO)
    x, y = d.p(10, 120)
    h.nota(x - 6, y - 52, 'SIEMPRE: ● → <b>new()</b><br>al primer estado', 16, color=ROJO, rot=-3)
    h.flecha(x + 40, y - 12, *d.p(36, 172), color=ROJO)
    for caja in [(167, 167, 285, 210), (407, 167, 525, 210), (647, 167, 764, 210), (50, 278, 167, 322), (285, 278, 402, 322),
                 (443, 281, 561, 325), (647, 278, 764, 322), (805, 278, 923, 322)]:
        h.resaltar([d.r(caja[0] + 20, caja[1] + 12, caja[2] - 20, caja[3] - 12)], VERDE_R, 0)
    h.circulo(d.r(296, 202, 400, 228), AZUL, 1.3, 3)
    h.circulo(d.r(705, 225, 815, 260), ROJO, 1.4, 3); h.circulo(d.r(865, 225, 965, 260), ROJO, 1.4, 3)
    x2, y2 = d.p(840, 150)
    h.nota(x2 - 10, y2 - 126, '<b>condición → 2 salidas</b><br>[presente = NO] /ausente()<br>[presente = SÍ] /atender()', 15.5, color=ROJO, rot=-2)
    h.flecha(x2 + 40, y2 - 50, *d.p(830, 222), color=ROJO)
    x3, y3 = d.p(520, 440)
    h.circulo(d.r(487, 414, 515, 442), ROJO, 1.6, 4)
    h.nota(x3 + 30, y3 - 18, 'final ◉: los estados de los que no se sale.<br>Estas flechas <b>no llevan método</b>.', 15, color=ROJO)
    x4, y4 = d.p(130, 445)
    h.nota(x4 - 60, y4 + 30, 'arriba el CU (con su número) · [condición] · /método()<br>← así escribe la cátedra cada transición', 15, color=AZUL)
    h.flecha(x4 + 90, y4 + 26, *d.p(345, 232), color=AZUL, curva=-.2)
    h.nota(560, 752, 'ojo: «Cancelar» → mejor <b>Cancelado</b> (participio)', 14.5, color=GRIS)
    hojas.append(h)

    # ── 7 · vista de análisis ──
    datos, *_ = imagen(src, 5)
    h = Hoja(900, 830, cuaderno=True)
    h.titulo(40, 22, '② Vista de análisis (diagrama de clases)', 28, ancho_linea=420)
    h.nota(40, 70, '<b>Cómo se llega</b>', 19, color=ROJO)
    pasos = ['No es todo el dominio (como en ASI): es la parte del código que usa <b>este CU</b> y la máquina. Todo gira alrededor de <b>Turno</b>.',
             '<b>Sí o sí</b>: la <b>Pantalla</b> «boundary», el <b>Gestor</b> «control», la clase de la máquina (<b>Turno</b>) y <b>Estado</b> '
             '(+ <b>CambioEstado</b> si se guarda la fecha y hora de cada cambio).',
             'Pantalla ⇄ Gestor con <b>líneas punteadas</b> (dependencias). Del Gestor salen punteadas a todo lo que usa.',
             'Después las entidades que nombra el CU (Paciente, Profesional, Servicio…) con los atributos que se usan y sus asociaciones.',
             'Métodos: en Turno los de la máquina (new, solicitar, confirmar…); en Estado un <b>esX()</b> por estado; el resto se completa al final '
             'con los mensajes de la secuencia: cada mensaje que <b>recibe</b> una clase es un método suyo.']
    h.nota(62, 100, '<ol>' + ''.join(f'<li>{t}</li>' for t in pasos) + '</ol>', 16.5, ancho=800)
    d = Diagrama(h, datos, 20, 340, 860)
    for caja in [(820, 135, 979, 352), (572, 127, 774, 364), (184, 137, 270, 309), (332, 367, 410, 499)]:
        h.caja(d.r(*caja), ROJO, 1.8)
    h.caja(d.r(183, 356, 272, 507), ROJO, 1.1)
    h.circulo(d.r(774, 214, 818, 292), ROJO, 1.5, 3)
    x, y = d.p(800, 0)
    h.nota(x - 170, y - 34, '<b>SIEMPRE</b>: Pantalla ⇄ Gestor con punteadas', 16, color=ROJO, rot=-1.5)
    h.flecha(x - 40, y - 6, *d.p(792, 205), color=ROJO, curva=-.15)
    h.llave(d.p(182, 0)[0], d.p(0, 212)[1], d.p(0, 305)[1], ROJO, lado=-1)
    h.nota(*d.p(48, 252), 'los métodos<br>de la máquina →', 15, color=ROJO)
    h.nota(*d.p(421, 448), 'un <b>esX()</b> por cada<br>estado de la máquina', 15, color=ROJO)
    h.nota(d.p(30, 0)[0], d.p(0, 427)[1], 'historial: fecha y hora<br>de cada cambio →<br><b>CambioEstado</b>', 15, color=ROJO)
    h.nota(*d.p(590, 372), 'un método por cada paso<br>que coordina el gestor', 15, color=AZUL)
    h.nota(*d.p(660, 432), 'punteadas: el gestor usa<br>esas clases (dependencia)', 15, color=AZUL)
    h.flecha(*d.p(655, 450), *d.p(600, 467), color=AZUL)
    h.nota(*d.p(470, 18), 'actor secundario → «boundary»', 15, color=AZUL)
    h.flecha(*d.p(640, 30), *d.p(668, 40), color=AZUL, curva=.1)
    h.nota(*d.p(20, 92), 'las entidades que nombra el CU', 15, color=GRIS)
    hojas.append(h)

    # ── 8 · secuencia (en una sola hoja larga) ──
    datos, *_ = imagen(src, 6)
    h = Hoja(1100, 1190, cuaderno=True)
    h.titulo(40, 22, '③ Diagrama de secuencia: Solicitar Turno', 28, ancho_linea=440)
    h.nota(40, 70, '<b>Cómo se llega</b>', 19, color=ROJO)
    pasos = ['Las líneas de vida, en orden: <b>actor</b> | <b>pantalla</b> | <b>gestor</b> | las entidades (como van apareciendo) | al final la interfaz del actor secundario.',
             'Arranca <b>siempre igual</b>: actor → pantalla <b>opcionX()</b>; la pantalla se llama a sí misma <b>habilitarVentana()</b>; pantalla → gestor <b>opcionX()</b>.',
             'Después, <b>paso por paso del CU</b> (anotá el número al costado): «Sistema: solicita X» → gestor → pantalla <b>pedirX()</b> · '
             '«Paciente: selecciona X» → actor → pantalla <b>tomarX()</b> y pantalla → gestor <b>tomarX()</b> · «Sistema: busca y muestra» → '
             'el gestor <b>buscarX()</b> y le pregunta a cada objeto (<b>*getNombre()</b>, o un <b>loop</b> si son varios mensajes).',
             'El <b>cambio de estado</b> (paso 19): el gestor busca el Estado nuevo (<b>*esSolicitado()</b>) y la fecha y hora; después el turno se cambia solo: '
             'le pone <b>setFechaHoraFin()</b> al CambioEstado actual y crea el nuevo con <b>new()</b>.',
             'Termina con <b>finCU()</b>. Los flujos alternativos y las respuestas no se dibujan.']
    h.nota(62, 100, '<ol>' + ''.join(f'<li>{t}</li>' for t in pasos) + '</ol>', 16.5, ancho=1000)
    d = Diagrama(h, datos, 70, 330, 1010)
    # números de paso del CU al costado, como en los apuntes
    pasos_y = [(1, 59), (2, 88), (3, 98), (4, 113), (5, 138), (6, 154), (7, 160), (8, 180), (9, 187), (10, 197), (11, 266), (12, 276),
               (13, 381), (14, 390), (15, 399), (16, 425), (17, 445), (18, 452), (19, 465), (20, 631)]
    ultimo, col = -99, 0
    for n, ny in pasos_y:
        x, y = d.p(0, ny)
        col = 1 - col if y - ultimo < 14 else 0
        xn = 10 + col * 24
        h.nota(xn + (5 if n < 10 else 0), y - 10, str(n), 13.5, color=AZUL, peso=700)
        h.linea_mano(xn + 17, y + 1, d.p(52, 0)[0], y + 1, '#93c5fd', .8)
        ultimo = y
    h.nota(10, 336, 'paso<br>del CU', 13, color=AZUL)
    h.caja(d.r(53, 50, 186, 80), ROJO, 1.6)
    h.nota(*d.p(196, 58), '<b>SIEMPRE</b> arranca así: opcion → habilitarVentana → al gestor', 15, color=ROJO)
    h.caja(d.r(53, 82, 186, 110), AZUL, 1.1)
    h.nota(*d.p(200, 134), 'pide → <b>pedirX()</b> · elige → <b>tomarX()</b><br>(se repite en todo el CU)', 15, color=AZUL)
    h.flecha(*d.p(198, 140), *d.p(186, 108), color=AZUL, curva=-.2)
    h.circulo(d.r(178, 108, 305, 126), ROJO, 1.4, 3)
    h.nota(*d.p(320, 90), 'busca y muestra: buscarX() + <b>*</b>getNombre() (* = a cada uno)', 15, color=ROJO)
    h.nota(*d.p(450, 214), '<b>loop</b> [para todos los…]<br>cuando son varios mensajes<br>por cada objeto', 15, color=ROJO)
    h.caja(d.r(176, 460, 875, 575), ROJO, 1.6)
    xb, yb = d.p(0, 708)
    h.nota(70, yb + 14, '<b>paso 19: cambio de estado</b> (el recuadro rojo) → 1. buscar el Estado nuevo (*esSolicitado()) · 2. fecha y hora y '
           'el paciente logueado · 3. el turno se cambia solo: setFechaHoraFin() al CambioEstado actual y new() del nuevo', 15.5, ancho=980, color=ROJO)
    h.flecha(*d.p(520, 706), *d.p(520, 577), color=ROJO, curva=.05)
    h.resaltar([d.r(184, 644, 205, 656)], AMARILLO, 2)
    h.nota(*d.p(215, 640), 'termina con <b>finCU()</b>', 16, color=ROJO)
    h.nota(*d.p(735, 615), 'actor secundario:<br>interfaz + servidor de mail al final', 15, color=AZUL)
    h.flecha(*d.p(890, 616), *d.p(915, 600), color=AZUL)
    h.nota(560, 276, 'con nombre cuando importa cuál: <b>seleccionado:Turno</b>, actual:Servicio', 15, color=AZUL)
    h.flecha(*d.p(790, -45), *d.p(798, 8), color=AZUL, curva=.1)
    h.nota(70, yb + 66, 'Ojo: cuando ya eligió el turno, el gestor le habla directo a <b>seleccionado:Turno</b>: no hace falta volver a recorrer por el profesional.', 15, color=GRIS)
    hojas.append(h)

    # ── 9 · el machete ──
    h = Hoja(595, 842)
    h.titulo(62, 26, 'Lo que va SIEMPRE (machete)', 28, ancho_linea=300)
    bloques = [('① Máquina de estados', ['● y <u>new()</u> al primer estado', 'cada flecha: <u>N. CU [condición] /método()</u>',
                                       'condición → 2 salidas (SÍ / NO)', 'finales ◉ sin método', 'estados sin espacios, en participio']),
               ('② Clases', ['<u>Pantalla ⇄ Gestor</u> con punteadas', 'del Gestor, punteadas a lo que usa',
                             'la clase de la máquina con sus métodos', '<u>Estado</u> (un esX() por estado) y CambioEstado si hay fecha/hora',
                             'solo las clases que usa el CU']),
               ('③ Secuencia', ['actor | pantalla | gestor | entidades', '<u>opcionX → habilitarVentana → opcionX</u>',
                                'pide → pedirX() · elige → tomarX()', 'buscarX() + *getX() o loop', 'cambio de estado y <u>finCU()</u>'])]
    y = 78
    for t, items in bloques:
        h.nota(62, y, f'<b>{t}</b>', 20, color=ROJO); y += 32
        h.nota(84, y, '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>', 16, ancho=470); y += 26 * len(items) + 14
    h.titulo(62, y + 4, 'Antes de entregar', 21, ancho_linea=170); y += 44
    for t in ['cada mensaje es un método de la clase que lo <b>recibe</b> (mismo nombre)', 'cada método de la máquina aparece en la secuencia',
              'cada objeto de la secuencia es de una clase del diagrama', 'el estado al que pasa en la secuencia es el de la máquina',
              'no sobra ninguna clase']:
        h.tilde(70, y + 14)
        h.nota(92, y, t, 16, ancho=460); y += 27
    hojas.append(h)
    return hojas


# ═════════════════ los otros casos: anotados sobre sus mismas hojas, chiquito, como en un parcial ═════════════════
# Sin hojas ni márgenes nuevos: cada nota va en el lugar en blanco más cercano a lo que explica (anotar.anotar_pdf).
V, C, R, D = 'verde', 'celeste', 'circulo', 'caja'


def caso_eventos(destino):
    src = pymupdf.open(os.path.join(FUENTES, 'caso-gestion-de-eventos-resuelto.pdf'))
    src.delete_page(7)                                        # la hoja 8 está en blanco
    plan = {
        0: [{'t': 'clase Evento', 'm': 'hl', 'n': '① empezá por acá: la máquina es de <b>Evento</b>'},
            {'t': 'identificando un ejemplo de cada patrón aplicado', 'm': 'hl', 'n': 'decí dónde usaste cada uno: Controlador, Experto, Creador…'},
            {'velo': (36, 396, 558, 766), 'n': 'roles, objetivo y alcances: no se usan para el parcial → seguí con las reglas de negocio', 'c': GRIS}],
        1: [{'velo': (36, 76, 558, 190)},
            {'t': 'permanecerá en edición', 'm': V, 'n': 'se crea → <b>EnEdicion</b> (estado inicial, new())', 'c': VERDE},
            {'t': 'en condiciones de ser publicado', 'm': V, 'n': '→ <b>ListoParaPublicar</b>', 'c': VERDE},
            {'t': 'podrá cancelar el evento antes de que se cumpla la fecha de inicio', 'm': V, 'n': '→ <b>Cancelado</b>, desde todos los que no empezaron', 'c': VERDE},
            {'velo': (128, 395, 558, 638), 'n': 'entradas, promos, formulario: no cambian el estado del evento', 'c': GRIS},
            {'velo': (128, 694, 558, 760)},
            {'t': 'abrir las inscripciones', 'm': V, 'n': '→ <b>InscripcionAbierta</b>', 'c': VERDE}],
        2: [{'velo': (128, 96, 558, 200), 'n': '<b>ojo</b>: preinscripta, inscripta, anulada son de la <b>Inscripción</b>, no del Evento', 'c': ROJO},
            {'velo': (128, 273, 558, 392)}, {'velo': (128, 396, 558, 489)},
            {'t': 'hasta que se complete el cupo máximo', 'm': V, 'n': '→ <b>CupoLleno</b>', 'c': VERDE},
            {'t': 'se alcance la fecha de cierre de inscripciones', 'm': V, 'n': '→ <b>InscripcionCerrada</b>', 'c': VERDE},
            {'r': (40, 500, 300, 510), 'n': 'Con los estados en verde ya sale la máquina: ● con new() → EnEdicion, y una flecha por cada cambio '
                                             '(arriba el CU que la dispara, [condición] si hace falta, /método()).'}],
        3: [{'t': 'Nombre del Caso de uso: Publicar Evento', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            {'t': 'Flujo: Publicación de evento sin inscripción abierta', 'm': 'hl', 'n': 'sin inscripción abierta → termina en <b>Publicado</b>'},
            {'t': '1. Organizador: El organizador selecciona la opción', 'n': 'siempre igual: opción → habilitarVentana() → gestor'},
            {'t': 'usuario logueado', 'm': 'hl', 'n': 'logueado → Sesion → Usuario'},
            {'t': 'Listo para Publicar”', 'k': 0, 'm': V, 'n': 'preguntarle a cada evento su estado actual (loop)', 'c': VERDE},
            {'t': 'Cambia el estado del evento a “Publicado”', 'm': R, 'n': '<b>cambio de estado</b>: buscar el Estado Publicado + fecha y hora', 'c': ROJO},
            {'t': 'Fin del CU', 'm': 'hl', 'n': 'finCU()'},
            {'velo': (48, 427, 558, 534), 'n': 'alternativos: no se dibujan', 'c': GRIS},
            {'r': (50, 560, 300, 570), 'n': 'cada «Sistema:» = mensajes del gestor · cada «Organizador:» = tomarX() (actor → pantalla → gestor)'}],
        4: [{'img': (20, 60, 45, 95), 'm': R, 'n': 'siempre: ● → new() al primer estado', 'c': ROJO},
            {'img': (325, 15, 485, 40), 'm': R, 'mc': AZUL, 'n': 'el mismo CU (32) sale de todos los que no empezaron'},
            {'img': [(198, 540, 350, 590), (15, 805, 150, 850)], 'm': R, 'n': 'mismo CU (7), 2 salidas según la [condición]', 'c': ROJO},
            {'img': (200, 1060, 245, 1100), 'm': R, 'mc': VERDE, 'n': 'autotransición: el CU pasa pero el estado no cambia', 'c': VERDE},
            {'img': (835, 50, 860, 75), 'm': R, 'n': 'final ◉ (sin método)', 'c': ROJO}],
        5: [{'img': [(48, 18, 305, 228), (498, 3, 746, 303)], 'm': D, 'n': 'siempre: Interfaz ⇄ Gestor con punteadas', 'c': ROJO},
            {'img': (318, 638, 552, 1112), 'm': D, 'n': 'la clase de la máquina: sus métodos = las transiciones', 'c': ROJO},
            {'img': (30, 292, 253, 580), 'm': D, 'n': 'Estado: un esX() por estado (y el ámbito)', 'c': ROJO},
            {'img': (17, 645, 202, 802), 'm': D, 'mc': AZUL, 'n': 'HistorialEvento = el CambioEstado'},
            {'img': (870, 457, 982, 550), 'n': 'en gris: no la usa el CU, sobra', 'c': GRIS}],
        6: [{'numeros': [(1, 60), (2, 193), (3, 481), (4, 498), (5, 815), (6, 838), (7, 936), (8, 958)], 'x': 2},
            {'img': (0, 52, 250, 150), 'm': D, 'n': 'siempre arranca así', 'c': ROJO},
            {'img': (215, 185, 410, 255), 'm': D, 'mc': AZUL, 'n': 'usuario logueado'},
            {'img': (430, 300, 723, 435), 'm': R, 'n': 'loop: ¿está listo? → historial actual → Estado', 'c': ROJO},
            {'img': (215, 858, 830, 1080), 'm': D, 'n': 'cambio de estado: Estado + fecha → publicar() → setFechaHoraFin() al actual y new() del nuevo historial', 'c': ROJO},
            {'img': (240, 1085, 275, 1098), 'm': 'hl', 'n': 'finCU()', 'c': ROJO, 'tam': 9}],
    }
    return anotar_pdf(src, plan, destino, 'DSI · 1º parcial · Gestión de Eventos, resuelto y anotado', escalas={0: .86, 1: .86, 2: .86, 3: .86})


def caso_estrella(destino):
    src = pymupdf.open(os.path.join(FUENTES, 'caso-estrella-de-la-muerte-resuelto.pdf'))
    # la secuencia estaba cortada en dos hojas: va entera en una sola hoja larga
    datos, iw, ih = imagen(src, 8)
    doc = pymupdf.open()
    doc.insert_pdf(src, from_page=0, to_page=7)
    alto = 123 + 780 * ih / iw + 40
    pg = doc.new_page(width=src[8].rect.width, height=alto)
    cab = src[8].get_pixmap(matrix=pymupdf.Matrix(3, 3), clip=pymupdf.Rect(0, 0, src[8].rect.width, 118))   # el encabezado
    pg.insert_image(pymupdf.Rect(0, 0, src[8].rect.width, 118), stream=cab.tobytes('png'))
    pg.insert_image(pymupdf.Rect(17, 123, 797, 123 + 780 * ih / iw), stream=datos)
    plan = {
        0: [{'t': 'clase OrdenReubicacion', 'm': 'hl', 'n': '① la máquina es de <b>OrdenReubicacion</b>'},
            {'velo': (34, 520, 562, 674), 'n': 'historia: se lee rápido', 'c': GRIS},
            {'r': (35, 687, 560, 700), 'n': 'jerarquía: una unidad militar está dentro de otra → UnidadMilitar contenedora'}],
        1: [{'velo': (34, 96, 562, 312), 'n': 'historia: no hace falta para el parcial', 'c': GRIS}, {'velo': (34, 720, 562, 750)},
            {'t': 'registro de los cambios de rango', 'm': 'hl', 'n': '→ <b>HistorialRango</b> (lo usa el paso 2 del CU)'}],
        2: [{'velo': (34, 96, 562, 352), 'n': 'historia', 'c': GRIS},
            {'r': (35, 365, 560, 376), 'n': 'desde acá: qué es la orden y qué datos guarda → atributos'}],
        3: [{'velo': (34, 154, 562, 312), 'n': 'objetivo y alcances: no se usan', 'c': GRIS},
            {'t': 'La orden puede ser aceptada o rechazada', 'm': V, 'n': 'Creada → Aprobada / Rechazada', 'c': VERDE},
            {'t': 'Están aprobadas desde su creación', 'm': R, 'n': '<b>excepción</b>: nace Aprobada → del ● salen 2 flechas con condición', 'c': ROJO},
            {'t': 'la misma debe ser comunicada', 'm': V, 'n': '→ Comunicada', 'c': VERDE},
            {'t': 'se considera como vencida', 'm': V, 'n': '→ Vencida', 'c': VERDE},
            {'t': 'ejecutada satisfactoriamente', 'm': V, 'n': '[se cumplió la fecha óptima] SÍ / NO → 2 salidas', 'c': VERDE},
            {'t': 'ejecutada insatisfactoriamente', 'm': V},
            {'t': 'puede cancelarla hasta antes de que haya sido aprobada', 'm': V, 'n': '→ Cancelada, solo desde Creada', 'c': VERDE}],
        4: [{'t': 'mantener un registro de los cambios de rango', 'm': 'hl', 'n': 'historial: sirve para validar el rango del logueado'}],
        5: [{'t': 'Registrar Orden de Reubicación', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            {'t': 'Oficial de rango Gran Almirante registra una orden de reubicación', 'm': 'hl', 'n': 'Gran Almirante → la orden nace <b>Aprobada</b>'},
            {'t': 'Selecciona la opción para registrar una orden de', 'n': 'opción → habilitarPantalla() → gestor'},
            {'t': 'Valida el rango del oficial logueado', 'm': 'hl', 'n': 'logueado + su rango actual (*esActual())'},
            {'t': 'Busca y muestra todas las bases', 'n': 'buscarX() + *getNombre()'},
            {'t': 'Registra la orden de reubicación en estado aprobada', 'm': R, 'n': '<b>crear con estado</b>: Estado Aprobada + new() de la orden', 'c': ROJO},
            {'t': 'Fin del caso de uso', 'm': 'hl', 'n': 'finCU()'},
            {'t': 'Flujos Alternativos', 'n': 'alternativos y observaciones: no se dibujan', 'c': GRIS}],
        6: [{'img': (568, 65, 600, 97), 'm': R, 'n': 'un solo ● con 2 salidas: [condición] /new() cada una', 'c': ROJO},
            {'img': [(305, 30, 545, 75), (605, 30, 820, 75)], 'm': R},
            {'img': (15, 55, 185, 112), 'm': R, 'mc': VERDE, 'n': 'autotransición: el control corre pero el estado no cambia', 'c': VERDE},
            {'img': (322, 400, 350, 428), 'm': R, 'n': 'final ◉: sin método', 'c': ROJO},
            {'r': (40, 540, 300, 550), 'n': 'acá la cátedra no escribió el CU en cada flecha; en los parciales de ahora sí: N. CU [condición] /método()'}],
        7: [{'img': [(25, 40, 312, 562), (400, 55, 678, 620)], 'm': D, 'n': 'siempre: Pantalla ⇄ Gestor con punteadas', 'c': ROJO},
            {'img': (340, 835, 582, 1337), 'm': D, 'n': 'la clase de la máquina', 'c': ROJO},
            {'img': (70, 583, 298, 728), 'm': D, 'n': 'Estado', 'c': ROJO},
            {'img': (27, 768, 257, 1018), 'm': D, 'n': 'CambioEstado: el historial', 'c': ROJO},
            {'img': (737, 366, 912, 533), 'n': 'para el rango del logueado'},
            {'img': (705, 930, 887, 1137), 'n': 'se contiene a sí misma: la jerarquía'}],
        8: [{'numeros': [(1, 65), (2, 105), (3, 200), (4, 247), (5, 278), (6, 499), (7, 528), (8, 542), (9, 582), (10, 705), (11, 731),
                         (12, 746), (13, 805), (14, 820), (15, 855)], 'x': 3},
            {'img': (25, 55, 185, 100), 'm': D, 'n': 'siempre arranca así', 'c': ROJO},
            {'img': (180, 102, 490, 192), 'm': D, 'mc': AZUL, 'n': 'logueado y su rango: Sesion → Soldado → *esActual() → Rango'},
            {'img': (650, 305, 840, 470), 'm': R, 'n': 'loop: varios mensajes por cada unidad', 'c': ROJO},
            {'img': (178, 850, 820, 1012), 'm': D, 'n': 'crear con estado: buscar Estado Aprobada (*esAprobada) → new() de la orden → la orden crea su CambioEstado (Creador)', 'c': ROJO},
            {'img': (196, 995, 222, 1007), 'm': 'hl', 'n': 'finCU()', 'c': ROJO, 'tam': 9}],
    }
    return anotar_pdf(doc, plan, destino, 'DSI · 1º parcial · La Estrella de la Muerte, resuelto y anotado', escalas={0: .86, 1: .86, 2: .86, 3: .86, 4: .86, 5: .86})


# ═════════════════ los parciales resueltos (los arma dsi1.py): también anotados sobre sus mismas hojas ═════════════════
def _consigna(clase):
    return {'t': f'máquina de estados de la clase {clase}', 'm': 'hl', 'n': f'① empezá por acá: todo lo que le pasa a <b>{clase}</b>; sus estados están en las reglas (en verde)'}


def _fin():
    return {'t': 'Fin del caso de uso', 'm': 'hl', 'n': 'finCU()'}


def _opcion(texto):
    return {'t': texto, 'n': 'paso 1, siempre igual: opción → habilitarVentana() → gestor'}


def _maquina(cond=None, cond_n=None):
    m = [{'t': '/new()', 'm': R, 'n': 'siempre: ● → new() al primer estado', 'c': ROJO}]
    if cond:
        m.append({'t': cond, 'm': R, 'mc': AZUL, 'n': cond_n})
    return m


def _clases(metodo, metodo_n):
    return [{'t': '«boundary»', 'm': R, 'n': 'siempre: Pantalla ⇄ Gestor, con punteadas', 'c': ROJO}, {'t': '«control»', 'm': R},
            {'t': metodo, 'm': 'hl', 'n': metodo_n}]


def _secuencia(extra=()):
    return [{'t': 'habilitarVentana()', 'm': R, 'n': 'siempre arranca así: opción → habilitarVentana() → gestor', 'c': ROJO},
            {'t': 'loop', 'm': R, 'mc': AZUL, 'n': 'loop [por cada…]: varios mensajes a cada objeto'},
            {'t': 'buscarEstado', 'm': R, 'n': 'cambio de estado: buscar el Estado nuevo y la fecha; después el objeto se cambia solo', 'c': ROJO},
            *extra,
            {'t': 'finCU()', 'm': 'hl', 'n': 'fin', 'c': ROJO, 'tam': 9}]


def _p2020():
    return {
        0: [_consigna('Ticket'), {'t': 'Alcances:', 'n': 'objetivo y alcances: se leen rápido, no dan estados', 'c': GRIS}],
        1: [{'t': 'fecha de inicio de vigencia', 'm': V, 'n': 'al comprarlo nace <b>PendienteDeVigencia</b> (new())', 'c': VERDE},
            {'t': 'siempre que no haya entrado en vigor', 'm': V, 'n': '→ <b>Devuelto</b> [no entró en vigor]', 'c': VERDE},
            {'t': 'Un ticket se puede pausar', 'm': V, 'n': '→ <b>Pausado</b>', 'c': VERDE},
            {'t': 'están por vencer', 'm': V, 'n': '→ <b>ProximoAVencer</b>', 'c': VERDE},
            {'t': 'si está próximo a vencer o vencido', 'm': V, 'n': 'renovar: desde ProximoAVencer o Vencido → Vigente', 'c': VERDE},
            {'t': 'se dan de baja automáticamente', 'm': V, 'n': '→ <b>DeBaja</b>: un proceso automático también es un CU', 'c': VERDE},
            {'t': 'Se necesita mantener la evolución de los estados del ticket', 'm': 'hl', 'n': 'historial → va con <b>CambioEstado</b>'}],
        2: [{'t': 'Caso de uso: Renovar ticket', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            {'t': 'con selección de un ticket que está en el estado «Vencido»', 'm': 'hl', 'n': 'el escenario: Vencido → Vigente'},
            _opcion('selecciona la opción «Renovar ticket»'),
            {'t': 'busca y muestra todos los tickets del pasajero', 'n': 'buscar + loop: a cada ticket le pregunta si es renovable'},
            {'t': 'ejecuta el CU «Pagar ticket»', 'm': R, 'mc': AZUL, 'n': 'CU incluido: un mensaje del gestor con nota «include»'},
            {'t': 'Cambia el estado del ticket a «Vigente»', 'm': R, 'n': '<b>cambio de estado</b>: Estado Vigente + fecha → renovar()', 'c': ROJO},
            {'t': 'lo envía por mail al pasajero', 'n': 'mail → interfaz del servidor de correo (actor secundario)'},
            _fin()],
        4: _maquina('[llegó la fecha de inicio]', 'proceso automático con condición: si se cumple cambia, si no se queda'),
        5: _clases('renovar()', 'renovar() = la transición Vencido → Vigente'),
        6: _secuencia([{'t': 'include', 'n': 'el CU incluido (Pagar ticket)'}]),
    }, {0: .88, 1: .88, 2: .88}


def _p2023():
    return {
        0: [_consigna('KitDeComida')],
        1: [{'t': 'está pre preparado', 'm': V, 'n': 'se crea → <b>PrePreparado</b> (new())', 'c': VERDE},
            {'t': 'Una vez preparados, los despachan', 'm': V, 'n': 'Preparado → Despachado', 'c': VERDE},
            {'t': 'comienza el circuito de distribución', 'm': V, 'n': '→ EnDistribucion', 'c': VERDE},
            {'t': 'Un kit está entregado', 'm': V, 'n': '→ Entregado', 'c': VERDE},
            {'t': 'se registra como no entregado', 'm': V, 'n': '→ NoEntregado: depende de la visita (condición)', 'c': VERDE},
            {'t': 'el kit se dona a caridades', 'm': V, 'n': '→ Donado', 'c': VERDE},
            {'t': 'se cancela el kit', 'm': V, 'n': '→ Cancelado, si no llegó al despacho', 'c': VERDE},
            {'t': 'Un cliente puede pausar su plan', 'm': 'hl', 'n': '<b>ojo</b>: esto es del Plan, no del kit', 'c': ROJO}],
        2: [{'t': 'Caso de uso: Pausar plan alimentario', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            _opcion('selecciona la opción para pausar un plan alimentario'),
            {'t': 'planes alimentarios activos del usuario logueado', 'm': 'hl', 'n': 'logueado → Sesion → Cliente → su suscripción → planes'},
            {'t': 'actualiza su estado a «Pausado»', 'm': R, 'mc': AZUL, 'n': 'cambia el estado del Plan (no es la máquina pedida)'},
            {'t': 'busca y cancela los kits de comida actuales cancelables', 'm': R, 'n': 'acá sí: cada kit cancelable → <b>Cancelado</b> (cancelar())', 'c': ROJO},
            _fin()],
        4: _maquina('[1ª visita: no lo recibe]', 'mismo CU con distintas condiciones → distintos estados'),
        5: _clases('cancelar()', 'cancelar() = la transición a Cancelado'),
        6: _secuencia(),
    }, {0: .88, 1: .88, 2: .88}


def _p2024():
    return {
        0: [_consigna('Jugador')],
        2: [{'t': 'queda pendiente de aprobación', 'm': V, 'n': 'se postula → nace <b>PendienteDeAprobacion</b>', 'c': VERDE},
            {'t': 'pasa a estar pendiente de que se dé inicio al draft', 'm': V, 'n': 'aprobado → PendienteDeDraft', 'c': VERDE},
            {'t': 'o no aprobado', 'm': V, 'n': '→ NoAprobado: la condición da 2 salidas', 'c': VERDE},
            {'t': 'puede retirarse del draft siempre que este no haya empezado', 'm': V, 'n': '→ Retirado [el draft no empezó]', 'c': VERDE},
            {'t': 'pasan a estar fuera del draft', 'm': V, 'n': '→ <b>FueraDelDraft</b>: es la del escenario', 'c': ROJO},
            {'t': 'pasan a estar incluidos en el draft', 'm': V, 'n': '→ IncluidoEnDraft', 'c': VERDE}],
        3: [{'t': 'Caso de uso: Generar rondas de draft', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            _opcion('selecciona la opción «Generar rondas de draft»'),
            {'t': 'busca el draft del año actual generado', 'n': 'buscar + loop hasta encontrar el del año'},
            {'t': 'le asigna el estado «Fuera del Draft»', 'm': R, 'n': '<b>cambio de estado</b>: a cada pendiente → quedarFueraDelDraft()', 'c': ROJO},
            _fin()],
        5: _maquina('[no fue evaluado]', 'la transición del escenario'),
        6: _clases('quedarFueraDelDraft()', 'el método de la transición del escenario'),
        7: _secuencia(),
    }, {0: .88, 2: .88, 3: .88}


def _p2025():
    return {
        0: [_consigna('CajaDeSeguridad')],
        1: [{'t': 'Al crearse, la caja pasa a Asignada a Contrato', 'm': V, 'n': '→ AsignadaAContrato', 'c': VERDE},
            {'t': 'la caja pasa a Asignada al Cliente', 'm': V, 'n': '→ AsignadaAlCliente', 'c': VERDE},
            {'t': 'la caja queda disponible para alquilarse', 'm': V, 'n': '→ Disponible otra vez', 'c': VERDE},
            {'t': 'la caja pasa a Inactiva', 'm': V, 'n': '→ Inactiva', 'c': VERDE},
            {'t': 'pasa a Vacía', 'm': V, 'n': '→ Vacía', 'c': VERDE},
            {'t': 'la caja queda bloqueada', 'm': V, 'n': '→ Bloqueada', 'c': VERDE},
            {'t': 'el contrato pasa a con deuda', 'm': 'hl', 'n': '<b>ojo</b>: eso es del contrato, no de la caja', 'c': ROJO}],
        2: [{'t': 'Caso de uso: Registrar solicitud de acceso forzado a cajas de seguridad', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            _opcion('selecciona la opción Registrar solicitud de acceso forzado'),
            {'t': 'selecciona el motivo «Orden judicial»', 'm': 'hl', 'n': 'el escenario: orden judicial'},
            {'t': 'pasa el o los contratos a «ConAccesoForzado»', 'n': 'el contrato, con CambioEstado (fecha, hora y responsable)'},
            {'t': 'Pasa a «ConAccesoForzado» cada caja asociada', 'm': R, 'n': '<b>cambio de estado de la caja</b> (la máquina)', 'c': ROJO},
            _fin()],
        4: _maquina('30. Registrar solicitud de acceso forzado', 'la transición del escenario'),
        5: _clases('registrarAccesoForzado()', 'el mismo método en la máquina y en la secuencia'),
        6: _secuencia(),
    }, {0: .88, 1: .88, 2: .88}


def _p2026():
    return {
        5: [{'t': 'el préstamo se considera creado', 'm': V, 'n': 'se solicita → nace <b>Creado</b> (new())', 'c': VERDE},
            {'t': 'queda al día', 'm': V, 'n': 'evaluación positiva → AlDía', 'c': VERDE},
            {'t': 'queda rechazado', 'm': V, 'n': 'negativa → Rechazado: la condición da 2 salidas', 'c': VERDE},
            {'t': 'las cuotas quedan pendientes de acreditación', 'm': 'hl', 'n': '<b>ojo</b>: eso es de la Cuota (otra máquina)', 'c': ROJO},
            {'t': 'Se debe mantener la situación actual de cada préstamo', 'm': 'hl', 'n': 'historial → va con <b>CambioEstado</b>'}],
        6: [{'t': 'pasa a con acción judicial', 'm': V, 'n': '→ ConAcciónJudicial', 'c': VERDE},
            {'t': 'Caso de uso: Registrar pago de cuota de un préstamo', 'm': 'hl', 'n': '③ el escenario de la secuencia'},
            {'t': 'pago de cuota programada de un préstamo al día', 'm': 'hl', 'n': 'el escenario: cuota programada y préstamo al día'},
            _opcion('selecciona la opción de pago de una cuota'),
            {'t': 'obtiene los préstamos activos del cliente logueado', 'n': 'logueado + loop: ¿está activo? (le pregunta a su CambioEstado actual)'},
            {'t': 'llama al caso de uso Registrar pago de cuota', 'm': R, 'mc': AZUL, 'n': 'CU incluido: un mensaje con nota «include»'},
            {'t': 'Actualiza el estado del préstamo a finalizado', 'm': R, 'n': '<b>cambio de estado</b> del préstamo: finalizar()', 'c': ROJO},
            _fin()],
        8: _maquina('[evaluación positiva]', 'mismo CU, 2 salidas: positiva / negativa') +
           [{'t': '[no es la última cuota impaga]', 'm': R, 'mc': VERDE, 'n': 'autotransición: paga pero no cambia de estado', 'c': VERDE}],
        10: _clases('finalizar()', 'el método de la transición del escenario'),
        11: _secuencia(),
    }, {5: .88, 6: .88}


PARCIALES = {'1p-2020-subtes-de-berlin-resuelto': _p2020, '1p-2023-kits-de-comida-resuelto': _p2023,
             '1p-2024-draft-nba-resuelto': _p2024, '1p-2025-cajas-de-seguridad-resuelto': _p2025,
             '1p-2026-creditin-resuelto': _p2026}


def anotar_parcial(nombre, ruta, titulo):
    """anota en el lugar el PDF de un parcial resuelto recién armado por dsi1.py"""
    plan, escalas = PARCIALES[nombre]()
    doc = pymupdf.open(stream=open(ruta, 'rb').read(), filetype='pdf')
    return anotar_pdf(doc, plan, ruta, titulo, escalas=escalas)


def main():
    n = armar(guia_salud_mental(), os.path.join(SALIDA, 'guia-paso-a-paso.pdf'), 'DSI · 1º parcial · Paso a paso del práctico (Consultorio de Salud Mental)')
    print('guia-paso-a-paso.pdf', n, 'hojas')
    for nombre, f in (('caso-gestion-de-eventos-resuelto', caso_eventos), ('caso-estrella-de-la-muerte-resuelto', caso_estrella)):
        print(nombre + '.pdf', f(os.path.join(SALIDA, nombre + '.pdf')), 'hojas')


if __name__ == '__main__':
    main()
