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
from anotar import (Hoja, armar, buscar, caja_de, AZUL, ROJO, VERDE, GRIS,  # noqa: E402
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


# ═════════════════════════ piezas comunes de los otros casos ═════════════════════════
def hoja_titulo(titulo, bloques):
    """hoja de cuaderno con cómo encarar el caso: bloques = [(subtítulo, html), …]"""
    h = Hoja(595, 842)
    h.titulo(62, 26, titulo, 27, ancho_linea=min(470, len(titulo) * 11.5))
    y = 82
    for sub, txt in bloques:
        if sub:
            h.nota(62, y, f'<b>{sub}</b>', 18, color=ROJO); y += 26
        h.nota(70, y, txt, 15.5, ancho=480)
        y += 22 * max(1, round(len(_texto(txt)) / 62 + .45)) + 12
    return h


def _texto(html_):
    import re
    return re.sub('<[^>]+>', '', html_)


def hoja_diagrama(titulo, pasos, datos, iw, ih, ancho, y_img, W=900, abajo=50):
    """hoja de cuaderno con «qué mirar» arriba y el diagrama abajo"""
    H = round(y_img + ancho * ih / iw + abajo)
    h = Hoja(W, H, cuaderno=True)
    h.titulo(40, 22, titulo, 27, ancho_linea=min(W - 120, len(titulo) * 12))
    h.nota(40, 68, '<b>Qué mirar</b>', 19, color=ROJO)
    h.nota(62, 96, '<ol>' + ''.join(f'<li>{t}</li>' for t in pasos) + '</ol>', 16, ancho=W - 110)
    d = Diagrama(h, datos, (W - ancho) / 2, y_img, ancho)
    return h, d


def numeros_cu(h, d, pasos_y, x0=10):
    """los números de paso del CU al costado de los mensajes, como en los apuntes"""
    ultimo, col = -99, 0
    for n, ny in pasos_y:
        y = d.p(0, ny)[1]
        col = 1 - col if y - ultimo < 14 else 0
        xn = x0 + col * 22
        h.nota(xn + (5 if n < 10 else 0), y - 10, str(n), 13.5, color=AZUL, peso=700)
        h.linea_mano(xn + 17, y + 1, d.x + 6, y + 1, '#93c5fd', .8)
        ultimo = y
    h.nota(x0, d.y - 34, 'paso<br>del CU', 13, color=AZUL)


def marcar(h, p, frases, color):
    for f in frases:
        h.resaltar(buscar(p, f), color)


# ═════════════════════════ Gestión de Eventos ═════════════════════════
def caso_eventos():
    src = pymupdf.open(os.path.join(FUENTES, 'caso-gestion-de-eventos-resuelto.pdf'))
    hojas = [hoja_titulo('Gestión de Eventos: cómo encararlo', [
        ('① La máquina', 'Es de la clase <u>Evento</u> (lo dice la consigna). Solo lo que le pasa a un evento.'),
        ('La trampa', 'El enunciado es largo: roles, alcances, entradas, promociones, pagos. Casi todas las RN de la hoja 3 hablan de la '
                      '<b>Inscripción</b> (preinscripta, inscripta, anulada): son de <i>otra clase</i>, no van en la máquina de Evento.'),
        ('Los estados de Evento (en verde)', 'EnEdicion («permanecerá en edición») · ListoParaPublicar («en condiciones de ser publicado») · '
                                             'Publicado · InscripcionAbierta · CupoLleno · InscripcionCerrada · EnCurso · Finalizado · Cancelado.'),
        ('③ El CU', 'Publicar Evento (hoja 4), flujo «sin inscripción abierta»: el evento pasa de ListoParaPublicar a <b>Publicado</b>.'),
        ('GRASP', 'Esta consigna pide un ejemplo de cada patrón: <b>Controlador</b> = el gestor · <b>Experto</b> = el evento sabe si está listo '
                  '(estaListoParaPublicar()) · <b>Creador</b> = el evento crea su HistorialEvento (new()) · <b>Bajo acoplamiento</b> y <b>Alta cohesión</b>: '
                  'el gestor no recorre el historial, se lo pide al evento.'),
        ('Ojo con la notación', 'En este caso la cátedra numeró los CU (1 Registrar evento, 7 Publicar evento, 32 Cancelar evento…) y los pone en cada flecha.')])]

    # enunciado
    p = src[0]; h = hoja_enunciado(src, 0)
    r = buscar(p, 'clase Evento'); h.resaltar(r)
    nota_margen(h, 96, '<b>①</b> la máquina es de <u>Evento</u>', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'identificando un ejemplo de cada patrón aplicado'); h.resaltar(r)
    nota_margen(h, 168, 'GRASP: decí dónde usaste cada patrón (Controlador, Experto, Creador…)', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((36, 396, 558, 766))
    nota_margen(h, 520, 'Roles, objetivo y alcances: <b>no se usan</b> para el 1º parcial.', color=GRIS)
    hojas.append(h)

    p = src[1]; h = hoja_enunciado(src, 1)
    h.velo((36, 76, 558, 190))
    marcar(h, p, ['permanecerá en edición', 'en condiciones de ser publicado'], VERDE_R)
    r = buscar(p, 'en condiciones de ser publicado')
    nota_margen(h, 226, 'se crea → <b>EnEdicion</b><br>con el formulario → <b>ListoParaPublicar</b>', flecha_a=(r[0][2], r[0][3] - 4))
    marcar(h, p, ['podrá cancelar el evento antes de que se cumpla la fecha de inicio'], VERDE_R)
    r = buscar(p, 'podrá cancelar el evento antes de que se cumpla la fecha de inicio')
    nota_margen(h, 330, '→ <b>Cancelado</b>, desde todos los estados antes del inicio', flecha_a=(r[0][2], r[0][3] - 4))
    for y0, y1 in ((395, 638), (694, 760)):
        h.velo((128, y0, 558, y1))
    nota_margen(h, 460, 'Entradas, descuentos, promociones, formulario, novedades: no tocan el estado del evento.', color=GRIS)
    marcar(h, p, ['abrir la inscripción', 'abrir las inscripciones'], VERDE_R)
    r = buscar(p, 'abrir las inscripciones')
    nota_margen(h, 640, '→ <b>InscripcionAbierta</b> (al publicar o después)', flecha_a=(r[0][2], r[0][3] - 4))
    hojas.append(h)

    p = src[2]; h = hoja_enunciado(src, 2)
    marcar(h, p, ['hasta que se complete el cupo máximo', 'se alcance la fecha de cierre de inscripciones'], VERDE_R)
    r = buscar(p, 'se alcance la fecha de cierre de inscripciones')
    nota_margen(h, 250, 'cupo completo → <b>CupoLleno</b><br>fecha de cierre → <b>InscripcionCerrada</b>', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((128, 96, 558, 200)); h.velo((128, 273, 558, 392)); h.velo((128, 396, 558, 489))
    nota_margen(h, 110, '<i>Trampa:</i> preinscripta, inscripta, anulada… son estados de la <b>Inscripción</b>, no del Evento.', color=ROJO)
    nota_margen(h, 420, 'Transferencias y acreditación: tampoco van.', color=GRIS)
    hojas.append(h)

    p = src[3]; h = hoja_enunciado(src, 3)
    r = buscar(p, 'Nombre del Caso de uso: Publicar Evento'); h.resaltar(r)
    nota_margen(h, 76, '<b>③</b> el escenario de la secuencia', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'Flujo: Publicación de evento sin inscripción abierta'); h.resaltar(r)
    nota_margen(h, 186, 'sin inscripción abierta → termina en <b>Publicado</b>', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'usuario logueado'); h.resaltar(r)
    nota_margen(h, 236, 'usuario logueado → Sesion → Usuario → Organizador', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    r = buscar(p, 'Listo para Publicar”', 0); h.resaltar(r, VERDE_R)
    nota_margen(h, 290, '«en estado…» → preguntarle al evento su estado actual (loop)', tam=14)
    r = buscar(p, 'Cambia el estado del evento a “Publicado”'); h.resaltar(r, VERDE_R); h.circulo(r[0], ROJO, 1.4, 3)
    nota_margen(h, 360, '<i><b>cambio de estado</b></i>: ListoParaPublicar → Publicado', flecha_a=(r[0][2] + 3, r[0][3] - 4), color=ROJO)
    r = buscar(p, 'Fin del CU'); h.resaltar(r)
    nota_margen(h, 412, 'finCU()', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((48, 427, 558, 534))
    nota_margen(h, 470, 'alternativos: no se dibujan', color=GRIS)
    hojas.append(h)

    # máquina
    datos, iw, ih = imagen(src, 4)
    h, d = hoja_diagrama('① Máquina de estados de Evento', [
        'El ● con <b>1 Registrar evento /new()</b> al primer estado: <b>EnEdicion</b>.',
        '<b>32 Cancelar evento /cancelar()</b> sale de todos los estados que todavía no empezaron: es la misma flecha repetida.',
        'Mismo CU, dos destinos: <b>7 Publicar evento</b> [y no abre la inscripción] → Publicado · [y abre la inscripción] → InscripcionAbierta.',
        '<b>Autotransición</b> (flecha que vuelve al mismo estado): el CU pasa pero el estado no cambia (34 Validar cierre [no se llenó el cupo…]).'],
        datos, iw, ih, 640, 250, W=900)
    h.circulo(d.r(20, 60, 45, 95), ROJO, 1.6, 4)
    h.nota(*d.p(-184, 40), 'SIEMPRE<br>● → new()', 16, color=ROJO)
    h.flecha(*d.p(-80, 70), *d.p(15, 78), color=ROJO, curva=.1)
    h.circulo(d.r(325, 15, 485, 40), AZUL, 1.3, 3)
    h.nota(*d.p(1010, 20), 'el mismo CU<br>desde muchos<br>estados → <b>Cancelado</b>', 15, color=AZUL)
    h.flecha(*d.p(1010, 50), *d.p(665, 60), color=AZUL, curva=-.1)
    h.circulo(d.r(198, 540, 350, 590), ROJO, 1.3, 3); h.circulo(d.r(15, 805, 150, 850), ROJO, 1.3, 3)
    h.nota(*d.p(-184, 680), 'mismo CU (7),<br>2 salidas según<br>la <b>condición</b>', 15, color=ROJO)
    h.flecha(*d.p(-60, 760), *d.p(10, 820), color=ROJO, curva=-.15)
    h.circulo(d.r(200, 1060, 245, 1100), VERDE, 1.6, 4)
    h.nota(*d.p(-184, 1000), 'autotransición:<br>vuelve al mismo<br>estado', 15, color=VERDE)
    h.flecha(*d.p(-60, 1075), *d.p(195, 1085), color=VERDE, curva=.1)
    h.circulo(d.r(835, 50, 860, 75), ROJO, 1.6, 4)
    h.nota(*d.p(1010, 120), 'final ◉', 16, color=ROJO)
    h.flecha(*d.p(1008, 130), *d.p(868, 72), color=ROJO, curva=.1)
    hojas.append(h)

    # clases
    datos, iw, ih = imagen(src, 5)
    h, d = hoja_diagrama('② Vista de análisis', [
        '<b>Sí o sí</b>: la Interfaz «boundary» ⇄ el Gestor «control» (punteadas), <b>Evento</b> (la clase de la máquina) y <b>Estado</b>.',
        '<b>HistorialEvento</b> = el CambioEstado de este caso (fechaHoraDesde / fechaHoraHasta): guarda cada cambio.',
        'Usuario logueado → <b>Sesion</b> → <b>Usuario</b> → Organizador.',
        'La cátedra deja en gris <b>CuentaBancaria</b>: no la usa el CU, no hace falta.'],
        datos, iw, ih, 700, 250, W=900)
    for c in [(48, 18, 305, 228), (498, 3, 746, 303), (318, 638, 552, 1112), (30, 292, 253, 580)]:
        h.caja(d.r(*c), ROJO, 1.8)
    h.circulo(d.r(305, 120, 500, 172), ROJO, 1.4, 3)
    h.nota(*d.p(-120, -40), '<b>SIEMPRE</b>: Interfaz ⇄ Gestor (punteadas)', 16, color=ROJO)
    h.flecha(*d.p(150, -10), *d.p(390, 120), color=ROJO, curva=-.1)
    h.nota(*d.p(-131, 690), 'Historial<br>= Cambio-<br>Estado', 15, color=ROJO)
    h.flecha(*d.p(-40, 740), *d.p(14, 740), color=ROJO, curva=.05)
    h.nota(*d.p(-125, 420), 'Estado →', 16, color=ROJO, peso=700)
    h.nota(*d.p(1000, 820), 'la clase de<br>la máquina', 15, color=ROJO)
    h.flecha(*d.p(1000, 860), *d.p(560, 900), color=ROJO, curva=.12)
    h.nota(*d.p(1000, 470), 'gris: no se usa<br>en el CU', 15, color=GRIS)
    hojas.append(h)

    # secuencia (una hoja larga)
    datos, iw, ih = imagen(src, 6)
    h, d = hoja_diagrama('③ Secuencia: Publicar Evento', [
        'Arranca con la opción → <b>habilitarVentana()</b> → el gestor (acá lo crea la interfaz).',
        'Usuario logueado: el gestor se lo pide a <b>actual:Sesion</b> (conocerUsuario → getNombre) y busca al Organizador (*esTuUsuario).',
        '«eventos en estado Listo para Publicar» → <b>loop</b> por cada evento: el evento le pregunta a su historial actual y al Estado (Experto).',
        'Cambio de estado (paso 8): buscarEstadoPublicado (*esAmbitoEvento, *esPublicado) + fecha y hora → <b>publicar()</b>: '
        'setFechaHoraFin() al historial actual y new() del nuevo HistorialEvento.'],
        datos, iw, ih, 860, 270, W=960)
    numeros_cu(h, d, [(1, 60), (2, 193), (3, 481), (4, 498), (5, 815), (6, 838), (7, 936), (8, 958)])
    h.caja(d.r(0, 52, 250, 150), ROJO, 1.6)
    h.nota(*d.p(400, 110), '<b>SIEMPRE</b> arranca así', 16, color=ROJO)
    h.flecha(*d.p(398, 120), *d.p(255, 120), color=ROJO, curva=.1)
    h.caja(d.r(215, 185, 410, 255), AZUL, 1.2)
    h.nota(*d.p(560, 185), 'usuario logueado', 15, color=AZUL)
    h.flecha(*d.p(558, 195), *d.p(415, 215), color=AZUL, curva=.1)
    h.circulo(d.r(430, 300, 723, 435), ROJO, 1.4, 4)
    h.nota(*d.p(735, 445), 'loop: ¿está listo?<br>→ historial actual → Estado', 15, color=ROJO)
    h.caja(d.r(215, 858, 830, 1080), ROJO, 1.6)
    h.nota(*d.p(250, 750), '<b>cambio de estado</b> (el recuadro):<br>Estado nuevo + fecha → publicar() → historial', 15.5, color=ROJO)
    h.flecha(*d.p(330, 800), *d.p(330, 855), color=ROJO, curva=.05)
    h.resaltar([d.r(240, 1085, 275, 1098)], AMARILLO, 2)
    h.nota(*d.p(290, 1078), '← finCU()', 15, color=ROJO)
    hojas.append(h)
    return hojas


# ═════════════════════════ La Estrella de la Muerte ═════════════════════════
def caso_estrella():
    src = pymupdf.open(os.path.join(FUENTES, 'caso-estrella-de-la-muerte-resuelto.pdf'))
    hojas = [hoja_titulo('La Estrella de la Muerte: cómo encararlo', [
        ('① La máquina', 'Es de la clase <u>OrdenReubicacion</u>.'),
        ('Mucha historia', 'Las hojas 1 a 3 son casi todo historia. Lo que sirve: la jerarquía (una unidad militar está <b>contenida</b> en otra), '
                           'que se guardan los <b>cambios de rango</b> (HistorialRango) y la explicación de la orden. Las RN de la hoja 4 traen los estados.'),
        ('Los estados (en verde)', 'Creada · Aprobada · Rechazada · Comunicada · Vencida · EnProceso · EjecutadaSatisfactoriamente / '
                                   'EjecutadaInsatisfactoriamente · Cancelada.'),
        ('La excepción', 'Las órdenes de Darth Vader o un Gran Almirante están <b>aprobadas desde su creación</b> → del ● salen 2 flechas con '
                         'condición: [la creó un rango inferior] /new() → Creada · [la creó un Gran Almirante o Darth Vader] /new() → Aprobada.'),
        ('③ El CU', 'Registrar Orden de Reubicación (30), con un <b>Gran Almirante</b>: la orden nace Aprobada. En la secuencia el gestor busca el '
                    'Estado Aprobada y crea la orden con new(); la orden crea su CambioEstado (Creador).'),
        ('Ojo con la notación', 'En esta máquina la cátedra no puso el CU en cada flecha. En los parciales de ahora sí: <b>N. CU [condición] /método()</b>.')])]

    p = src[0]; h = hoja_enunciado(src, 0)
    r = buscar(p, 'clase OrdenReubicacion'); h.resaltar(r)
    nota_margen(h, 140, '<b>①</b> la máquina es de <u>OrdenReubicacion</u>', flecha_a=(r[0][2], r[0][3] - 4))
    h.velo((34, 520, 562, 674))
    nota_margen(h, 560, 'Historia: se lee rápido.', color=GRIS)
    nota_margen(h, 690, 'jerarquía: una unidad está dentro de otra → <b>UnidadMilitar contenedora</b>', tam=14)
    hojas.append(h)

    p = src[1]; h = hoja_enunciado(src, 1)
    h.velo((34, 96, 562, 312)); h.velo((34, 720, 562, 750))
    r = buscar(p, 'registro de los cambios de rango'); h.resaltar(r)
    nota_margen(h, 600, 'historial de rangos → <b>HistorialRango</b> (en la secuencia: actual:HistorialRango)', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    nota_margen(h, 180, 'Historia: no hace falta para el parcial.', color=GRIS)
    hojas.append(h)

    p = src[2]; h = hoja_enunciado(src, 2)
    h.velo((34, 96, 562, 352))
    nota_margen(h, 180, 'Historia.', color=GRIS)
    nota_margen(h, 420, 'Desde acá: qué es la <b>orden de reubicación</b> y qué datos guarda → atributos.', tam=14)
    hojas.append(h)

    p = src[3]; h = hoja_enunciado(src, 3)
    h.velo((34, 154, 562, 312))
    nota_margen(h, 210, 'Objetivo y alcances: no se usan.', color=GRIS)
    marcar(h, p, ['puede crear una Orden de Reubicación'], VERDE_R)
    marcar(h, p, ['La orden puede ser aceptada o rechazada'], VERDE_R)
    r = buscar(p, 'Están aprobadas desde su creación'); h.resaltar(r); h.circulo(r[0], ROJO, 1.4, 3)
    nota_margen(h, 440, '<i><b>Excepción</b></i>: nace Aprobada → el ● tiene 2 salidas con condición', flecha_a=(r[0][2] + 3, r[0][3] - 4), color=ROJO)
    for f in ('la misma debe ser comunicada', 'se considera como vencida', 'ejecutada satisfactoriamente', 'ejecutada insatisfactoriamente',
              'puede cancelarla hasta antes de que haya sido aprobada'):
        h.resaltar(buscar(p, f), VERDE_R)
    nota_margen(h, 382, 'Creada → Aprobada / Rechazada', tam=14)
    nota_margen(h, 530, 'Aprobada → Comunicada · si se pasa la fecha → Vencida', tam=14)
    nota_margen(h, 660, 'condición: [se cumplió la fecha óptima] → Satisfactoriamente; si no → Insatisfactoriamente', tam=14)
    hojas.append(h)

    p = src[5]; h = hoja_enunciado(src, 5)
    r = buscar(p, 'Registrar Orden de Reubicación'); h.resaltar(r)
    nota_margen(h, 96, '<b>③</b> el escenario de la secuencia', flecha_a=(r[0][2], r[0][3] - 4))
    r = buscar(p, 'Oficial de rango Gran Almirante registra una orden de reubicación'); h.resaltar(r)
    nota_margen(h, 180, 'el escenario es con un Gran Almirante → la orden nace <b>Aprobada</b>', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    r = buscar(p, 'Valida el rango del oficial logueado'); h.resaltar(r)
    nota_margen(h, 262, 'usuario logueado + su rango actual (HistorialRango)', flecha_a=(r[0][2], r[0][3] - 4), tam=14)
    r = buscar(p, 'Registra la orden de reubicación en estado aprobada'); h.resaltar(r, VERDE_R); h.circulo(r[0], ROJO, 1.4, 3)
    nota_margen(h, 600, '<i><b>se crea</b></i> el objeto ya en un estado: Estado Aprobada + new() de la orden', color=ROJO, tam=14)
    hojas.append(h)

    # máquina
    datos, iw, ih = imagen(src, 6)
    h, d = hoja_diagrama('① Máquina de estados de OrdenReubicacion', [
        'Un solo ● pero <b>2 salidas con condición</b>, según quién crea la orden: las dos con <b>/new()</b>.',
        '<b>Autotransiciones</b> [no ha pasado la fecha de vencimiento] /controlarVencimiento(): el control corre pero el estado no cambia.',
        'Con condición, siempre el par: [ha pasado…] → Vencida · [no ha pasado…] → se queda.',
        'Los estados de los que no se sale van al final ◉ (sin método).'],
        datos, iw, ih, 860, 250, W=900)
    h.circulo(d.r(568, 65, 600, 97), ROJO, 1.6, 4)
    h.circulo(d.r(305, 30, 545, 75), ROJO, 1.3, 3); h.circulo(d.r(605, 30, 820, 75), ROJO, 1.3, 3)
    h.nota(*d.p(380, 130), '● con 2 salidas:<br>condición + new()', 15.5, color=ROJO)
    h.flecha(*d.p(470, 128), *d.p(575, 95), color=ROJO, curva=-.15)
    h.circulo(d.r(15, 55, 185, 112), VERDE, 1.4, 3)
    h.nota(*d.p(20, 175), 'autotransición', 15.5, color=VERDE)
    h.flecha(*d.p(60, 172), *d.p(80, 118), color=VERDE, curva=.1)
    h.circulo(d.r(322, 400, 350, 428), ROJO, 1.6, 4)
    h.nota(*d.p(80, 470), 'final ◉: sin método', 15.5, color=ROJO)
    h.flecha(*d.p(200, 475), *d.p(318, 425), color=ROJO, curva=-.1)
    hojas.append(h)

    # clases
    datos, iw, ih = imagen(src, 7)
    h, d = hoja_diagrama('② Vista de análisis', [
        '<b>Sí o sí</b>: Pantalla ⇄ Gestor (punteadas), <b>OrdenReubicacion</b> (la clase de la máquina), <b>Estado</b> y <b>CambioEstado</b>.',
        'Para validar el rango del logueado: Sesion → Soldado → HistorialRango → Rango.',
        'UnidadMilitar se contiene a sí misma (la asociación que vuelve a la misma clase = la jerarquía).'],
        datos, iw, ih, 620, 220, W=900)
    for c in [(25, 40, 312, 562), (400, 55, 678, 620), (340, 835, 582, 1337), (70, 583, 298, 728), (27, 768, 257, 1018)]:
        h.caja(d.r(*c), ROJO, 1.8)
    h.circulo(d.r(310, 215, 400, 285), ROJO, 1.4, 3)
    h.nota(*d.p(-213, 200), '<b>SIEMPRE</b><br>Pantalla ⇄<br>Gestor<br>(punteadas)', 15.5, color=ROJO)
    h.flecha(*d.p(-90, 300), *d.p(20, 300), color=ROJO, curva=.1)
    h.nota(*d.p(-200, 640), 'Estado →', 16, color=ROJO, peso=700)
    h.nota(*d.p(-213, 860), 'CambioEstado:<br>el historial →', 15.5, color=ROJO)
    h.nota(*d.p(-213, 1080), 'la clase de<br>la máquina', 15.5, color=ROJO)
    h.flecha(*d.p(-90, 1130), *d.p(330, 1100), color=ROJO, curva=-.05)
    h.nota(*d.p(940, 420), 'rango del<br>logueado', 15, color=AZUL)
    h.nota(*d.p(930, 1060), 'jerarquía:<br>se contiene<br>a sí misma', 15, color=AZUL)
    hojas.append(h)

    # secuencia: una sola hoja larga (en el original estaba cortada en dos)
    datos, iw, ih = imagen(src, 8)
    h, d = hoja_diagrama('③ Secuencia: Registrar Orden de Reubicación', [
        'Arranca igual que siempre: opción → <b>habilitarPantalla()</b> → el gestor.',
        'Paso 2: valida el rango del logueado: Sesion → Soldado → <b>*esActual()</b> en el historial de rangos → Rango.',
        '«busca y muestra» → <b>loop</b> por cada unidad militar (varios mensajes) · *getNombre() cuando es uno solo.',
        'Al final no cambia un estado: <b>crea la orden ya Aprobada</b>: buscarEstadoAprobada (*esAprobada) → new() de la orden → la orden '
        'crea su CambioEstado (Creador).'],
        datos, iw, ih, 900, 250, W=980, abajo=60)
    numeros_cu(h, d, [(1, 65), (2, 105), (3, 200), (4, 247), (5, 278), (6, 499), (7, 528), (8, 542), (9, 582), (10, 705), (11, 731),
                      (12, 746), (13, 805), (14, 820), (15, 855)])
    h.caja(d.r(25, 55, 185, 100), ROJO, 1.6)
    h.nota(*d.p(200, 30), '<b>SIEMPRE</b> arranca así', 15.5, color=ROJO)
    h.caja(d.r(180, 102, 490, 192), AZUL, 1.2)
    h.nota(*d.p(510, 150), 'usuario logueado y su rango', 15, color=AZUL)
    h.circulo(d.r(650, 305, 840, 470), ROJO, 1.4, 4)
    h.nota(*d.p(850, 470), 'loop: varios<br>mensajes por<br>unidad', 15, color=ROJO)
    h.caja(d.r(178, 850, 820, 1012), ROJO, 1.6)
    h.nota(*d.p(330, 760), '<b>crear con estado</b>: Estado Aprobada + fecha<br>→ new() de la orden → new() de su CambioEstado', 15.5, color=ROJO)
    h.flecha(*d.p(420, 805), *d.p(420, 848), color=ROJO, curva=.05)
    h.resaltar([d.r(196, 995, 222, 1007)], AMARILLO, 2)
    h.nota(*d.p(230, 1012), '← finCU()', 15, color=ROJO)
    hojas.append(h)
    return hojas


def main():
    for nombre, f, tit in (('guia-paso-a-paso', guia_salud_mental, 'Paso a paso del práctico (Consultorio de Salud Mental)'),
                           ('caso-gestion-de-eventos-resuelto', caso_eventos, 'Gestión de Eventos, resuelto y anotado'),
                           ('caso-estrella-de-la-muerte-resuelto', caso_estrella, 'La Estrella de la Muerte, resuelto y anotado')):
        n = armar(f(), os.path.join(SALIDA, nombre + '.pdf'), 'DSI · 1º parcial · ' + tit)
        print(nombre + '.pdf', n, 'hojas')


if __name__ == '__main__':
    main()
