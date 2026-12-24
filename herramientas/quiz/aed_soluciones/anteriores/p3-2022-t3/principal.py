from error import *


def validar_mayor(minimo, mensaje):
    n = int(input(mensaje))
    while n <= minimo:
        print('Error: debe ser mayor a', minimo)
        n = int(input(mensaje))
    return n


def validar_entre(desde, hasta, mensaje):
    n = int(input(mensaje))
    while n < desde or n > hasta:
        print('Error: debe estar entre', desde, 'y', hasta)
        n = int(input(mensaje))
    return n


def opcion_a(v):
    n = validar_mayor(0, 'Cantidad de errores a registrar: ')
    v.clear()
    cargar(v, n)
    print('Se cargaron', n, 'errores.')


def opcion_b(v):
    s1 = validar_entre(0, 3600, 'Segundos desde (s1): ')
    s2 = validar_entre(s1, 3600, 'Segundos hasta (s2): ')
    ordenar_por_codigo(v)
    cant = 0
    for e in v:
        if s1 <= e.segundos <= s2:
            print(to_string(e))
            cant += 1
    print('Errores mostrados:', cant)


def opcion_c(v):
    conteo = contar_por_hora(v)
    for h in range(24):
        if conteo[h] != 0:
            print('Hora', h, ':', conteo[h], 'errores')
    print('Hora con más errores:', hora_mayor(conteo))


def opcion_d(v):
    num = int(input('Número de sistema: '))
    des = input('Mensaje de error: ')
    e = buscar(v, num, des)
    if e is None:
        print('No hay un error con ese sistema y ese mensaje.')
    else:
        print(to_string(e))


def principal():
    v = []
    op = 0
    while op != 5:
        print('\n1. Cargar errores\n2. Listar por segundos fuera de línea\n3. Errores por hora\n4. Buscar error\n5. Salir')
        op = int(input('Opción: '))
        if op == 1:
            opcion_a(v)
        elif op in (2, 3, 4) and len(v) == 0:
            print('Primero cargue los errores (opción 1).')
        elif op == 2:
            opcion_b(v)
        elif op == 3:
            opcion_c(v)
        elif op == 4:
            opcion_d(v)


if __name__ == '__main__':
    principal()
