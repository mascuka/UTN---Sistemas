TIPOS = ('Motocicleta', 'Automóvil', 'Camión')
PAGOS = ('Manual', 'Telepeaje')
CABINAS = ('Argentina', 'Bolivia', 'Brasil', 'Paraguay', 'Uruguay')
PAISES = ('Argentina', 'Bolivia', 'Brasil', 'Paraguay', 'Uruguay', 'Chile', 'Otro')


class Ticket:
    def __init__(self, codigo, patente, tipo, forma_de_pago, pais_cabina, km_recorridos):
        self.codigo = codigo
        self.patente = patente
        self.tipo = tipo                    # 0: moto, 1: auto, 2: camión
        self.forma_de_pago = forma_de_pago  # 1: manual, 2: telepeaje
        self.pais_cabina = pais_cabina      # 0 a 4
        self.km_recorridos = km_recorridos

    def __str__(self):
        cad = 'Código: {:<10} | Patente: {:<7} | Tipo: {:<11} | Pago: {:<9} | Cabina: {:<9} | Distancia: {:>4} km'
        return cad.format(self.codigo, self.patente, TIPOS[self.tipo], PAGOS[self.forma_de_pago - 1],
                          CABINAS[self.pais_cabina], self.km_recorridos)


def pais_patente(pat):
    """el índice (en PAISES) del país de la patente según su formato"""
    if len(pat) == 6:
        return 5 if pat[0:4].isalpha() and pat[4:6].isdigit() else 6
    if len(pat) != 7:
        return 6
    if pat[0:2].isalpha() and pat[2:5].isdigit() and pat[5:7].isalpha():
        return 0
    if pat[0:2].isalpha() and pat[2:7].isdigit():
        return 1
    if pat[0:3].isalpha() and pat[3].isdigit() and pat[4].isalpha() and pat[5:7].isdigit():
        return 2
    if pat[0:4].isalpha() and pat[4:7].isdigit():
        return 3
    if pat[0:3].isalpha() and pat[3:7].isdigit():
        return 4
    return 6


def importe_final(t):
    base = 400 if t.pais_cabina == 2 else 200 if t.pais_cabina == 1 else 300
    if t.tipo == 0:
        basico = base * 0.5
    elif t.tipo == 2:
        basico = base * 1.6
    else:
        basico = base
    return basico * 0.9 if t.forma_de_pago == 2 else basico


def validar_rango(inf, sup, mensaje):
    valor = int(input(mensaje))
    while valor < inf or valor > sup:
        print('El valor tiene que estar entre', inf, 'y', sup, '. Intente nuevamente.')
        valor = int(input(mensaje))
    return valor
