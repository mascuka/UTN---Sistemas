def cargar_mayor_que(limite, mensaje='Ingrese un numero: '):
    numero = limite
    while numero <= limite:
        numero = int(input(mensaje))
        if numero <= limite:
            print('Error!!!! El numero ingresado debe ser mayor a', limite)
    return numero
