from ticket import *


# Opción 1
def cargar_arreglo(v, nombre='peajes-tp3.txt'):
    m = open(nombre, 'rt')
    m.readline()                                    # la primera línea es el timestamp
    for linea in m:
        linea = linea.rstrip('\n')
        if linea == '':
            continue
        codigo = linea[0:10]
        patente = linea[10:17].strip()
        tipo = int(linea[17])
        pago = int(linea[18])
        cabina = int(linea[19])
        km = int(linea[20:])
        v.append(Ticket(codigo, patente, tipo, pago, cabina, km))
    m.close()


# Opción 2
def cargar_ticket(v):
    codigo = input('Código del ticket: ')
    patente = input('Patente del vehículo: ').upper().strip()
    tipo = validar_rango(0, 2, 'Tipo de vehículo (0: moto, 1: auto, 2: camión): ')
    pago = validar_rango(1, 2, 'Forma de pago (1: manual, 2: telepeaje): ')
    cabina = validar_rango(0, 4, 'País de la cabina (0 a 4): ')
    km = validar_rango(0, 1000, 'Kilómetros desde la última cabina: ')
    v.append(Ticket(codigo, patente, tipo, pago, cabina, km))


# Opción 3: selección directa por código, de menor a mayor
def ordenar_por_codigo(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].codigo > v[j].codigo:
                v[i], v[j] = v[j], v[i]


def mostrar(v):
    for t in v:
        print(t, '| País de la patente:', PAISES[pais_patente(t.patente)])


# Opción 4: el primero con esa patente y esa cabina
def buscar_patente_cabina(v, patente, cabina):
    for t in v:
        if t.patente == patente and t.pais_cabina == cabina:
            return t
    return None


# Opción 5: buscar por código y cambiar la forma de pago
def buscar_codigo(v, codigo):
    for t in v:
        if t.codigo == codigo:
            return t
    return None


# Opción 6: un contador por país de la patente
def contar_por_pais(v):
    c = [0] * len(PAISES)
    for t in v:
        c[pais_patente(t.patente)] += 1
    return c


# Opción 7: un acumulador por tipo de vehículo
def acumular_por_tipo(v):
    ac = [0] * 3
    for t in v:
        ac[t.tipo] += importe_final(t)
    return ac


# Opción 8: el tipo con mayor importe acumulado y su porcentaje sobre el total
def mayor_tipo(ac):
    may = 0
    for i in range(1, len(ac)):
        if ac[i] > ac[may]:
            may = i
    total = sum(ac)
    porcentaje = round(ac[may] * 100 / total, 2) if total > 0 else 0
    return may, porcentaje


# Opción 9: distancia promedio y cuántos la superan
def distancia_promedio(v):
    total = 0
    for t in v:
        total += t.km_recorridos
    return total / len(v)


def contar_mayores(v, promedio):
    c = 0
    for t in v:
        if t.km_recorridos > promedio:
            c += 1
    return c


def menu():
    print('\n' + '=' * 40)
    print('1. Cargar el arreglo desde el archivo')
    print('2. Cargar un ticket por teclado')
    print('3. Mostrar los tickets ordenados por código')
    print('4. Buscar por patente y país de la cabina')
    print('5. Buscar por código y cambiar la forma de pago')
    print('6. Cantidad de vehículos por país de la patente')
    print('7. Importe acumulado por tipo de vehículo')
    print('8. Tipo de vehículo con mayor importe acumulado')
    print('9. Distancia promedio y cuántos la superan')
    print('10. Salir')
    return validar_rango(1, 10, 'Opción: ')


def principal():
    v = []
    ac = None                                # el vector de la opción 7 (lo usa la 8)
    op = 0
    while op != 10:
        op = menu()
        if op == 1:
            if len(v) > 0 and input('Se van a borrar los datos cargados. ¿Continuar? (s/n): ').lower() != 's':
                continue
            v = []
            cargar_arreglo(v)
            ac = None
            print('Se cargaron', len(v), 'tickets.')
        elif op == 2:
            cargar_ticket(v)
            ac = None
            print('Ticket agregado.')
        elif op == 10:
            print('Fin del programa.')
        elif len(v) == 0:
            print('Primero cargue el arreglo (opción 1 o 2).')
        elif op == 3:
            ordenar_por_codigo(v)
            mostrar(v)
        elif op == 4:
            patente = input('Patente: ').upper().strip()
            cabina = validar_rango(0, 4, 'País de la cabina (0 a 4): ')
            t = buscar_patente_cabina(v, patente, cabina)
            print(t if t else 'No se encontró ese vehículo en esa cabina.')
        elif op == 5:
            t = buscar_codigo(v, input('Código del ticket: '))
            if t is None:
                print('No existe un ticket con ese código.')
            else:
                t.forma_de_pago = 2 if t.forma_de_pago == 1 else 1
                print('Forma de pago cambiada:', t, sep='\n')
        elif op == 6:
            c = contar_por_pais(v)
            for i in range(len(c)):
                print('Patentes de', PAISES[i] + ':', c[i])
        elif op == 7:
            ac = acumular_por_tipo(v)
            for i in range(3):
                print(TIPOS[i] + ': $', round(ac[i], 2))
        elif op == 8:
            if ac is None:
                print('Primero ejecute la opción 7.')
            else:
                may, porcentaje = mayor_tipo(ac)
                print('Mayor importe acumulado:', TIPOS[may], '- $', round(ac[may], 2), '-', porcentaje, '% del total')
        elif op == 9:
            prom = distancia_promedio(v)
            print('Distancia promedio:', round(prom, 2), 'km')
            print('Vehículos que la superan:', contar_mayores(v, prom))


if __name__ == '__main__':
    principal()
