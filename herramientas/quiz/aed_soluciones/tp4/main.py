from funciones import *


def menu():
    print('\n' + '=' * 40)
    print('1. Crear el archivo binario desde el csv (siempre desde cero)')
    print('2. Cargar un ticket por teclado en el archivo binario')
    print('3. Mostrar todos los registros del archivo')
    print('4. Mostrar los registros de una patente')
    print('5. Buscar un registro por código de ticket')
    print('6. Cantidad de tickets por tipo de vehículo y país de cabina')
    print('7. Totales por tipo de vehículo y por país de cabina')
    print('8. Distancia promedio y los que la superan, ordenados')
    print('9. Salir')
    return validar_rango(1, 9, 'Opción: ')


def main():
    fd = 'tickets.dat'
    op = 0
    while op != 9:
        op = menu()
        if op == 1:
            if os.path.exists(fd) and input('Se va a reemplazar el archivo existente. ¿Continuar? (s/n): ').lower() != 's':
                continue
            print('Se grabaron', crear_desde_csv('peajes-tp4.csv', fd), 'tickets.')
        elif op == 2:
            cargar_ticket(fd)
            print('Ticket agregado.')
        elif op == 9:
            print('Fin del programa.')
        elif not existe(fd):
            continue
        elif op == 3:
            print(encabezado())
            for t in leer_todos(fd):
                print(t)
        elif op == 4:
            c = mostrar_patente(fd, input('Patente: ').upper().strip())
            print('Registros mostrados:', c)
        elif op == 5:
            t = buscar_codigo(fd, int(input('Código del ticket: ')))
            print(encabezado() + '\n' + str(t) if t else 'No se encontró ese ticket.')
        elif op == 6:
            mc = matriz_conteo(fd)
            for f in range(3):
                for c in range(5):
                    if mc[f][c] != 0:
                        print(f'{TIPOS[f]:<12} | {CABINAS[c]:<10} | {mc[f][c]:>6}')
        elif op == 7:
            por_tipo, por_cabina = totales(matriz_conteo(fd))
            for f in range(3): print('Total de', TIPOS[f] + ':', por_tipo[f])
            for c in range(5): print('Total en cabinas de', CABINAS[c] + ':', por_cabina[c])
        elif op == 8:
            prom = distancia_promedio(fd)
            v = mayores_al_promedio(fd, prom)
            shell_sort(v)
            print(encabezado())
            for t in v: print(t)
            print('Distancia promedio:', round(prom, 2), 'km - la superan', len(v), 'tickets')


if __name__ == '__main__':
    main()
