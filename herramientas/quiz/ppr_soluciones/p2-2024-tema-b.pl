:- encoding(utf8).
% Paradigmas de Programación · 2º parcial práctico 2024 · Turno 2 · Tema B
% Paradigma lógico: órdenes de producción de calzado.

% zapato(CodZapato, Denominacion, Stock, PrecioUnitario, CodMaterial, Depositos)
zapato('Z0001', 'Zapatillas deportivas', 500, 80, 1, ['Deposito1', 'Deposito2']).
zapato('Z0002', 'Zapatos de cuero', 300, 120, 2, ['Deposito3']).
zapato('Z0003', 'Sandalias', 450, 65, 1, ['Deposito2', 'Deposito3']).
zapato('Z0004', 'Botas de invierno', 200, 150, 3, ['Deposito1', 'Deposito3']).

% orden_produccion(CodOrden, CodZapato, Responsable, fecha(Dia, Mes, Anio), CantidadAProducir, CantidadDefectuosos)
orden_produccion('OP001', 'Z0002', 'Lopez Maria', fecha(15, 03, 2024), 100, 0).
orden_produccion('OP002', 'Z0003', 'Gomez Pedro', fecha(02, 04, 2024), 250, 15).
orden_produccion('OP003', 'Z0001', 'Diaz Ana', fecha(10, 05, 2024), 300, 5).
orden_produccion('OP004', 'Z0004', 'Perez Juan', fecha(22, 05, 2024), 120, 0).

% material(CodMaterial, Descripcion)
material(1, 'Cuero').
material(2, 'Tela').
material(3, 'Goma').

% 1) Por cada orden de producción de un zapato con stock mayor a 300:
%    código, denominación, material, stock, precio unitario y precio total (precio unitario × stock).
regla1(CodZapato, Denominacion, Material, Stock, PrecioUnitario, PrecioTotal) :-
    zapato(CodZapato, Denominacion, Stock, PrecioUnitario, CodMaterial, _),
    Stock > 300,
    orden_produccion(_, CodZapato, _, _, _, _),
    material(CodMaterial, Material),
    PrecioTotal is PrecioUnitario * Stock.

% 2) Los zapatos que no son de cuero y están guardados en el depósito pedido.
regla2(Deposito, Lista) :-
    findall(Denominacion,
            ( zapato(_, Denominacion, _, _, CodMaterial, Depositos),
              material(CodMaterial, Material),
              Material \== 'Cuero',
              member(Deposito, Depositos) ),
            Lista).
