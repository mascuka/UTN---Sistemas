import random


class Ticket:
    def __init__(self, codigo, pasajero, pais, asiento, importe):
        self.codigo = codigo            # código del vuelo (cadena)
        self.pasajero = pasajero        # número de identificación del pasajero
        self.pais = pais                # país de destino: 1 a 20
        self.asiento = asiento
        self.importe = importe

    def __str__(self):
        return ('{:<8} | Pasajero: {:>8} | País: {:>2} | Asiento: {:>3} | ${:>10.2f}'
                .format(self.codigo, self.pasajero, self.pais, self.asiento, self.importe))


def generar_ticket():
    codigo = random.choice(('AR', 'LA', 'JA', 'FO')) + str(random.randint(1000, 9999))
    pasajero = random.randint(10000000, 45000000)
    pais = random.randint(1, 20)
    asiento = random.randint(1, 300)
    importe = round(random.uniform(20000, 900000), 2)
    return Ticket(codigo, pasajero, pais, asiento, importe)


def cargar(v, n):
    for i in range(n):
        v.append(generar_ticket())


def ordenar_por_codigo(v):
    # selección directa: de menor a mayor por código de vuelo
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].codigo > v[j].codigo:
                v[i], v[j] = v[j], v[i]


def mostrar_asiento_mayor(v, num):
    hay = False
    for t in v:
        if t.asiento > num:
            print(t)
            hay = True
    return hay


def acumular_por_pais(v):
    ac = 20 * [0]
    for t in v:
        ac[t.pais - 1] += t.importe
    return ac


def buscar_pasajero(v, id_pasajero):
    for t in v:
        if t.pasajero == id_pasajero:
            return t
    return None
