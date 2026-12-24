import os.path
import pickle
from ticket import *


def validar_rango(inf, sup, mensaje):
    valor = int(input(mensaje))
    while valor < inf or valor > sup:
        print(f'Tiene que ser un número entre {inf} y {sup}.')
        valor = int(input(mensaje))
    return valor


def existe(fd):
    if not os.path.exists(fd):
        print('El archivo', fd, 'no existe: créelo con la opción 1 o cargue un ticket con la 2.')
        return False
    return True


def leer_todos(fd):
    """recorre el archivo binario y devuelve cada ticket (de a uno)"""
    m = open(fd, 'rb')
    tam = os.path.getsize(fd)
    while m.tell() < tam:
        yield pickle.load(m)
    m.close()


# Opción 1: el binario se crea siempre desde cero con los datos del csv
def crear_desde_csv(csv, fd):
    if not os.path.exists(csv):
        print('El archivo', csv, 'no existe.')
        return 0
    mt = open(csv, 'rt')
    mt.readline()                       # timestamp
    mt.readline()                       # nombres de las columnas
    mb = open(fd, 'wb')
    n = 0
    for linea in mt:
        tk = linea.strip().split(',')
        if len(tk) < 6:
            continue
        pickle.dump(Ticket(int(tk[0]), tk[1], int(tk[2]), int(tk[3]), int(tk[4]), int(tk[5])), mb)
        n += 1
    mt.close()
    mb.close()
    return n


# Opción 2: un ticket por teclado, agregado al final
def cargar_ticket(fd):
    codigo = validar_rango(0, 999999999, 'Código del ticket: ')
    patente = input('Patente: ').upper().strip()
    tipo = validar_rango(0, 2, 'Tipo de vehículo (0: moto, 1: auto, 2: camión): ')
    pago = validar_rango(1, 2, 'Forma de pago (1: manual, 2: telepeaje): ')
    cabina = validar_rango(0, 4, 'País de la cabina (0 a 4): ')
    km = validar_rango(0, 1000, 'Kilómetros desde la última cabina: ')
    mb = open(fd, 'ab')                 # 'ab' lo crea si no existe
    pickle.dump(Ticket(codigo, patente, tipo, pago, cabina, km), mb)
    mb.close()


# Opción 4: todos los de una patente
def mostrar_patente(fd, patente):
    c = 0
    for t in leer_todos(fd):
        if t.patente == patente:
            if c == 0: print(encabezado())
            print(t)
            c += 1
    return c


# Opción 5: el primero con ese código
def buscar_codigo(fd, codigo):
    for t in leer_todos(fd):
        if t.codigo == codigo:
            return t
    return None


# Opción 6: matriz de conteo tipo de vehículo × país de la cabina
def matriz_conteo(fd):
    mc = [[0] * 5 for _ in range(3)]
    for t in leer_todos(fd):
        mc[t.tipo][t.pais_cabina] += 1
    return mc


# Opción 7: totales por fila (tipo) y por columna (cabina) de esa matriz
def totales(mc):
    por_tipo = [sum(fila) for fila in mc]
    por_cabina = [sum(mc[f][c] for f in range(3)) for c in range(5)]
    return por_tipo, por_cabina


# Opción 8: distancia promedio, y los que la superan ordenados por distancia (Shellsort)
def distancia_promedio(fd):
    total = n = 0
    for t in leer_todos(fd):
        total += t.km_recorridos
        n += 1
    return total / n if n > 0 else 0


def mayores_al_promedio(fd, promedio):
    return [t for t in leer_todos(fd) if t.km_recorridos > promedio]


def shell_sort(v):
    n = len(v)
    h = 1
    while h <= n // 9:
        h = 3 * h + 1
    while h > 0:
        for j in range(h, n):
            y = v[j]
            k = j - h
            while k >= 0 and v[k].km_recorridos > y.km_recorridos:
                v[k + h] = v[k]
                k -= h
            v[k + h] = y
        h //= 3
