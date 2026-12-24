import os
from estudiante import *

FD = 'estudiantes.dat'


def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        print('Error: debe ser mayor a 0')
        n = int(input(mensaje))
    return n


def opcion1(v):
    n = validar_positivo('Cantidad de estudiantes: ')
    cargar(v, n)
    print('Hay', len(v), 'estudiantes en el arreglo.')


def opcion2(v):
    for e in v:
        print(to_string(e))


def opcion3(v):
    mc = contar(v)
    for c in range(17):
        for a in range(5, 16):      # aulas 545 a 555
            if mc[c][a] != 0:
                print('Curso 1K{} - aula {}: {}'.format(c + 1, a + 540, mc[c][a]))


def opcion4(v):
    cant = crear_archivo(v, FD)
    print('Se grabaron', cant, 'estudiantes con 10 o más cuestionarios en', FD)


def opcion5():
    if not os.path.exists(FD):
        print('Primero genere el archivo (opción 4).')
        return
    prom = mostrar_archivo(FD)
    print('Promedio de cuestionarios aprobados: {:.2f}'.format(prom))


def principal():
    v = []
    op = 0
    while op != 6:
        print('\n1. Cargar estudiantes\n2. Mostrar estudiantes\n3. Cantidad por curso y aula (545 en adelante)'
              '\n4. Generar archivo (10 o más cuestionarios)\n5. Mostrar el archivo\n6. Salir')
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
