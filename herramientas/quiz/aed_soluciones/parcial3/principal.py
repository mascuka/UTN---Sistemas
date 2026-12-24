from ticket import *


def validar_mayor(minimo, mensaje):
    n = int(input(mensaje))
    while n <= minimo:
        n = int(input('Error: tiene que ser mayor a ' + str(minimo) + '. ' + mensaje))
    return n


def menu():
    print('\n1. Cargar los tickets')
    print('2. Mostrar los de asiento mayor a num, ordenados por código de vuelo')
    print('3. Importe acumulado por país de destino (mayores a t)')
    print('4. Buscar un pasajero por su número de identificación')
    print('5. Salir')
    return int(input('Opción: '))


def opcion1(v):
    n = validar_mayor(0, 'Cantidad de tickets: ')
    cargar(v, n)
    print('Se cargaron', n, 'tickets.')


def opcion2(v):
    num = int(input('Mostrar los tickets con asiento mayor a: '))
    ordenar_por_codigo(v)
    if not mostrar_asiento_mayor(v, num):
        print('No hay tickets con asiento mayor a', num)


def opcion3(v):
    t = float(input('Mostrar los países con importe acumulado mayor a: '))
    ac = acumular_por_pais(v)
    for i in range(len(ac)):
        if ac[i] > t:
            print('País', i + 1, '- importe acumulado: $', round(ac[i], 2))


def opcion4(v):
    id_pasajero = int(input('Número de identificación del pasajero: '))
    t = buscar_pasajero(v, id_pasajero)
    if t is None:
        print('No existe un ticket de ese pasajero.')
    else:
        print('Asiento:', t.asiento, '- País de destino:', t.pais)


def principal():
    v = []
    op = 0
    while op != 5:
        op = menu()
        if op == 1:
            opcion1(v)
        elif op in (2, 3, 4) and len(v) == 0:
            print('Primero cargue los tickets (opción 1).')
        elif op == 2:
            opcion2(v)
        elif op == 3:
            opcion3(v)
        elif op == 4:
            opcion4(v)
        elif op != 5:
            print('Opción incorrecta.')


if __name__ == '__main__':
    principal()
