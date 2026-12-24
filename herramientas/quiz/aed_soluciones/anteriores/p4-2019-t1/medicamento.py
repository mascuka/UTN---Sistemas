import os
import pickle
import random


class Medicamento:
    def __init__(self, identificacion, nombre, precio, tipo, presentacion):
        self.identificacion = identificacion
        self.nombre = nombre
        self.precio = precio
        self.tipo = tipo                    # 0 a 24 (0: oncológico, 1: pediátrico, ...)
        self.presentacion = presentacion    # 0 a 9 (0: cápsulas, 1: inyectable, ...)


def to_string(m):
    return ('Id: {:>5} | {:<12} | Precio: ${:>9.2f} | Tipo: {:>2} | Presentación: {}'
            .format(m.identificacion, m.nombre, m.precio, m.tipo, m.presentacion))


NOMBRES = ('Ibuprofeno', 'Amoxicilina', 'Paracetamol', 'Omeprazol', 'Loratadina', 'Diclofenac')


def generar():
    identificacion = random.randint(1, 99999)
    nombre = random.choice(NOMBRES)
    precio = round(random.uniform(100, 20000), 2)
    tipo = random.randint(0, 24)
    presentacion = random.randint(0, 9)
    return Medicamento(identificacion, nombre, precio, tipo, presentacion)


def add_in_order(v, med):
    # inserción ordenada por identificación, con búsqueda binaria del lugar
    izq, der = 0, len(v) - 1
    pos = len(v)
    while izq <= der:
        c = (izq + der) // 2
        if v[c].identificacion == med.identificacion:
            pos = c
            break
        if med.identificacion < v[c].identificacion:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [med]


def cargar(v, n):
    for i in range(n):
        add_in_order(v, generar())


def crear_archivo(v, fd, x):
    m = open(fd, 'wb')
    cant = 0
    for med in v:
        if med.tipo in (0, 1) and med.precio < x:
            pickle.dump(med, m)
            cant += 1
    m.close()
    return cant


def mostrar_archivo(fd):
    if not os.path.exists(fd):
        print('El archivo', fd, 'no existe. Créelo con la opción 3.')
        return
    tam = os.path.getsize(fd)
    m = open(fd, 'rb')
    while m.tell() < tam:
        print(to_string(pickle.load(m)))
    m.close()


def buscar_nombre(v, nom):
    for med in v:
        if med.nombre == nom:
            return med
    return None


def contar(v):
    # 25 tipos x 10 presentaciones
    mc = [[0] * 10 for f in range(25)]
    for med in v:
        mc[med.tipo][med.presentacion] += 1
    return mc
