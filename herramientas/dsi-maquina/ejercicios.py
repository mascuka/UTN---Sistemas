"""Práctica de máquinas de estado (DSI · 1º parcial): los casos, las partes y lo básico.

Cada caso es la máquina de una clase de un parcial real (la resolución es la de los PDF del 1º parcial:
herramientas/quiz/dsi1_parciales.py y dsi1_mas_parciales.py, con las convenciones de la guía del práctico).
Las posiciones vienen de esos dibujos, llevadas a un lienzo de 1000 de ancho.

Una máquina es una lista de nodos y una de transiciones:
  nodo: {id, t: 'e' (estado) | 'i' (inicial) | 'f' (final), n, x, y, alt: [otros nombres aceptados], por}
  transición: {d, h, ev, lx, ly, off, pts, lado, ok, met, guarda, opc, por}
    ev: el texto como lo escribe la cátedra («3. Registrar pago de cuota [condición] /método()»), con \n para cortar
    lx, ly: dónde va el texto; off: corrimiento de una flecha paralela; pts: quiebres; lado: de qué lado va el lazo
    ok: expresión que tiene que cumplir el texto del alumno (el caso de uso o el método), met: el método
    guarda: desde el mismo estado, el mismo caso de uso lleva a dos estados (hace falta la condición)
    opc: no es obligatoria (las autotransiciones); por: de qué regla sale
"""
import re
import unicodedata

ANCHO = 1000
VACIAS = {'de', 'del', 'la', 'el', 'los', 'las', 'un', 'una', 'en', 'con', 'para', 'por', 'al', 'a', 'o', 'y', 'que', 'se', 'su', 'sus'}


def norm(t):
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', ' ', t)


def slug(n):
    return re.sub(r'[^a-z0-9]', '', norm(n))


def cu_de(ev):
    """«3. Registrar pago de cuota\n[condición] /pagar()» → «Registrar pago de cuota»."""
    t = ev.replace('\n', ' ')
    t = re.split(r'\[|/', t)[0]
    return re.sub(r'^\s*\d+\.\s*', '', t).strip()


def metodo_de(ev):
    m = re.search(r'/\s*([A-Za-zÁÉÍÓÚáéíóúñÑ]+)\s*\(', ev.replace('\n', ' '))
    return m.group(1) if m else ''


def regex_ok(ev):
    """Lo que tiene que decir el texto del alumno: el caso de uso (el verbo y otra palabra) o el método."""
    partes = []
    cu = cu_de(ev)
    if cu:
        alts = []
        for tramo in re.split(r'\bo\b', norm(cu)):   # «Pausar plan alimentario o Cancelar plan alimentario»
            pal = [w for w in tramo.split() if w not in VACIAS and len(w) > 2]
            if not pal: continue
            verbo = pal[0][:5]
            resto = [w[:5] for w in pal[1:]]
            alts.append(verbo + (r'.*(' + '|'.join(resto) + ')' if resto else ''))
        if alts: partes.append('|'.join(f'(?:{a})' for a in alts))
    met = metodo_de(ev)
    if met:
        partes.append(slug(met)[:max(6, len(slug(met)) - 2)])
    return '|'.join(f'(?:{p})' for p in partes) if partes else '.'


def maquina(E, T, W, H, iniciales, finales, alt=None, por_e=None, por_t=None, opc=()):
    """Lleva un dibujo de herramientas/quiz (estados, transiciones, iniciales y finales) al formato de la práctica."""
    f = min(1, ANCHO / W)
    P = lambda v: round(v * f)
    alt, por_e, por_t = alt or {}, por_e or {}, por_t or {}
    nodos = [dict(id=slug(n), t='e', n=n, x=P(x), y=P(y), alt=alt.get(n, []), por=por_e.get(n, '')) for n, (x, y) in E.items()]
    trans = []
    for k, (x, y, dest, ev, (tx, ty)) in enumerate(iniciales):
        nodos.append(dict(id=f'_i{k}', t='i', n='', x=P(x), y=P(y)))
        trans.append(dict(d=f'_i{k}', h=slug(dest), ev=ev, lx=P(tx), ly=P(ty)))
    for k, (x, y) in enumerate(finales):
        nodos.append(dict(id=f'_f{k}', t='f', n='', x=P(x), y=P(y)))
    for j, (a, b, ev, (tx, ty), q) in enumerate(T):
        d = '_' + a.lower() if re.fullmatch(r'F\d+', a) else slug(a)
        h = '_' + b.lower() if re.fullmatch(r'F\d+', b) else slug(b)
        tr = dict(d=d, h=h, ev=ev)
        if ev:
            tr.update(lx=P(tx), ly=P(ty))
        if isinstance(q, str): tr['lado'] = q
        elif isinstance(q, tuple) and q and q[0] in ('dx', 'dy'): tr['off'] = [q[0], P(q[1])]
        elif isinstance(q, list): tr['pts'] = [[P(px), P(py)] for px, py in q]
        if ev and not h.startswith('_f'):
            tr['ok'] = regex_ok(ev)
            tr['met'] = metodo_de(ev)
            tr['por'] = por_t.get(j, '')
            if d == h or j in opc: tr['opc'] = True
        trans.append(tr)
    # Desde el mismo estado, el mismo caso de uso a dos estados distintos: hace falta la condición
    for tr in trans:
        if not tr.get('ok'): continue
        cu = norm(cu_de(tr['ev']))
        if any(o is not tr and o.get('ok') and o['d'] == tr['d'] and o['h'] != tr['h'] and norm(cu_de(o['ev'])) == cu for o in trans):
            tr['guarda'] = True
    return dict(W=ANCHO if W > ANCHO else W, H=P(H), nodos=nodos, trans=trans)


def casos_de_uso(m):
    """Los casos de uso que disparan las transiciones (para nombrar los eventos), sin repetir, los numerados primero."""
    vistos = []
    for tr in m['trans']:
        if not tr['ev']: continue
        t = tr['ev'].replace('\n', ' ')
        t = re.split(r'\[|/', t)[0].strip()
        for parte in re.split(r'\s+o\s+(?=[A-ZÁÉÍÓÚ0-9])', t):
            parte = parte.strip()
            if parte and parte not in vistos: vistos.append(parte)
    # Si uno es el comienzo de otro («3. Registrar pago de cuota» y «… de un préstamo»), queda el largo
    vistos = [v for v in vistos if not any(o != v and norm(o).startswith(norm(v)) for o in vistos)]
    num = lambda s: int(re.match(r'(\d+)\.', s).group(1)) if re.match(r'\d+\.', s) else 999
    return sorted(vistos, key=lambda s: (num(s), s))


# ───────────────────────── Los casos ─────────────────────────
CASOS = {}

# CreditIn 2026 · Cuota (la máquina la dio la cátedra en el 3º parcial de 2026, mismo dominio)
CASOS['cuota'] = dict(
    origen='1º parcial 30/05/2026', corto='CreditIn · Cuota', clase='Cuota', dominio='CreditIn, préstamos personales',
    resumen='Las cuotas de un préstamo: se programan o se anulan con la evaluación, vencen, se pagan o quedan incobrables. Es la máquina que dio la cátedra.',
    historial='Sin historial: «en cada momento está en una situación». No cambia la máquina (solo la vista de clases: asociación directa a Estado).',
    reglas=[('Acreditación de los préstamos', 'Al solicitarse un préstamo, sus cuotas quedan <b>pendientes de acreditación</b>. Cada cuota tiene número, fecha de vencimiento, monto base y días de atraso; en cada momento está en una situación.'),
            ('Evaluación de un préstamo', 'Un equipo financiero evalúa el historial crediticio del cliente. Si es positivo, el préstamo se acredita; si no, se rechaza. Si se aprueba, todas sus cuotas pasan a <b>programadas</b> y se deben pagar hasta el día del vencimiento; si se rechaza, las cuotas quedan <b>anuladas</b>.'),
            ('Determinación de mora', 'Una cuota está vencida cuando pasa su fecha de vencimiento sin pago. Todos los días a la medianoche un proceso revisa las cuotas de los préstamos activos y, si el vencimiento es menor a la fecha actual, la pasa a <b>vencida</b>. Registrado el pago de una cuota (programada o vencida), queda <b>pagada</b>.'),
            ('Deudores incobrables', 'Si pasados 180 días del vencimiento de la primera cuota de un préstamo esta no se pagó, la empresa inicia acciones judiciales y cada una de sus cuotas (programadas o vencidas) pasa a <b>incobrable</b>.')],
    contexto=['Los números de los casos de uso son los que usó la cátedra en este dominio: 1. Solicitar préstamo, 2. Evaluar solicitud de préstamo, 3. Registrar pago de cuota, 4. Validar vencimiento de préstamo y 10. Iniciar acción judicial.',
              'El proceso de la medianoche también es un caso de uso (4. Validar vencimiento de préstamo).',
              'La autotransición de Programada es la validación que no vence la cuota; la de Vencida, la que la vuelve a encontrar vencida. No son obligatorias.'],
    m=maquina({'PendienteDeAcreditacion': (185, 90), 'Programada': (440, 90), 'Anulada': (185, 330), 'Vencida': (800, 90), 'Pagada': (610, 330), 'Incobrable': (960, 330)},
              [('PendienteDeAcreditacion', 'Programada', '2. Evaluar solicitud de préstamo\n[y la evaluación es exitosa] /programar()', (300, 44), None),
               ('PendienteDeAcreditacion', 'Anulada', '2. Evaluar solicitud\nde préstamo [y la\nevaluación es negativa]\n/anular()', (100, 196), None),
               ('Programada', 'Programada', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de vencimiento = NO]', (440, 14), None),
               ('Programada', 'Vencida', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de\nvencimiento = SÍ] /vencer()', (620, 114), None),
               ('Vencida', 'Vencida', '4. Validar vencimiento de préstamo\n[fecha actual > fecha de\nvencimiento = SÍ] /vencer()', (820, 10), None),
               ('Programada', 'Pagada', '3. Registrar pago de\ncuota de un préstamo\n/pagar()', (604, 226), None),
               ('Vencida', 'Pagada', '3. Registrar pago de\ncuota de un préstamo\n/pagar()', (770, 236), None),
               ('Vencida', 'Incobrable', '10. Iniciar acción\njudicial\n/marcarIncobrable()', (945, 186), None),
               ('Programada', 'Incobrable', '10. Iniciar acción judicial /marcarIncobrable()', (700, 412), [(440, 425), (960, 425)]),
               ('Anulada', 'F0', '', (0, 0), None), ('Pagada', 'F1', '', (0, 0), None), ('Incobrable', 'F2', '', (0, 0), None)],
              1080, 450, [(30, 90, 'PendienteDeAcreditacion', '1. Solicitar préstamo\n/new()', (70, 50))], [(185, 420), (720, 330), (1055, 330)],
              alt={'PendienteDeAcreditacion': ['pendiente', 'pteacreditacion', 'pteacred'], 'Incobrable': ['incobrables']},
              por_e={'PendienteDeAcreditacion': 'Regla «Acreditación»: al solicitarse el préstamo, las cuotas quedan pendientes de acreditación.',
                     'Programada': 'Regla «Evaluación»: si se aprueba, todas las cuotas pasan a programadas.',
                     'Anulada': 'Regla «Evaluación»: si se rechaza, las cuotas quedan anuladas.',
                     'Vencida': 'Regla «Determinación de mora»: el proceso de la medianoche la pasa a vencida.',
                     'Pagada': 'Regla «Determinación de mora»: registrado el pago (programada o vencida), queda pagada.',
                     'Incobrable': 'Regla «Deudores incobrables»: con la acción judicial, cada cuota pasa a incobrable.'},
              por_t={0: 'Evaluación positiva: las cuotas pasan a programadas.', 1: 'Evaluación negativa: las cuotas quedan anuladas.',
                     3: 'El proceso de la medianoche encuentra el vencimiento menor a la fecha actual.', 5: 'Se paga una cuota programada.',
                     6: 'También se puede pagar una cuota vencida.', 7: 'Acción judicial: las vencidas pasan a incobrables.',
                     8: 'Acción judicial: también las programadas pasan a incobrables.'}))

# CreditIn 2026 · Préstamo
CASOS['prestamo'] = dict(
    origen='1º parcial 30/05/2026', corto='CreditIn · Préstamo', clase='Prestamo', dominio='CreditIn, préstamos personales',
    resumen='El préstamo se crea, se acredita o se rechaza, entra y sale de la mora con el pago de las cuotas, termina finalizado o con acción judicial.',
    historial='Con historial: «un registro de las distintas situaciones» (CambioEstado). No cambia la máquina.',
    reglas=[('Acreditación de los préstamos', 'Un cliente puede solicitar un préstamo, momento en el cual el préstamo se considera <b>creado</b>. Se registra la fecha y hora de solicitud y de acreditación, el monto otorgado, la tasa y un número único.'),
            ('Evaluación de un préstamo', 'Un equipo financiero evalúa el historial crediticio del cliente. Si es positivo, el préstamo se acredita en la cuenta del cliente y queda <b>al día</b>; si no, queda <b>rechazado</b>.'),
            ('Información sobre cada préstamo', 'Se debe mantener la situación actual de cada préstamo y <b>un registro de las distintas situaciones</b> por las que pasa a lo largo del tiempo.'),
            ('Préstamos al día y en mora', 'La situación del préstamo depende de sus cuotas: si hay cuotas vencidas está <b>en mora</b>; pagarlas lo regulariza. Está al día cuando ninguna cuota está vencida.'),
            ('Determinación de mora', 'Todos los días a la medianoche un proceso revisa las cuotas de los préstamos activos y, si el vencimiento es menor a la fecha actual, pasa la cuota a vencida; eso también pasa el préstamo a <b>en mora</b>.'),
            ('Registro de pagos', 'Por cada cuota que se paga se genera un pago. <b>Cuando se paga la última cuota, el préstamo se considera finalizado.</b>'),
            ('Deudores incobrables', 'Si pasados 180 días del vencimiento de la primera cuota de un préstamo esta no se pagó, la empresa inicia acciones judiciales: el préstamo en mora pasa a <b>con acción judicial</b>.')],
    contexto=['Los números de los casos de uso son los que usó la cátedra en este dominio (1, 2, 3, 4 y 10).',
              'El préstamo está activo mientras está al día o en mora.',
              'Las autotransiciones (pagos que no cambian el estado) salen de los flujos alternativos del caso de uso 3: no son obligatorias.'],
    m=maquina({'Creado': (150, 110), 'AlDía': (470, 110), 'EnMora': (470, 300), 'Finalizado': (800, 205), 'Rechazado': (150, 300), 'ConAcciónJudicial': (470, 450)},
              [('Creado', 'AlDía', '2. Evaluar solicitud de préstamo\n[evaluación positiva] /acreditar()', (310, 74), None),
               ('Creado', 'Rechazado', '2. Evaluar solicitud\nde préstamo [evaluación\nnegativa] /rechazar()', (74, 196), None),
               ('AlDía', 'AlDía', '3. Registrar pago de cuota de un préstamo\n[no es la última cuota impaga] /actualizarSaldo()', (470, 28), None),
               ('AlDía', 'EnMora', '4. Validar vencimiento de préstamo\n[venció una cuota impaga]\n/marcarEnMora()', (330, 196), ('dx', -22)),
               ('EnMora', 'AlDía', '3. Registrar pago de cuota\n[era la única vencida]\n/regularizar()', (585, 196), ('dx', 22)),
               ('EnMora', 'EnMora', '3. Registrar pago de cuota\n[quedan otras vencidas]\n/actualizarSaldo()', (296, 338), 'izq'),
               ('AlDía', 'Finalizado', '3. Registrar pago de cuota de un préstamo\n[pagó la última cuota] /finalizar()', (710, 96), None),
               ('EnMora', 'Finalizado', '3. Registrar pago de cuota de un préstamo\n[pagó la última cuota] /finalizar()', (715, 300), None),
               ('EnMora', 'ConAcciónJudicial', '10. Iniciar acción judicial [pasaron 180 días\ndel vencimiento de la primera cuota impaga]\n/iniciarAccionJudicial()', (660, 384), None),
               ('Rechazado', 'F0', '', (0, 0), None), ('Finalizado', 'F1', '', (0, 0), None), ('ConAcciónJudicial', 'F2', '', (0, 0), None)],
              980, 490, [(30, 110, 'Creado', '1. Solicitar préstamo\n/new()', (76, 64))], [(150, 390), (925, 205), (690, 450)],
              alt={'Creado': ['solicitado', 'pendiente', 'pendientedeevaluacion'], 'AlDía': ['acreditado', 'vigente', 'activo'], 'EnMora': ['moroso', 'conmora'],
                   'ConAcciónJudicial': ['enaccionjudicial', 'judicial', 'accionjudicial', 'judicializado', 'incobrable']},
              por_e={'Creado': 'Regla «Acreditación»: al solicitarlo, el préstamo se considera creado.',
                     'AlDía': 'Regla «Evaluación»: si es positiva, queda al día.', 'Rechazado': 'Regla «Evaluación»: si no, queda rechazado.',
                     'EnMora': 'Regla «Préstamos al día y en mora»: con cuotas vencidas está en mora.',
                     'Finalizado': 'Regla «Registro de pagos»: cuando se paga la última cuota, se considera finalizado.',
                     'ConAcciónJudicial': 'Regla «Deudores incobrables»: el préstamo en mora pasa a con acción judicial.'},
              por_t={0: 'Evaluación positiva: se acredita y queda al día.', 1: 'Evaluación negativa: queda rechazado.',
                     3: 'El proceso de la medianoche vence una cuota: el préstamo pasa a en mora.', 4: 'Pagar las cuotas vencidas lo regulariza.',
                     6: 'Se pagó la última cuota.', 7: 'También puede pagar la última estando en mora.',
                     8: 'A los 180 días del vencimiento de la primera cuota impaga se inicia la acción judicial.'}))

# BVG 2020 · Ticket
CASOS['ticket'] = dict(
    origen='1º parcial 2020', corto='BVG · Ticket', clase='Ticket', dominio='BVG, subtes de Berlín',
    resumen='El ticket se compra para una fecha, entra en vigencia, avisa que está por vencer, vence, se renueva, se pausa, se devuelve o se da de baja.',
    historial='Con historial: «mantener la evolución de los estados del ticket». No cambia la máquina.',
    reglas=[('Vigencia de un ticket', 'La fecha de vigencia indica desde cuándo se puede usar el ticket y se define al comprarlo (por ejemplo, comprar hoy un Tageskarte que empiece el lunes próximo).'),
            ('Devolución de un ticket', 'El pasajero puede <b>devolver</b> un ticket siempre que no haya entrado en vigor; se le reintegra el 100 % de lo que pagó.'),
            ('Pausa de tickets', 'Un ticket se puede <b>pausar</b> si no se va a usar por un período (no más de 30 días); al hacerlo se extiende su fecha de vigencia. Solo para 15-Tage-Karte o Monatskarte.'),
            ('Tickets con vencimiento próximo', 'Se notifica al pasajero de los tickets que están <b>por vencer</b>, con una anticipación definida según el tipo; el pasajero los distingue en la aplicación con una etiqueta.'),
            ('Renovaciones de tickets', 'Un ticket se puede <b>renovar</b> si está próximo a vencer o <b>vencido</b>; en este último caso solo durante 24 horas. Al renovarse se extiende su vigencia según el tipo; se puede renovar las veces que se quiera.'),
            ('Baja de tickets', 'Los tickets vencidos que pasadas las 24 horas no se renuevan se dan <b>de baja</b> automáticamente y no pueden volver a usarse.'),
            ('Evolución de un ticket en el tiempo', 'Se necesita mantener la evolución de los estados del ticket a lo largo del tiempo para analizar reglas como renovaciones y devoluciones.')],
    contexto=['El caso de uso del parcial es el 1, «Renovar ticket». Los procesos automáticos (inicio de vigencia, vencimientos, bajas, fin de pausa) también son casos de uso.',
              'Comprar ticket crea el ticket: es la transición inicial (/new()).',
              'Renovar vuelve a Vigente desde Próximo a vencer y desde Vencido (este, dentro de las 24 h).'],
    m=maquina({'PendienteDeVigencia': (230, 130), 'Vigente': (560, 130), 'ProximoAVencer': (880, 130), 'Vencido': (880, 340), 'Devuelto': (230, 340), 'Pausado': (560, 340), 'DeBaja': (880, 510)},
              [('PendienteDeVigencia', 'Vigente', 'Controlar inicio de vigencia\n[llegó la fecha de inicio]\n/iniciarVigencia()', (395, 82), None),
               ('Vigente', 'ProximoAVencer', 'Controlar vencimientos\n[faltan los días de aviso del tipo]\n/marcarProximoAVencer()', (720, 82), None),
               ('ProximoAVencer', 'Vencido', 'Controlar vencimientos\n[venció] /vencer()', (960, 236), ('dx', 28)),
               ('ProximoAVencer', 'Vigente', '1. Renovar ticket\n/renovar()', (720, 156), ('dy', 18)),
               ('Vencido', 'Vigente', '1. Renovar ticket\n[pasaron menos de 24 h]\n/renovar()', (690, 286), None),
               ('Vencido', 'DeBaja', 'Controlar bajas\n[pasaron 24 h sin renovar]\n/darDeBaja()', (990, 428), None),
               ('PendienteDeVigencia', 'Devuelto', 'Devolver ticket\n[no entró en vigor]\n/devolver()', (130, 236), None),
               ('Vigente', 'Pausado', 'Pausar ticket [tipo 15-Tage o\nMonatskarte, hasta 30 días]\n/pausar()', (440, 236), ('dx', -28)),
               ('Pausado', 'Vigente', 'Controlar fin de pausa\n/reanudar()', (640, 236), ('dx', 28)),
               ('Devuelto', 'F0', '', (0, 0), None), ('DeBaja', 'F1', '', (0, 0), None)],
              1120, 570, [(230, 30, 'PendienteDeVigencia', 'Comprar ticket /new()', (330, 40))], [(230, 450), (1050, 510)],
              alt={'PendienteDeVigencia': ['comprado', 'pendiente', 'ptevigencia', 'noenvigor'], 'Vigente': ['activo', 'envigor', 'renovado'],
                   'ProximoAVencer': ['porvencer', 'aVencer', 'proximoavencimiento'], 'Vencido': ['vencida'], 'Devuelto': ['devuelta', 'reintegrado'],
                   'Pausado': ['enpausa'], 'DeBaja': ['baja', 'dadodebaja', 'anulado']},
              por_e={'PendienteDeVigencia': 'Regla «Vigencia»: se compra para una fecha de inicio: hasta entonces no está vigente.',
                     'Vigente': 'Regla «Vigencia»: desde la fecha de inicio se puede usar.', 'ProximoAVencer': 'Regla «Tickets con vencimiento próximo»: se lo etiqueta como por vencer.',
                     'Vencido': 'Regla «Renovaciones»: un ticket vencido se puede renovar durante 24 horas.', 'Devuelto': 'Regla «Devolución»: se puede devolver si no entró en vigor.',
                     'Pausado': 'Regla «Pausa de tickets»: se pausa hasta 30 días.', 'DeBaja': 'Regla «Baja de tickets»: vencido y sin renovar en 24 h, se da de baja.'},
              por_t={0: 'Llega la fecha de inicio de vigencia (proceso automático).', 1: 'Faltan los días de aviso del tipo de ticket.', 2: 'Llega la fecha de fin de vigencia.',
                     3: 'Se puede renovar si está próximo a vencer.', 4: 'O vencido, dentro de las 24 horas.', 5: 'Pasaron 24 horas sin renovar: baja automática.',
                     6: 'Solo si no entró en vigor.', 7: 'Solo 15-Tage-Karte o Monatskarte, hasta 30 días.', 8: 'Pasada la pausa vuelve a estar vigente.'}))

# PlateUp 2023 · KitDeComida
CASOS['kit'] = dict(
    origen='1º parcial 2023', corto='PlateUp · Kit de comida', clase='KitDeComida', dominio='PlateUp, kits de comida',
    resumen='El kit se crea con el cobro, se prepara, se despacha, sale a distribución, se entrega, no se entrega, se dona o se cancela.',
    historial='No pide historial: alcanza con el estado actual. No cambia la máquina.',
    reglas=[('Creación del kit de comida', 'Un kit se registra cuando se registra el cobro del plan alimentario. En ese momento está <b>pre preparado</b> y se envía una notificación al área de empaquetado para que comience a prepararlo.'),
            ('Preparación del kit de comida', 'Entre los lunes y los viernes por la tarde, el área de empaquetado prepara los kits creados durante la semana. Una vez <b>preparados</b>, los <b>despachan</b> al área de logística para que se coloquen en los camiones.'),
            ('Entrega del kit de comida', 'Los viernes por la tarde salen los camiones y comienza el <b>circuito de distribución</b>. Un kit está <b>entregado</b> cuando llega a manos del cliente; al entregarse se crea uno nuevo asociado al mismo plan, siempre que este no esté pausado. El domicilio se visita hasta dos veces: si la primera vez el cliente no lo recibe, se registra como <b>no entregado</b> y se lo visita de nuevo; si la segunda vez lo recibe, se lo considera entregado.'),
            ('Cancelación de un plan y de kit', 'Un cliente puede cancelar uno o varios planes. Se verifica que el kit asociado no haya iniciado su circuito de distribución, es decir, que no haya llegado al área de despacho; si llegó, no se permite. Si no, se <b>cancela</b> el kit y se cancela el plan.'),
            ('Pausa de planes alimentarios', 'El caso de uso del parcial, «Pausar plan alimentario», busca y <b>cancela</b> los kits de comida actuales cancelables de los planes que se pausan.'),
            ('Donaciones de kits de comida', 'Luego del segundo intento de entrega no exitoso, el kit se <b>dona</b> a caridades para que no se desperdicie.')],
    contexto=['El kit nace con dos casos de uso: Registrar cobro de plan alimentario o Registrar entrega de kit (al entregarse uno se crea el siguiente).',
              'Se cancela con Pausar plan alimentario o Cancelar plan alimentario, solo si no llegó al despacho.',
              'Las dos visitas se registran con el mismo caso de uso: la condición dice cuál es.'],
    m=maquina({'PrePreparado': (200, 130), 'Preparado': (480, 130), 'Despachado': (760, 130), 'EnDistribucion': (1040, 130),
               'Cancelado': (340, 340), 'NoEntregado': (1040, 340), 'Entregado': (760, 340), 'Donado': (1040, 510)},
              [('PrePreparado', 'Preparado', 'Registrar preparación\nde kit /preparar()', (340, 96), None),
               ('Preparado', 'Despachado', 'Registrar despacho\na logística /despachar()', (620, 96), None),
               ('Despachado', 'EnDistribucion', 'Registrar salida\nde camiones /distribuir()', (900, 96), None),
               ('EnDistribucion', 'Entregado', 'Registrar entrega de kit\n[lo recibe el cliente]\n/entregar()', (850, 220), None),
               ('EnDistribucion', 'NoEntregado', 'Registrar entrega de kit\n[1ª visita: no lo recibe]\n/registrarNoEntrega()', (1160, 236), None),
               ('NoEntregado', 'Entregado', 'Registrar entrega de kit\n[2ª visita: lo recibe] /entregar()', (900, 372), None),
               ('NoEntregado', 'Donado', 'Registrar entrega de kit\n[2ª visita: no lo recibe]\n/donar()', (1160, 428), None),
               ('PrePreparado', 'Cancelado', 'Pausar plan alimentario o\nCancelar plan alimentario\n[no está por entregarse]\n/cancelar()', (170, 250), None),
               ('Preparado', 'Cancelado', 'Pausar plan alimentario o\nCancelar plan alimentario\n[no llegó al despacho]\n/cancelar()', (520, 250), None),
               ('Cancelado', 'F0', '', (0, 0), None), ('Entregado', 'F1', '', (0, 0), None), ('Donado', 'F2', '', (0, 0), None)],
              1260, 570, [(40, 130, 'PrePreparado', 'Registrar cobro de plan\nalimentario o Registrar\nentrega de kit /new()', (90, 70))], [(340, 450), (760, 450), (1180, 510)],
              alt={'PrePreparado': ['prepreparada', 'creado', 'pendientedepreparacion'], 'Despachado': ['enlogistica', 'enviadoalogistica'],
                   'EnDistribucion': ['endistribucion', 'encamino', 'encircuitodedistribucion', 'distribucion'], 'NoEntregado': ['primeravisitafallida', 'pendientedeentrega'],
                   'Donado': ['donada']},
              por_e={'PrePreparado': 'Regla «Creación del kit»: al registrarse el cobro está pre preparado.', 'Preparado': 'Regla «Preparación»: el área de empaquetado lo prepara.',
                     'Despachado': 'Regla «Preparación»: preparados, los despachan al área de logística.', 'EnDistribucion': 'Regla «Entrega»: los viernes salen los camiones (circuito de distribución).',
                     'Entregado': 'Regla «Entrega»: llega a manos del cliente.', 'NoEntregado': 'Regla «Entrega»: si la primera vez no lo recibe, se registra como no entregado.',
                     'Donado': 'Regla «Donaciones»: después del segundo intento fallido se dona.', 'Cancelado': 'Regla «Cancelación»: si no llegó al despacho, se cancela el kit.'},
              por_t={0: 'El área de empaquetado lo prepara.', 1: 'Preparado, se despacha a logística.', 2: 'Los viernes salen los camiones.',
                     3: 'Lo recibe el cliente en la primera visita.', 4: 'Primera visita sin éxito.', 5: 'En la segunda visita lo recibe.', 6: 'Segunda visita sin éxito: se dona.',
                     7: 'Se puede cancelar mientras no llegó al despacho.', 8: 'También preparado, si todavía no llegó al despacho.'}))

# NBA 2024 · Jugador
CASOS['jugador'] = dict(
    origen='1º parcial 18/05/2024', corto='Draft NBA · Jugador', clase='Jugador', dominio='Draft de la NBA',
    resumen='El jugador se postula, se aprueba o no, se retira o queda fuera, entra al draft, recibe ofertas y termina activo o libre.',
    historial='No pide historial: alcanza con el estado actual. No cambia la máquina.',
    reglas=[('Ingreso de un jugador a la lista del draft', 'La lista de elegibles se compone de los jugadores <b>postulados</b> antes de la fecha límite. Una vez postulado, el jugador queda <b>pendiente de aprobación</b> hasta que se lo evalúa. En la evaluación puede ser <b>aprobado</b>, y pasa a estar <b>pendiente de que se dé inicio al draft</b>, o <b>no aprobado</b>, y no se lo incluye en la lista.'),
            ('Jugadores fuera del draft', 'El jugador puede <b>retirarse</b> del draft siempre que este no haya empezado.'),
            ('Generación de las rondas', 'Una vez que se completa la lista (120 como máximo) no se evalúan más jugadores. Los que no fueron evaluados hasta la generación de las rondas pasan a estar <b>fuera del draft</b>.'),
            ('Comienzo del draft', 'Al iniciar el draft, todos los jugadores que no se retiraron pasan a estar <b>incluidos en el draft</b> y ya no pueden retirarse: los que estaban pendientes de draft pasan a estar oficialmente incluidos.'),
            ('Tiempo de evaluación de la oferta', 'Cuando a un equipo le toca su pick, elige a un jugador y le hace una <b>oferta</b>. Tiene 5 minutos (4 en la segunda ronda) para llegar a un acuerdo; si no, el jugador vuelve a estar <b>disponible</b> en el draft para el siguiente pick.'),
            ('Decisión del jugador ante la oferta', 'Si acepta, queda con el equipo y pasa a ser un jugador <b>activo</b> en la NBA. Si no acepta, regresa a estar <b>en draft</b>.'),
            ('Jugador no elegido en el draft', 'Si no fue seleccionado y terminaron las dos rondas, queda <b>libre</b> y no puede volver a participar en drafts de años posteriores.')],
    contexto=['El caso de uso del parcial es «Generar rondas de draft»: pasa a Fuera del draft a los que no fueron evaluados.',
              '«Vuelve a estar disponible» y «regresa a estar en draft» son el mismo estado: IncluidoEnDraft.',
              'De Ofertado a IncluidoEnDraft hay dos transiciones: por tiempo vencido y por rechazo del jugador.'],
    m=maquina({'NoAprobado': (90, 130), 'PendienteDeAprobacion': (330, 130), 'PendienteDeDraft': (640, 130), 'IncluidoEnDraft': (950, 130),
               'Libre': (1210, 130), 'FueraDelDraft': (330, 340), 'Retirado': (640, 340), 'Ofertado': (950, 340), 'Activo': (950, 510)},
              [('PendienteDeAprobacion', 'NoAprobado', 'Evaluar postulación\n[no aprobado]\n/desaprobar()', (210, 82), None),
               ('PendienteDeAprobacion', 'PendienteDeDraft', 'Evaluar postulación\nde jugador [aprobado]\n/aprobar()', (485, 82), None),
               ('PendienteDeDraft', 'IncluidoEnDraft', 'Iniciar draft\n/incluirEnDraft()', (795, 98), None),
               ('IncluidoEnDraft', 'Libre', 'Finalizar draft\n[no fue elegido en\nninguna ronda] /liberar()', (1080, 82), None),
               ('PendienteDeAprobacion', 'FueraDelDraft', 'Generar rondas de draft\n[no fue evaluado]\n/quedarFueraDelDraft()', (230, 236), None),
               ('PendienteDeAprobacion', 'Retirado', 'Retirar jugador del draft\n[el draft no empezó]\n/retirar()', (470, 268), None),
               ('PendienteDeDraft', 'Retirado', 'Retirar jugador\ndel draft\n/retirar()', (708, 236), None),
               ('IncluidoEnDraft', 'Ofertado', 'Registrar pick\n/ofertar()', (868, 236), ('dx', -28)),
               ('Ofertado', 'IncluidoEnDraft', 'Controlar tiempo de oferta\n[venció sin acuerdo]\n/disponibilizar()', (1080, 196), ('dx', 0)),
               ('Ofertado', 'IncluidoEnDraft', 'Registrar decisión del jugador\n[no acepta la oferta]\n/rechazarOferta()', (1080, 268), ('dx', 28)),
               ('Ofertado', 'Activo', 'Registrar decisión del jugador\n[acepta la oferta] /activar()', (1090, 428), None),
               ('NoAprobado', 'F0', '', (0, 0), None), ('FueraDelDraft', 'F1', '', (0, 0), None), ('Retirado', 'F2', '', (0, 0), None),
               ('Activo', 'F3', '', (0, 0), None), ('Libre', 'F4', '', (0, 0), None)],
              1300, 570, [(330, 30, 'PendienteDeAprobacion', 'Postular jugador al draft /new()', (470, 40))],
              [(90, 240), (330, 440), (640, 440), (1110, 510), (1210, 240)],
              alt={'NoAprobado': ['desaprobado', 'rechazado'], 'PendienteDeAprobacion': ['postulado', 'pteaprobacion', 'pendiente'],
                   'PendienteDeDraft': ['aprobado', 'ptedraft', 'pendientedeiniciodedraft', 'pendientedeinicio'], 'IncluidoEnDraft': ['endraft', 'disponible', 'disponibleendraft', 'incluido'],
                   'Libre': ['noelegido', 'liberado'], 'FueraDelDraft': ['excluido', 'noevaluado'], 'Retirado': ['retiradodeldraft'],
                   'Ofertado': ['conoferta', 'elegido', 'seleccionado'], 'Activo': ['activoennba', 'contratado']},
              por_e={'PendienteDeAprobacion': 'Regla «Ingreso a la lista»: una vez postulado queda pendiente de aprobación.',
                     'NoAprobado': 'Regla «Ingreso a la lista»: en la evaluación puede no ser aprobado.',
                     'PendienteDeDraft': 'Regla «Ingreso a la lista»: aprobado, queda pendiente de que empiece el draft.',
                     'Retirado': 'Regla «Jugadores fuera del draft»: se puede retirar si el draft no empezó.',
                     'FueraDelDraft': 'Regla «Generación de las rondas»: los no evaluados quedan fuera del draft.',
                     'IncluidoEnDraft': 'Regla «Comienzo del draft»: al iniciar, pasan a incluidos en el draft.',
                     'Ofertado': 'Regla «Tiempo de evaluación de la oferta»: el equipo le hace una oferta.',
                     'Activo': 'Regla «Decisión del jugador»: si acepta, pasa a ser activo.', 'Libre': 'Regla «Jugador no elegido»: terminadas las rondas sin elegirlo, queda libre.'},
              por_t={0: 'La evaluación no lo aprueba.', 1: 'La evaluación lo aprueba: queda esperando el inicio del draft.', 2: 'Al iniciar el draft pasan a incluidos.',
                     3: 'Terminaron las dos rondas sin elegirlo.', 4: 'Al generar las rondas, los no evaluados quedan fuera.', 5: 'Se puede retirar antes de que empiece el draft…',
                     6: '…también estando aprobado (pendiente de draft).', 7: 'Un equipo lo elige en su pick.', 8: 'Venció el tiempo sin acuerdo: vuelve a estar disponible.',
                     9: 'El jugador no acepta: regresa al draft.', 10: 'El jugador acepta la oferta.'}))

# Cajas de seguridad 2025 · CajaDeSeguridad
CASOS['caja'] = dict(
    origen='1º parcial 17/05/2025', corto='Cajas de seguridad · Caja', clase='CajaDeSeguridad', dominio='Cajas de seguridad robotizadas',
    resumen='La más grande: la caja se asigna a un contrato y al cliente, se fuerza, se inactiva y se vacía, se bloquea y se embarga, se daña, se repara o se da de baja.',
    historial='La consigna de 2025: «especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control». La caja no pide historial.',
    reglas=[('3. Creación del contrato', 'Se confecciona un contrato por cada caja que un cliente quiere contratar. Al crearse, la caja pasa a <b>Asignada a Contrato</b>.'),
            ('6. Vigencia del contrato', 'Un contrato solo puede estar vigente si fue firmado. Entra en vigencia cuando se cumple su fecha de inicio, y en ese momento la caja pasa a <b>Asignada al Cliente</b>.'),
            ('8. Acceso forzado a una caja', 'A una caja con contrato vigente se puede acceder por la fuerza por fallecimiento del titular, orden judicial o catástrofe natural (caso de uso 30, Registrar solicitud de acceso forzado: pasa cada caja a «ConAccesoForzado»). Cuando termina el procedimiento, la caja queda <b>disponible</b> para alquilarse y el contrato se da de baja.'),
            ('9. Renovación / vencimiento', 'Si no se renueva, a las 0 h del día siguiente al vencimiento el contrato queda finalizado automáticamente.'),
            ('10. Vaciamiento', 'Al menos un titular firma una declaración de vaciamiento (retiró todo). Al finalizar un contrato la caja pasa a <b>Inactiva</b>; cuando el cliente presenta la declaración, estando inactiva, pasa a <b>Vacía</b>.'),
            ('11. Cobros y deudas', 'Al cumplirse un mes del vencimiento de la cuota sin pago se avisa al cliente: el contrato pasa a con deuda y la caja queda <b>bloqueada</b>. Si regulariza, el contrato vuelve a vigente y la caja se puede usar. Si pasan 3 meses sin regularizar, la empresa puede <b>embargar</b> la caja y cobrar con lo que contiene. Cuando la deuda queda saldada, el contrato se da de baja y la caja vuelve a estar <b>disponible</b>.'),
            ('12. Cancelación del contrato', 'Con el contrato vigente, la mitad del período cumplida, la declaración de vaciamiento y las solicitudes de todos los titulares, se cancela el contrato y la caja queda disponible.'),
            ('13. Daño en una caja', 'Si una caja se daña pasa a <b>No Disponible</b> y va a reparación. Si se repara vuelve a <b>Disponible</b>; si no, queda <b>de baja</b> y se reemplaza.')],
    contexto=['La caja nace disponible (Registrar caja /new()).',
              'Solo el caso de uso 30 tiene número en el enunciado; los otros van con su nombre.',
              'Habilitar la caja para alquilarla es lo que la lleva de Vacía a Disponible.'],
    m=maquina({'Disponible': (170, 280), 'AsignadaAContrato': (430, 110), 'AsignadaAlCliente': (720, 280), 'ConAccesoForzado': (445, 280),
               'Inactiva': (960, 280), 'Vacía': (960, 110), 'Bloqueada': (720, 460), 'Embargada': (445, 460), 'NoDisponible': (150, 460), 'DeBaja': (150, 570)},
              [('Disponible', 'AsignadaAContrato', 'Registrar contrato\n/asignarAContrato()', (236, 176), None),
               ('AsignadaAContrato', 'AsignadaAlCliente', 'Controlar inicio de vigencia\n[se cumple el inicio del\ncontrato firmado] /asignarAlCliente()', (690, 156), None),
               ('AsignadaAlCliente', 'ConAccesoForzado', '30. Registrar solicitud de\nacceso forzado\n/registrarAccesoForzado()', (583, 238), None),
               ('ConAccesoForzado', 'Disponible', 'Registrar fin del\nprocedimiento legal\n/finalizarAccesoForzado()', (300, 238), None),
               ('AsignadaAlCliente', 'Inactiva', 'Controlar vencimiento\nde contratos o Registrar\ncancelación /inactivar()', (845, 238), None),
               ('Inactiva', 'Vacía', 'Registrar\ndeclaración de\nvaciamiento\n/vaciar()', (1060, 180), None),
               ('Vacía', 'Disponible', 'Habilitar caja para alquiler /disponibilizar()', (565, 28), [(960, 40), (170, 40)]),
               ('AsignadaAlCliente', 'Bloqueada', 'Controlar pagos de contratos\n[pasó un mes del vencimiento\nsin pagar] /bloquear()', (590, 372), ('dx', -22)),
               ('Bloqueada', 'AsignadaAlCliente', 'Registrar pago de deuda\n[el cliente regulariza]\n/desbloquear()', (840, 372), ('dx', 22)),
               ('Bloqueada', 'Embargada', 'Controlar pagos de contratos\n[3 meses sin regularizar] /embargar()', (583, 500), None),
               ('Embargada', 'Disponible', 'Registrar pago de deuda\n[se saldó la deuda]\n/disponibilizar()', (395, 352), None),
               ('Disponible', 'NoDisponible', 'Registrar\ndaño de caja\n/registrarDaño()', (58, 362), ('dx', -22)),
               ('NoDisponible', 'Disponible', 'Registrar\nreparación [se\nreparó] /reparar()', (240, 362), ('dx', 22)),
               ('NoDisponible', 'DeBaja', 'Registrar reparación\n[no se pudo reparar]\n/darDeBaja()', (64, 510), None),
               ('DeBaja', 'F0', '', (0, 0), None)],
              1120, 610, [(40, 280, 'Disponible', 'Registrar caja\n/new()', (66, 254))], [(300, 570)],
              alt={'AsignadaAContrato': ['asignadacontrato', 'asignada'], 'AsignadaAlCliente': ['asignadacliente', 'enuso', 'alquilada', 'ocupada'],
                   'ConAccesoForzado': ['accesoforzado', 'forzada'], 'Vacía': ['vaciada'], 'NoDisponible': ['danada', 'enreparacion'], 'DeBaja': ['baja', 'dadadebaja']},
              por_e={'Disponible': 'Se registra disponible y vuelve a estarlo con el fin del acceso forzado, la deuda saldada, la habilitación o la reparación.',
                     'AsignadaAContrato': 'Regla 3: al crearse el contrato.', 'AsignadaAlCliente': 'Regla 6: cuando el contrato entra en vigencia.',
                     'ConAccesoForzado': 'Regla 8 y caso de uso 30.', 'Inactiva': 'Regla 10: al finalizar el contrato.', 'Vacía': 'Regla 10: con la declaración de vaciamiento.',
                     'Bloqueada': 'Regla 11: un mes sin pagar.', 'Embargada': 'Regla 11: tres meses sin regularizar.', 'NoDisponible': 'Regla 13: si se daña.',
                     'DeBaja': 'Regla 13: si no se puede reparar.'},
              por_t={0: 'Se crea el contrato para esa caja.', 1: 'El contrato firmado entra en vigencia.', 2: 'Caso de uso 30: acceso forzado.',
                     3: 'Termina el procedimiento legal: queda disponible.', 4: 'El contrato vence sin renovar o se cancela.', 5: 'El cliente presenta la declaración de vaciamiento.',
                     6: 'Vacía, se la vuelve a ofrecer.', 7: 'Un mes del vencimiento de la cuota sin pago.', 8: 'El cliente regulariza la deuda.', 9: 'Tres meses sin regularizar.',
                     10: 'Saldada la deuda, la caja vuelve a estar disponible.', 11: 'La caja se daña.', 12: 'Se reparó.', 13: 'No se pudo reparar.'}))

ORDEN = ['cuota', 'prestamo', 'ticket', 'kit', 'jugador', 'caja']
for k, c in CASOS.items():
    c['cus'] = casos_de_uso(c['m'])

# ───────────────────────── Las partes de cada caso ─────────────────────────
PARTES = [('estados', 'Los estados'), ('transiciones', 'Las transiciones'), ('completa', 'La máquina completa')]


def ejercicios():
    out = []
    for k in ORDEN:
        c = CASOS[k]
        m = c['m']
        est = [n for n in m['nodos'] if n['t'] == 'e']
        fin = [t['d'] for t in m['trans'] if t['h'].startswith('_f')]
        ini = next(t['h'] for t in m['trans'] if t['d'].startswith('_i'))
        nombre = lambda i: next(n['n'] for n in est if n['id'] == i)
        tr = [t for t in m['trans'] if t.get('ok')]
        out.append(dict(id=k + '-e', caso=k, parte='estados', titulo='Los estados',
                        consigna=f'Leé las reglas de negocio y poné los <b>{len(est)} estados</b> de la clase <i>{c["clase"]}</i>, el <b>estado inicial</b> (con su flecha al primero) y los <b>estados finales</b> (con la flecha desde los estados de los que ya no se sale). Todavía sin las demás transiciones.',
                        pistas=['Los estados son las palabras en negrita de las reglas: «queda <b>al día</b>» → AlDía. Sin espacios, en sustantivo o participio.',
                                f'El primero es el que tiene cuando se crea: <b>{nombre(ini)}</b>.',
                                'Los finales son de los que no se sale más: ' + ', '.join(f'<b>{nombre(f)}</b>' for f in fin) + '.']))
        out.append(dict(id=k + '-t', caso=k, parte='transiciones', titulo='Las transiciones',
                        consigna=f'Los estados ya están puestos. Uní los estados con las <b>{len([t for t in tr if not t.get("opc")])} transiciones</b> que salen de las reglas, cada una con su evento como lo escribe la cátedra: <i>caso de uso [condición] /método()</i>.',
                        pistas=['Recorré las reglas en orden: cada «pasa a», «queda», «vuelve a» es una transición. Arrastrá desde el puntito del borde de un estado hasta el otro.',
                                'El evento es el caso de uso donde pasa el cambio (los procesos automáticos también son casos de uso). Abajo del lienzo tenés los del dominio para tocar y pegar.',
                                'Si desde un estado el mismo caso de uso lleva a dos estados distintos, cada flecha lleva su condición entre corchetes.']))
        out.append(dict(id=k + '-c', caso=k, parte='completa', titulo='La máquina completa',
                        consigna=f'Como en el parcial: la máquina de estados de la clase <i>{c["clase"]}</i> completa, especificando en las transiciones los métodos y, cuando corresponda, las condiciones de control.',
                        pistas=['Primero los estados (las palabras en negrita), el inicial y los finales; después las transiciones regla por regla.',
                                'Cada transición: caso de uso [condición] /método(). La condición, solo si hace falta para distinguir.',
                                'Revisá los procesos automáticos («todos los días…», «a las 0 h…», «pasado un mes…»): también cambian el estado.']))
    return out


EJERCICIOS = ejercicios()


# ───────────────────────── Lo básico ─────────────────────────
def mini(nodos, trans, W, H):
    """Un dibujo chico para lo básico: nodos [(id, t, n, x, y)] y transiciones [(d, h, ev, lx, ly, extra)]."""
    ns = [dict(id=i, t=t, n=n, x=x, y=y) for i, t, n, x, y in nodos]
    ts = []
    for d, h, ev, lx, ly, *extra in trans:
        tr = dict(d=d, h=h, ev=ev)
        if ev: tr.update(lx=lx, ly=ly)
        if extra: tr.update(extra[0])
        ts.append(tr)
    return dict(W=W, H=H, nodos=ns, trans=ts)


BASICO = [
    dict(id='clase', titulo='La máquina es de una clase', cuando='Siempre: la consigna nombra la clase («la máquina de estados de la clase Cuota»).',
         m=mini([('i', 'i', '', 20, 40), ('p', 'e', 'Pendiente', 120, 40), ('g', 'e', 'Pagado', 300, 40), ('a', 'e', 'Anulado', 120, 115), ('f', 'f', '', 390, 40)],
                [('i', 'p', '/new()', 48, 30), ('p', 'g', '/pagar()', 210, 30), ('p', 'a', '/anular()', 160, 82), ('g', 'f', '', 0, 0)], 410, 145),
         notas=['Muestra los estados por los que pasa <b>un objeto</b> de esa clase a lo largo de su vida, y qué lo hace cambiar.',
                'Lo que le pasa a otra clase no va: si al pagar la última cuota el préstamo se finaliza, eso va en la máquina de Préstamo, no en la de Cuota.'],
         fijo=['una sola clase por máquina, con un estado inicial y al menos un final.', 'la clase, sus estados y los casos de uso del dominio.']),
    dict(id='estado', titulo='El estado', cuando='Las reglas lo nombran: «queda <b>al día</b>», «pasa a <b>vencida</b>», «se considera <b>finalizado</b>».',
         m=mini([('a', 'e', 'Programada', 90, 30), ('b', 'e', 'AlDía', 250, 30), ('c', 'e', 'PendienteDeAcreditacion', 170, 82)], [], 340, 110),
         notas=['Rectángulo con las esquinas redondeadas y el nombre adentro.', 'El nombre va sin espacios, en sustantivo o participio, con cada palabra en mayúscula: <i>AlDía</i>, <i>EnMora</i>, <i>PendienteDeAcreditacion</i>.',
                'Salen de las palabras en negrita de las reglas de negocio. Dos frases distintas pueden ser el mismo estado («vuelve a estar disponible en el draft» = IncluidoEnDraft).'],
         fijo=['la forma (rectángulo redondeado) y cómo se escribe el nombre.', 'cuántos son y cómo se llaman: salen del enunciado.']),
    dict(id='inicial', titulo='El estado inicial', cuando='Cuando se crea el objeto: «al solicitarlo, el préstamo se considera <b>creado</b>».',
         m=mini([('i', 'i', '', 25, 52), ('c', 'e', 'Creado', 300, 52)], [('i', 'c', '1. Solicitar préstamo /new()', 140, 28)], 370, 80),
         notas=['Un círculo negro con una flecha al primer estado.', 'La flecha lleva el caso de uso que crea el objeto y <b>/new()</b>.'],
         fijo=['círculo negro, una sola flecha y el método new().', 'el caso de uso que lo crea y a qué estado llega.']),
    dict(id='final', titulo='El estado final', cuando='Los estados de los que ya no se sale: Finalizado, Rechazado, DeBaja, Anulada…',
         m=mini([('a', 'e', 'Finalizado', 90, 30), ('f', 'f', '', 260, 30), ('b', 'e', 'Rechazado', 90, 90), ('g', 'f', '', 260, 90)],
                [('a', 'f', '', 0, 0), ('b', 'g', '', 0, 0)], 300, 120),
         notas=['Un círculo con un punto negro adentro (como un blanco de tiro). Puede haber uno por cada estado final o uno solo al que lleguen varios.',
                'La flecha al final no lleva texto.', 'Un estado del que todavía se puede salir no va al final (Vencida puede pasar a Pagada).'],
         fijo=['el dibujo del final y la flecha sin texto.', 'cuáles son los estados finales.']),
    dict(id='transicion', titulo='La transición', cuando='Cada «pasa a», «queda», «vuelve a» de las reglas.',
         m=mini([('a', 'e', 'Programada', 70, 52), ('b', 'e', 'Pagada', 330, 52)], [('a', 'b', '3. Registrar pago de cuota /pagar()', 200, 26)], 400, 80),
         notas=['Una flecha del estado de antes al de después, con el texto <b>evento [condición] /acción</b>.',
                'Como la escribe la cátedra: <i>N. Caso de uso que la dispara [condición] /método()</i>. El evento es el caso de uso donde pasa el cambio (con su número, si el enunciado lo da).',
                'El método es el que recibe el objeto: el mismo mensaje que le llega en la secuencia de ese caso de uso, y tiene que estar en la clase.'],
         fijo=['la flecha con su evento y su método.', 'el caso de uso, la condición y el nombre del método.']),
    dict(id='guarda', titulo='La condición (guarda)', cuando='El mismo caso de uso lleva a dos estados según algo: «si es positivo… si no…».',
         m=mini([('a', 'e', 'Creado', 55, 78), ('b', 'e', 'AlDía', 345, 30), ('c', 'e', 'Rechazado', 345, 128)],
                [('a', 'b', '2. Evaluar solicitud [positiva] /acreditar()', 190, 12), ('a', 'c', '2. Evaluar solicitud [negativa] /rechazar()', 190, 128)], 410, 165),
         notas=['Va entre corchetes, entre el evento y el método: <i>[evaluación positiva]</i>.', 'Solo cuando hace falta para distinguir: si el evento siempre lleva al mismo estado, no hace falta.',
                'Las condiciones de dos flechas que salen del mismo estado con el mismo evento se tienen que excluir.'],
         fijo=['los corchetes y que las dos condiciones no se pisen.', 'qué se pregunta (días, montos, si aceptó…).']),
    dict(id='auto', titulo='La autotransición', cuando='El evento pasa pero el estado no cambia, y importa: pagar una cuota que no es la última.',
         m=mini([('a', 'e', 'AlDía', 200, 100)], [('a', 'a', '3. Registrar pago [no es la última] /actualizarSaldo()', 200, 14)], 400, 125),
         notas=['Una flecha que sale y vuelve al mismo estado (un lazo).', 'La cátedra la pone cuando el caso de uso hace algo con el objeto aunque no cambie de estado.'],
         fijo=['sale y vuelve al mismo estado.', 'si hace falta o no: depende de si el enunciado lo menciona.']),
    dict(id='automatico', titulo='Los procesos automáticos', cuando='«Todos los días a la medianoche…», «a las 0 h del día siguiente…», «pasado un mes…».',
         m=mini([('a', 'e', 'Programada', 70, 58), ('b', 'e', 'Vencida', 345, 58)], [('a', 'b', '4. Validar vencimiento [fecha actual > vencimiento] /vencer()', 205, 14)], 410, 80),
         notas=['Un proceso que corre solo también es un caso de uso, y es el evento de la transición: <i>Validar vencimiento</i>, <i>Controlar pagos</i>, <i>Controlar inicio de vigencia</i>.',
                'La condición suele ser una comparación de fechas o de plazos.'],
         fijo=['es un caso de uso más, con su condición de tiempo.', 'el nombre del proceso y el plazo.']),
    dict(id='idayvuelta', titulo='Ida y vuelta', cuando='Un estado al que se entra y del que se sale volviendo al de antes: mora y regularización, pausa y fin de pausa.',
         m=mini([('a', 'e', 'AlDía', 60, 62), ('b', 'e', 'EnMora', 340, 62)],
                [('a', 'b', '4. Validar vencimiento /marcarEnMora()', 200, 22, dict(off=['dy', -9])), ('b', 'a', '3. Registrar pago [era la única] /regularizar()', 200, 92, dict(off=['dy', 9]))], 400, 130),
         notas=['Son dos transiciones, una para cada lado, cada una con su evento.', 'También puede haber dos flechas para el mismo lado con eventos distintos (Ofertado → IncluidoEnDraft por tiempo vencido o por rechazo).'],
         fijo=['una flecha por cada cambio, con su propio evento.', 'cuántas hay y por qué.']),
    dict(id='historial', titulo='Con historial o sin historial', cuando='«Un registro de las distintas situaciones» o «fecha, hora y responsable de cada cambio».',
         m=mini([('a', 'e', 'EnMora', 70, 40), ('b', 'e', 'AlDía', 300, 40)], [('a', 'b', '/regularizar()', 185, 30)], 370, 75),
         notas=['La máquina se dibuja igual. El historial cambia la vista de clases: con historial va CambioEstado; sin historial, una asociación directa a Estado.',
                'En la secuencia, con historial el objeto cierra su CambioEstado actual y crea uno nuevo.'],
         fijo=['la máquina no cambia.', 'la vista de clases y la secuencia.']),
]

REGLAS = ['Es la máquina de <b>una clase</b>: los estados por los que pasa un objeto de esa clase y qué lo hace cambiar.',
          'Los estados salen de las reglas de negocio (las palabras en negrita), sin espacios: <i>AlDía</i>, <i>EnMora</i>, <i>PendienteDeAcreditacion</i>.',
          'Un estado <b>inicial</b> (círculo negro) con /new() hacia el primer estado, y <b>finales</b> para los estados de los que ya no se sale.',
          'Cada transición, como la cátedra: <i>N. Caso de uso que la dispara [condición] /método()</i>. Por ejemplo, <i>3. Registrar pago de cuota de un préstamo [es la última cuota] /pagar()</i>.',
          'La condición va entre corchetes y solo si hace falta para distinguir.',
          'El método tiene que estar en la clase y ser el mismo mensaje que recibe el objeto en la secuencia.',
          'Los procesos automáticos («todos los días a la medianoche…») también son casos de uso.',
          'Autotransiciones cuando el evento no cambia el estado pero importa (pagar una cuota que no es la última).']
