:- encoding(utf8).
% Paradigmas de Programación · 2º parcial · Caso de estudio 2 (repaso 2021)
% Paradigma lógico: pedidos telefónicos a la cantina de una escuela.

% pedido(NroPedido, Interno, hora_exacta(Hora, Minutos), Articulos, Importe, CodCobro)
pedido(1, '333', hora_exacta(7, 30), ['café', 'café', 'factura', 'factura'], 300, 'TC').
pedido(2, '444', hora_exacta(9, 20), ['gaseosa', 'torta'], 500, 'TC').
pedido(3, '111', hora_exacta(9, 25), ['factura', 'criollo', 'criollo'], 150, 'E').
pedido(4, '444', hora_exacta(10, 15), ['sandwich', 'sandwich', 'torta'], 800, 'TC').
pedido(5, '333', hora_exacta(10, 25), ['café', 'café'], 200, 'E').
pedido(6, '444', hora_exacta(10, 40), ['sandwich', 'factura', 'café'], 600, 'D').

% oficina(Interno, Descripcion, Ubicacion)
oficina('111', 'Biblioteca', 'Ala A').
oficina('222', 'Laboratorio', 'Ala B').
oficina('333', 'Sala de maestros', 'Lateral D').
oficina('444', 'Dirección', 'Central').

% recargo(CodCobro, Descripcion, Porcentaje)
recargo('E', 'efectivo', 0).
recargo('D', 'débito', 10).
recargo('TC', 'tarjeta de crédito', 25).

% Importe final de un pedido: el importe más el recargo de su forma de cobro.
importe_final(NroPedido, Final) :-
    pedido(NroPedido, _, _, _, Importe, CodCobro),
    recargo(CodCobro, _, Porcentaje),
    Final is Importe + Importe * Porcentaje / 100.

% 1) Si hubo algún pedido con importe final entre Min y Max (incluidos); el corte responde una sola vez.
regla1(Min, Max) :-
    importe_final(_, Final),
    Final >= Min, Final =< Max, !.

% 2) Para un pedido: oficina, hora, minutos, forma de cobro e importe final.
regla2(NroPedido, Oficina, Hora, Minutos, Cobro, Final) :-
    pedido(NroPedido, Interno, hora_exacta(Hora, Minutos), _, _, CodCobro),
    oficina(Interno, Oficina, _),
    recargo(CodCobro, Cobro, _),
    importe_final(NroPedido, Final).

% 3) Oficinas (sin repetir) con algún pedido de más de N artículos.
regla3(N, Oficinas) :-
    findall(Oficina,
            ( pedido(_, Interno, _, Articulos, _, _),
              length(Articulos, Cantidad),
              Cantidad > N,
              oficina(Interno, Oficina, _) ),
            Lista),
    list_to_set(Lista, Oficinas).
