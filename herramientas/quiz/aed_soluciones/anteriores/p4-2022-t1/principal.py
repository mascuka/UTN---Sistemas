import os
from consumo import *

FD = 'consumos.dat'


def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        print('Error: debe ser mayor a 0')
        n = int(input(mensaje))
    return n


def opcion1(v):
    n = validar_positivo('Cantidad de consumos: ')
    cargar(v, n)
    print('Hay', len(v), 'consumos en el arreglo.')


def opcion2(v):
    for c in v:
        print(to_string(c))


def opcion3(v):
    ma = acumular(v)
    for h in range(12):         # de 0 a 12 hs: horas 0 a 11
        for t in range(3):
            if ma[h][t] != 0:
                print('Hora {:>2} - {:<12}: ${:.2f}'.format(h, TIPOS[t], ma[h][t]))


def opcion4(v):
    t = input('Número de teléfono: ')
    cant = crear_archivo(v, FD, t)
    print('Se grabaron', cant, 'consumos (SMS y llamadas) en', FD)


def opcion5():
    if not os.path.exists(FD):
        print('Primero genere el archivo (opción 4).')
        return
    cant = mostrar_archivo(FD)
    print('Registros mostrados:', cant)


def principal():
    v = []
    op = 0
    while op != 6:
        print('\n1. Cargar consumos\n2. Mostrar consumos\n3. Montos por hora y tipo (0 a 12 hs)'
              '\n4. Generar archivo de un teléfono\n5. Mostrar el archivo\n6. Salir')
        op = int(input('Opción: '))
        if op == 1:
            opcion1(v)
        elif op == 5:
            opcion5()
        elif op in (2, 3, 4) and len(v) == 0:
            print('Primero cargue el arreglo (opción 1).')
        elif op == 2:
            opcion2(v)
        elif op == 3:
            opcion3(v)
        elif op == 4:
            opcion4(v)


if __name__ == '__main__':
    principal()
