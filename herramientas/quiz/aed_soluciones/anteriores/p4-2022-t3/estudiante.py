import os
import pickle
import random


class Estudiante:
    def __init__(self, legajo, nombre, curso, aula, cuestionarios):
        self.legajo = legajo
        self.nombre = nombre
        self.curso = curso                  # 1 a 17
        self.aula = aula                    # 540 a 555
        self.cuestionarios = cuestionarios  # aprobados hasta ahora


def to_string(e):
    return ('Legajo: {:>6} | {:<8} | Curso: 1K{:<2} | Aula: {} | Cuestionarios: {:>2}'
            .format(e.legajo, e.nombre, e.curso, e.aula, e.cuestionarios))


NOMBRES = ('Ana', 'Bruno', 'Carla', 'Diego', 'Elena', 'Facundo', 'Gala', 'Hugo')


def generar():
    legajo = random.randint(80000, 99999)
    nombre = random.choice(NOMBRES)
    curso = random.randint(1, 17)
    aula = random.randint(540, 555)
    cuestionarios = random.randint(0, 32)
    return Estudiante(legajo, nombre, curso, aula, cuestionarios)


def add_in_order(v, e):
    # inserción ordenada por legajo, con búsqueda binaria del lugar
    izq, der = 0, len(v) - 1
    pos = len(v)
    while izq <= der:
        c = (izq + der) // 2
        if v[c].legajo == e.legajo:
            pos = c
            break
        if e.legajo < v[c].legajo:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    v[pos:pos] = [e]


def cargar(v, n):
    for i in range(n):
        add_in_order(v, generar())


def contar(v):
    # 17 cursos x 16 aulas (de la 540 a la 555)
    mc = [[0] * 16 for f in range(17)]
    for e in v:
        mc[e.curso - 1][e.aula - 540] += 1
    return mc


def crear_archivo(v, fd):
    m = open(fd, 'wb')
    cant = 0
    for e in v:
        if e.cuestionarios >= 10:
            pickle.dump(e, m)
            cant += 1
    m.close()
    return cant


def mostrar_archivo(fd):
    # muestra todo y devuelve el promedio de cuestionarios aprobados (0 si está vacío)
    suma, cant = 0, 0
    tam = os.path.getsize(fd)
    m = open(fd, 'rb')
    while m.tell() < tam:
        e = pickle.load(m)
        print(to_string(e))
        suma += e.cuestionarios
        cant += 1
    m.close()
    if cant == 0:
        return 0
    return suma / cant
