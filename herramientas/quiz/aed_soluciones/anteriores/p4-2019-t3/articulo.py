import os
import pickle
import random


class Articulo:
    def __init__(self, identificacion, nombre, precio, pais, tipo):
        self.identificacion = identificacion
        self.nombre = nombre
        self.precio = precio
        self.pais = pais        # país de origen: 0 a 19 (0: Argentina, 1: Brasil, ...)
        self.tipo = tipo        # tipo de artículo: 0 a 29 (0: remera, 1: pelota, ...)


def to_string(a):
    return ('Id: {:>5} | {:<10} | Precio: ${:>9.2f} | País: {:>2} | Tipo: {:>2}'
            .format(a.identificacion, a.nombre, a.precio, a.pais, a.tipo))


NOMBRES = ('Remera', 'Pelota', 'Botines', 'Raqueta', 'Short', 'Medias')


def generar():
    identificacion = random.randint(1, 99999)
    nombre = random.choice(NOMBRES)
    precio = round(random.uniform(500, 50000), 2)
    pais = random.randint(0, 19)
    tipo = random.randint(0, 29)
    return Articulo(identificacion, nombre, precio, pais, tipo)


def add_in_order(v, art):
    # inserción ordenada por identificación, con búsqueda binaria del lugar
    izq, der = 0, len(v) - 1
    pos = len(v)
    while izq <= der:
        c = (izq + der) // 2
        if v[c].identificacion == art.identificacion:
            pos = c
            break
        if art.identificacion < v[c].identificacion:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [art]


def cargar(v, n):
    for i in range(n):
        add_in_order(v, generar())


def promedio_precios(v):
    suma = 0
    for art in v:
        suma += art.precio
    return suma / len(v)


def crear_archivo(v, fd):
    prom = promedio_precios(v)
    m = open(fd, 'wb')
    cant = 0
    for art in v:
        if art.precio > prom:
            pickle.dump(art, m)
            cant += 1
    m.close()
    return prom, cant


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
    for art in v:
        if art.nombre == nom:
            return art
    return None


def contar(v):
    # 20 países x 30 tipos
    mc = [[0] * 30 for f in range(20)]
    for art in v:
        mc[art.pais][art.tipo] += 1
    return mc
