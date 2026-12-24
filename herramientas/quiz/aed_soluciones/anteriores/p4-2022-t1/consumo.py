import os
import pickle
import random

TIPOS = ('SMS', 'Llamada', 'Uso de datos')     # tipo 1, 2 y 3


class Consumo:
    def __init__(self, telefono, hora, tipo, monto):
        self.telefono = telefono    # cadena
        self.hora = hora            # 0 a 23
        self.tipo = tipo            # 1: SMS, 2: llamada, 3: datos
        self.monto = monto


def to_string(c):
    return ('Teléfono: {:<11} | Hora: {:>2} | {:<12} | Monto: ${:>8.2f}'
            .format(c.telefono, c.hora, TIPOS[c.tipo - 1], c.monto))


def generar():
    telefono = '351' + str(random.randint(1000000, 1000020))    # pocos números: así hay repetidos
    hora = random.randint(0, 23)
    tipo = random.randint(1, 3)
    monto = round(random.uniform(5, 500), 2)
    return Consumo(telefono, hora, tipo, monto)


def add_in_order(v, con):
    # inserción ordenada por teléfono, con búsqueda binaria del lugar
    izq, der = 0, len(v) - 1
    pos = len(v)
    while izq <= der:
        c = (izq + der) // 2
        if v[c].telefono == con.telefono:
            pos = c
            break
        if con.telefono < v[c].telefono:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [con]


def cargar(v, n):
    for i in range(n):
        add_in_order(v, generar())


def acumular(v):
    # 24 horas x 3 tipos de consumo
    ma = [[0] * 3 for f in range(24)]
    for c in v:
        ma[c.hora][c.tipo - 1] += c.monto
    return ma


def crear_archivo(v, fd, t):
    m = open(fd, 'wb')
    cant = 0
    for c in v:
        if c.telefono == t and c.tipo in (1, 2):
            pickle.dump(c, m)
            cant += 1
    m.close()
    return cant


def mostrar_archivo(fd):
    cant = 0
    tam = os.path.getsize(fd)
    m = open(fd, 'rb')
    while m.tell() < tam:
        print(to_string(pickle.load(m)))
        cant += 1
    m.close()
    return cant
