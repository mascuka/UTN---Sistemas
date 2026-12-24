import random


class Error:
    def __init__(self, codigo, sistema, mensaje, hora, segundos):
        self.codigo = codigo        # entre 1000 y 5000
        self.sistema = sistema      # número del sistema que falló
        self.mensaje = mensaje
        self.hora = hora            # rango horario: 0 a 23
        self.segundos = segundos    # tiempo fuera de línea


def to_string(e):
    return ('Código: {:<5} | Sistema: {:<3} | Hora: {:>2} | Fuera de línea: {:>5} s | {}'
            .format(e.codigo, e.sistema, e.hora, e.segundos, e.mensaje))


MENSAJES = ('Timeout', 'Memoria insuficiente', 'Disco lleno', 'Acceso denegado', 'Servicio caído')


def generar_error():
    codigo = random.randint(1000, 5000)
    sistema = random.randint(1, 10)
    mensaje = random.choice(MENSAJES)
    hora = random.randint(0, 23)
    segundos = random.randint(1, 3600)
    return Error(codigo, sistema, mensaje, hora, segundos)


def cargar(v, n):
    for i in range(n):
        v.append(generar_error())


def ordenar_por_codigo(v):
    # selección directa, de menor a mayor por código
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].codigo > v[j].codigo:
                v[i], v[j] = v[j], v[i]


def contar_por_hora(v):
    conteo = 24 * [0]
    for e in v:
        conteo[e.hora] += 1
    return conteo


def hora_mayor(conteo):
    may = 0
    for h in range(1, 24):
        if conteo[h] > conteo[may]:
            may = h
    return may


def buscar(v, num, des):
    for e in v:
        if e.sistema == num and e.mensaje == des:
            return e
    return None
