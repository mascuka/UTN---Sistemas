# Desafío 02: la sucesión 3n + 1 (sucesión de Collatz)
def orbita(n):
    valores = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        valores.append(n)
    return valores


def principal():
    n = int(input('n = '))
    o = orbita(n)
    print('Órbita de n =', n, ':', o)
    print('Longitud de la órbita:', len(o))
    print('Promedio de los valores de la órbita:', round(sum(o) / len(o), 1))
    print('Mayor de los números de la órbita:', max(o))


if __name__ == '__main__':
    principal()
