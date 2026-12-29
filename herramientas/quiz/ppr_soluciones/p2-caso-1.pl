:- encoding(utf8).
% Paradigmas de Programación · 2º parcial · Caso de estudio 1 (ejercitación práctica)
% Paradigma lógico: pedidos de instalación de televisión e Internet.

% pedido(CodPedido, TecnicoAsignado, DNI, domicilioInstalación(Calle, Altura, CodBarrio), Servicios)
pedido(1, 111, '30.000.000', domicilioInstalación('Salta', 250, 1), ['televisión por cable', 'wi-fi']).
pedido(2, 111, '20.000.000', domicilioInstalación('Av. Colón', 101, 2), ['wi-fi']).
pedido(3, 222, '15.000.000', domicilioInstalación('San Martín', 1321, 1), ['internet por cable']).
pedido(4, 333, '12.000.000', domicilioInstalación('Avellaneda', 3213, 2), ['internet por cable', 'wi-fi']).
pedido(5, 333, '25.000.000', domicilioInstalación('9 de Julio', 2123, 1), ['televisión por cable']).
pedido(6, 111, '20.000.000', domicilioInstalación('Urquiza', 1203, 3), ['televisión satelital']).

% técnico(Legajo, Apellido, Nombre)
técnico(111, 'Olazabal', 'Juliana').
técnico(222, 'Luchetti', 'Gertudis').
técnico(333, 'Manfredi', 'Luiggi').

% descuentoPorBarrio(CodBarrio, Barrio, PorcDescuento)
descuentoPorBarrio(1, 'Centro', 10).
descuentoPorBarrio(2, 'Alberdi', 20).
descuentoPorBarrio(3, 'Cofico', 15).
descuentoPorBarrio(4, 'Maipú', 20).

% 1) Los barrios con alguna instalación en la jornada, cada uno una sola vez.
regla1(Barrios) :-
    findall(Barrio,
            ( pedido(_, _, _, domicilioInstalación(_, _, CodBarrio), _),
              descuentoPorBarrio(CodBarrio, Barrio, _) ),
            Lista),
    list_to_set(Lista, Barrios).

% 2) Si el cliente con ese DNI tiene alguna instalación programada (once: responde una sola vez).
regla2(DNI) :-
    once(pedido(_, _, DNI, _, _)).

% 3) Para un pedido: apellido y nombre del técnico, e importe (servicios × 500, menos el descuento del barrio).
regla3(CodPedido, Apellido, Nombre, Importe) :-
    pedido(CodPedido, Legajo, _, domicilioInstalación(_, _, CodBarrio), Servicios),
    técnico(Legajo, Apellido, Nombre),
    descuentoPorBarrio(CodBarrio, _, Descuento),
    length(Servicios, Cantidad),
    Bruto is Cantidad * 500,
    Importe is Bruto - Bruto * Descuento / 100.
