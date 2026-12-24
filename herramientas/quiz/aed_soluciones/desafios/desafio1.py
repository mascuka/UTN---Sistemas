# Desafío 01: conversión de unidades de tiempo
def a_hms(segundos):
    horas = segundos // 3600
    resto = segundos % 3600                  # congruencia módulo 3600
    minutos = resto // 60
    return horas, minutos, resto % 60


def principal():
    for i in range(4):
        total = int(input('Cantidad de segundos: '))
        h, m, s = a_hms(total)
        if h <= 24:
            print(f'{h}:{m}:{s}')
        else:
            print('Excedido')
    h = int(input('Horas: '))
    m = int(input('Minutos: '))
    s = int(input('Segundos: '))
    print('Total de segundos:', h * 3600 + m * 60 + s)


if __name__ == '__main__':
    principal()
