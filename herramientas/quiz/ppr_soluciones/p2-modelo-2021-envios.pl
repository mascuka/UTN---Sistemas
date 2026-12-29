:- encoding(utf8).
% Paradigmas de Programación · 2º parcial · Tema 2.1 (2021)
% Paradigma lógico: envíos a domicilio de un restaurante.

% envío(NroPedido, DniRepartidor, fecha(Dia, Mes, Anio), Articulos, Zona)
envío(1, '20.000.000', fecha(21, 5, 2021), ['A', 'B', 'C'], 'Norte').
envío(2, '15.000.000', fecha(21, 5, 2021), ['B', 'E'], 'Sur').
envío(3, '14.000.000', fecha(22, 5, 2021), ['A', 'B', 'C', 'D', 'E'], 'Centro').
envío(4, '20.000.000', fecha(22, 5, 2021), ['A'], 'Norte').
envío(5, '12.000.000', fecha(23, 5, 2021), ['C', 'D', 'E'], 'Sur').
envío(6, '15.000.000', fecha(23, 5, 2021), ['B', 'D'], 'Centro').

% repartidor(Dni, Nombre, Apellido)
repartidor('14.000.000', 'Atina', 'Chávez').
repartidor('12.000.000', 'Thovo', 'Chávez').
repartidor('15.000.000', 'Lara', 'Pointer').
repartidor('20.000.000', 'Nico', 'Pastore').

% tarifa_por_unidad(Zona, Tarifa)
tarifa_por_unidad('Norte', 20).
tarifa_por_unidad('Sur', 30).
tarifa_por_unidad('Centro', 10).

% 1) Si hubo algún envío a la zona Norte ese día y mes.
regla1(Dia, Mes) :-
    envío(_, _, fecha(Dia, Mes, _), _, 'Norte'), !.

% 2) Envíos con tarifa por unidad mayor o igual al mínimo: número, repartidor, zona y tarifa.
regla2(Minimo, Nro, Nombre, Apellido, Zona, Tarifa) :-
    envío(Nro, Dni, _, _, Zona),
    tarifa_por_unidad(Zona, Tarifa),
    Tarifa >= Minimo,
    repartidor(Dni, Nombre, Apellido).

% 3) Los importes de los envíos de un repartidor (artículos × tarifa de la zona).
regla3(Dni, Importes) :-
    findall(Importe,
            ( envío(_, Dni, _, Articulos, Zona),
              length(Articulos, Cantidad),
              tarifa_por_unidad(Zona, Tarifa),
              Importe is Cantidad * Tarifa ),
            Importes).
