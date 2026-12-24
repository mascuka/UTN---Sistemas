TIPOS = ('Motocicleta', 'Automóvil', 'Camión')
PAGOS = ('Manual', 'Telepeaje')
CABINAS = ('Argentina', 'Bolivia', 'Brasil', 'Paraguay', 'Uruguay')


class Ticket:
    def __init__(self, codigo, patente, tipo, forma_de_pago, pais_cabina, km_recorridos):
        self.codigo = codigo
        self.patente = patente
        self.tipo = tipo
        self.forma_de_pago = forma_de_pago
        self.pais_cabina = pais_cabina
        self.km_recorridos = km_recorridos
        self.det_patente = self.detectar_pais_por_patente()
        self.total = self.calcular_importe_final()

    def __str__(self):
        return (f'{self.codigo:>10} | {self.patente:<7} | {self.det_patente:<9} | {TIPOS[self.tipo]:<11} | '
                f'{PAGOS[self.forma_de_pago - 1]:<9} | {CABINAS[self.pais_cabina]:<9} | {self.km_recorridos:>4} km | $ {self.total:>7.2f}')

    def detectar_pais_por_patente(self):
        pat = self.patente
        lp = len(pat)
        if lp < 6 or lp > 7:
            return "Otro"
        if lp == 6:
            if pat[0:4].isalpha() and pat[4:6].isdigit():
                return "Chile"
            else:
                return "Otro"
        if pat[0:2].isalpha() and pat[2:5].isdigit() and pat[5:7].isalpha():
            return "Argentina"
        if pat[0:2].isalpha() and pat[2:7].isdigit():
            return "Bolivia"
        if pat[0:3].isalpha() and pat[3].isdigit() and pat[4].isalpha() and pat[5:7].isdigit():
            return "Brasil"
        if pat[0:4].isalpha() and pat[4:7].isdigit():
            return "Paraguay"
        if pat[0:3].isalpha() and pat[3:7].isdigit():
            return "Uruguay"
        return "Otro"

    def calcular_importe_final(self):
        if self.pais_cabina == 2:
            importe_base = 400
        elif self.pais_cabina == 1:
            importe_base = 200
        else:
            importe_base = 300
        if self.tipo == 0:
            importe_basico = importe_base * 0.5
        elif self.tipo == 2:
            importe_basico = importe_base * 1.6
        else:
            importe_basico = importe_base
        if self.forma_de_pago == 2:
            importe_final = importe_basico * 0.9
        else:
            importe_final = importe_basico

        return importe_final


def encabezado():
    return (f'{"Código":>10} | {"Patente":<7} | {"País pat.":<9} | {"Tipo":<11} | {"Pago":<9} | {"Cabina":<9} | {"Dist.":>7} | {"Importe":>9}\n'
            + '-' * 92)
