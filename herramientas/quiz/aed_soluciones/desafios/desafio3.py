# Desafío 03: conteo de frecuencias y valor modal
# soporte.py es el módulo de la cátedra que genera los arreglos de prueba (no está acá)
import soporte


class Conteo:
    def __init__(self, numero):
        self.numero = numero
        self.frecuencia = 1


def buscar(conteos, x):
    for i in range(len(conteos)):
        if conteos[i].numero == x:
            return i
    return -1


def contar_rango_desconocido(v):
    # cada número se busca en el arreglo de conteos: O(n · k) comparaciones (O(n²) en el peor caso)
    conteos = []
    for x in v:
        i = buscar(conteos, x)
        if i != -1:
            conteos[i].frecuencia += 1
        else:
            conteos.append(Conteo(x))
    return conteos


def moda(numeros, frecuencias):
    """el valor modal y su frecuencia en una sola pasada; (0, 0) si dos o más empatan en la frecuencia máxima"""
    mejor, fmax, empate = 0, 0, False
    for i in range(len(numeros)):
        if frecuencias[i] > fmax:
            mejor, fmax, empate = numeros[i], frecuencias[i], False
        elif frecuencias[i] == fmax:
            empate = True
    return (0, 0) if empate else (mejor, fmax)


def contar_rango_conocido(v, maximo):
    # vector de conteo: el número es el índice de su contador, O(n)
    c = [0] * (maximo + 1)
    for x in v:
        c[x] += 1
    return c


def principal():
    v = soporte.vector_unknown_range(300000)
    conteos = contar_rango_desconocido(v)
    print('Números diferentes:', len(conteos))
    m, f = moda([c.numero for c in conteos], [c.frecuencia for c in conteos])
    print('Valor modal:', m, '- frecuencia:', f)


if __name__ == '__main__':
    principal()
