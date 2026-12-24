from medicamento import *

FD = 'medicamentos.dat'


def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        print('Error: debe ser mayor a 0')
        n = int(input(mensaje))
    return n


def opcion1(v):
    n = validar_positivo('Cantidad de medicamentos: ')
    cargar(v, n)
    print('Hay', len(v), 'medicamentos en el arreglo.')


def opcion2(v):
    for med in v:
        print(to_string(med))


def opcion3(v):
    x = float(input('Importe máximo (x): '))
    cant = crear_archivo(v, FD, x)
    print('Se grabaron', cant, 'registros en', FD)


def opcion5(v):
    nom = input('Nombre del medicamento: ')
    med = buscar_nombre(v, nom)
    if med is None:
        print('No hay un medicamento con ese nombre.')
    else:
        print(to_string(med))


def opcion6(v):
    mc = contar(v)
    for t in range(25):
        for p in range(10):
            if mc[t][p] != 0:
                print('Tipo', t, '- presentación', p, ':', mc[t][p])


def principal():
    v = []
    op = 0
    while op != 7:
        print('\n1. Cargar medicamentos\n2. Mostrar el arreglo\n3. Crear el archivo\n4. Mostrar el archivo'
              '\n5. Buscar por nombre\n6. Cantidad por tipo y presentación\n7. Salir')
        op = int(input('Opción: '))
        if op == 1:
            opcion1(v)
        elif op == 4:
            mostrar_archivo(FD)
        elif op in (2, 3, 5, 6) and len(v) == 0:
            print('Primero cargue el arreglo (opción 1).')
        elif op == 2:
            opcion2(v)
        elif op == 3:
            opcion3(v)
        elif op == 5:
            opcion5(v)
        elif op == 6:
            opcion6(v)


if __name__ == '__main__':
    principal()
