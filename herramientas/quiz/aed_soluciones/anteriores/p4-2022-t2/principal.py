import os
from vehiculo import *

FD = 'flota.dat'


def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        print('Error: debe ser mayor a 0')
        n = int(input(mensaje))
    return n


def opcion1(v):
    n = validar_positivo('Cantidad de vehículos: ')
    cargar(v, n)
    print('Hay', len(v), 'vehículos en el arreglo.')


def opcion2(v):
    for ve in v:
        print(to_string(ve))


def opcion3(v):
    ident = int(input('Identificador a buscar: '))
    ve = buscar(v, ident)
    if ve is None:
        print('No existe un vehículo con ese identificador.')
    else:
        print(to_string(ve))
        if ve.motor in (2, 3, 4):
            print('Opción ecológica!')


def opcion4(v):
    cant = crear_archivo(v, FD)
    print('Se grabaron', cant, 'vehículos medianos o grandes en', FD)


def opcion5():
    if not os.path.exists(FD):
        print('Primero genere el archivo (opción 4).')
        return
    prom = mostrar_archivo(FD)
    if prom == 0:
        print('No hay autos eléctricos en el archivo.')
    else:
        print('Costo promedio de alquiler de los eléctricos: ${:.2f}'.format(prom))


def principal():
    v = []
    op = 0
    while op != 6:
        print('\n1. Cargar vehículos\n2. Mostrar vehículos\n3. Buscar por identificador'
              '\n4. Generar archivo de medianos y grandes\n5. Mostrar el archivo\n6. Salir')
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
