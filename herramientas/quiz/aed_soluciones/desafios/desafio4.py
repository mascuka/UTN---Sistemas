# Desafío 04: distancias entre puntos (fuerza bruta). puntos.csv lo da la cátedra (no está acá).
class Point:
    def __init__(self, x, y, descripcion='p'):
        self.x = x
        self.y = y
        self.descripcion = descripcion

    def distance(self, otro):
        return ((self.x - otro.x) ** 2 + (self.y - otro.y) ** 2) ** 0.5


def cargar(nombre):
    puntos = []
    m = open(nombre, 'rt')
    for linea in m:
        datos = linea.strip().split(',')
        if len(datos) == 2:
            puntos.append(Point(int(datos[0]), int(datos[1])))
    m.close()
    return puntos


def extremos(puntos):
    n = len(puntos)
    dmax = 0
    dmin = round(puntos[0].distance(puntos[1]))
    for i in range(n - 1):
        for j in range(i + 1, n):                 # todas las parejas: O(n²)
            d = round(puntos[i].distance(puntos[j]))
            if d < dmin:
                dmin = d
            if d > dmax:
                dmax = d
    return dmin, dmax


if __name__ == '__main__':
    dmin, dmax = extremos(cargar('puntos.csv'))
    print('Distancia mínima:', dmin)
    print('Distancia máxima:', dmax)
