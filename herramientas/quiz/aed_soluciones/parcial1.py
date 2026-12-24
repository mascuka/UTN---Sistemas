import random


def principal():
    random.seed(7658)
    n = 25000
    suma = 0
    c1 = c2 = c3 = 0                  # consigna 1: tres contadores
    ac78 = c78 = 0                    # consigna 2: promedio de los > 0 divisibles por 7 o por 8
    may_neg4 = None                   # consigna 3: mayor de los negativos divisibles por 4
    menores_5000 = 0                  # consigna 4: porcentaje de los menores que 5000

    for i in range(n):
        num = random.randint(-2500, 45000)
        suma += num

        if num <= -500:
            c1 += 1
        elif num < 27000:
            c2 += 1
        elif num % 10 == 0:
            c3 += 1

        if num > 0 and (num % 7 == 0 or num % 8 == 0):
            ac78 += num
            c78 += 1

        if num < 0 and num % 4 == 0:
            if may_neg4 is None or num > may_neg4:
                may_neg4 = num

        if num < 5000:
            menores_5000 += 1

    promedio = ac78 // c78 if c78 > 0 else 0
    porcentaje = menores_5000 * 100 // n

    print('Control - suma de los números generados:', suma)
    print('1. Menores o iguales que -500:', c1)
    print('   Mayores que -500 y menores que 27000:', c2)
    print('   Mayores o iguales que 27000 y divisibles por 10:', c3)
    print('2. Promedio entero de los > 0 divisibles por 7 o por 8:', promedio)
    print('3. Mayor de los negativos divisibles por 4:', may_neg4)
    print('4. Porcentaje entero de los menores que 5000:', porcentaje)


if __name__ == '__main__':
    principal()
