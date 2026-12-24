from articulo import *

FD = 'articulos.dat'


def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        print('Error: debe ser mayor a 0')
        n = int(input(mensaje))
    return n


def opcion1(v):
    n = validar_positivo('Cantidad de artículos: ')
    cargar(v, n)
    print('Hay', len(v), 'artículos en el arreglo.')


def opcion2(v):
    for art in v:
        print(to_string(art))


def opcion3(v):
    prom, cant = crear_archivo(v, FD)
    print('Precio promedio: ${:.2f} · se grabaron {} artículos más caros en {}'.format(prom, cant, FD))


def opcion5(v):
    nom = input('Nombre del artículo: ')
    art = buscar_nombre(v, nom)
    if art is None:
        print('No hay un artículo con ese nombre.')
    else:
        print(to_string(art))


def opcion6(v):
    mc = contar(v)
    for p in range(20):
        for t in range(30):
            if mc[p][t] != 0:
                print('País', p, '- tipo', t, ':', mc[p][t])


def principal():
    v = []
    op = 0
    while op != 7:
        print('\n1. Cargar artículos\n2. Mostrar el arreglo\n3. Crear el archivo\n4. Mostrar el archivo'
              '\n5. Buscar por nombre\n6. Cantidad por país y tipo\n7. Salir')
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
