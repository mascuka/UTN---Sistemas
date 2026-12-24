import os
import pickle
import random

TAMANIOS = ('Subcompacto', 'Compacto', 'Mediano', 'Grande')           # 1 a 4
MOTORES = ('Nafta', 'Gasoil', 'GNC', 'Eléctrico', 'Hidrógeno')        # 0 a 4


class Vehiculo:
    def __init__(self, identificador, tamanio, motor, costo):
        self.identificador = identificador
        self.tamanio = tamanio
        self.motor = motor
        self.costo = costo          # costo de alquiler por día


def to_string(ve):
    return ('Id: {:>4} | {:<11} | {:<9} | ${:>8.2f} por día'
            .format(ve.identificador, TAMANIOS[ve.tamanio - 1], MOTORES[ve.motor], ve.costo))


def generar():
    identificador = random.randint(1, 9999)
    tamanio = random.randint(1, 4)
    motor = random.randint(0, 4)
    costo = round(random.uniform(8000, 60000), 2)
    return Vehiculo(identificador, tamanio, motor, costo)


def add_in_order(v, ve):
    # inserción ordenada por identificador, con búsqueda binaria del lugar
    izq, der = 0, len(v) - 1
    pos = len(v)
    while izq <= der:
        c = (izq + der) // 2
        if v[c].identificador == ve.identificador:
            pos = c
            break
        if ve.identificador < v[c].identificador:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [ve]


def cargar(v, n):
    for i in range(n):
        add_in_order(v, generar())


def buscar(v, ident):
    # el arreglo está ordenado: búsqueda binaria
    izq, der = 0, len(v) - 1
    while izq <= der:
        c = (izq + der) // 2
        if v[c].identificador == ident:
            return v[c]
        if ident < v[c].identificador:
            der = c - 1
        else:
            izq = c + 1
    return None


def crear_archivo(v, fd):
    m = open(fd, 'wb')
    cant = 0
    for ve in v:
        if ve.tamanio in (3, 4):        # medianos o grandes
            pickle.dump(ve, m)
            cant += 1
    m.close()
    return cant


def mostrar_archivo(fd):
    # muestra todo y devuelve el promedio del costo de los eléctricos (0 si no hay)
    suma, cant = 0, 0
    tam = os.path.getsize(fd)
    m = open(fd, 'rb')
    while m.tell() < tam:
        ve = pickle.load(m)
        print(to_string(ve))
        if ve.motor == 3:
            suma += ve.costo
            cant += 1
    m.close()
    if cant == 0:
        return 0
    return suma / cant
