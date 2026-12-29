:- encoding(utf8).
% Paradigmas de Programación · Trabajo práctico 3 (2024): programación lógica
% Fábrica de alfajores: tipos, ingredientes extras y ciclos de producción.

% A) Hechos
% tipo_alfajor(Codigo, Descripcion, PesoPromedioGramos, PrecioVentaPorKg)
tipo_alfajor('MT', 'maicena tradicional', 250.0, 35000.0).
tipo_alfajor('TDL', 'triple de dulce de leche con glasé', 350.0, 48000.0).
tipo_alfajor('DDL', 'doble de dulce de leche con cobertura', 280.0, 32000.0).
tipo_alfajor('DM', 'doble de membrillo con glasé', 220.0, 25000.0).

% ingrediente_extra(Codigo, Descripcion)
ingrediente_extra('A', 'Aceite vegetal').
ingrediente_extra('D', 'Dulce de leche').
ingrediente_extra('E', 'Endulzante').
ingrediente_extra('F', 'Fécula de maíz').
ingrediente_extra('V', 'Esencia de vainilla').

% ciclo(Codigo, TipoAlfajor, IngredientesExtras, fecha(Dia, Mes, Anio), Kilogramos)
ciclo(1, 'MT', ['A', 'D', 'F'], fecha(10, 5, 2024), 320.0).
ciclo(2, 'TDL', [], fecha(10, 5, 2024), 300.0).
ciclo(3, 'DDL', [], fecha(12, 5, 2024), 480.0).
ciclo(4, 'DM', ['D', 'V'], fecha(12, 5, 2024), 310.0).
ciclo(5, 'MT', ['E', 'F'], fecha(13, 5, 2024), 180.0).
ciclo(6, 'TDL', ['D', 'E'], fecha(13, 5, 2024), 260.0).
ciclo(7, 'DDL', [], fecha(15, 5, 2024), 290.0).
ciclo(8, 'DM', [], fecha(15, 5, 2024), 420.0).
ciclo(9, 'MT', ['D', 'E', 'F'], fecha(16, 5, 2024), 330.0).
ciclo(10, 'TDL', ['A', 'D', 'E', 'V'], fecha(16, 5, 2024), 400.0).

% B) Reglas
% 1) Unidades aproximadas de un ciclo: CAPUA = CKAOP // (PPGUA / 1000).
regla1(Codigo, Unidades) :-
    ciclo(Codigo, Tipo, _, _, Kilos),
    tipo_alfajor(Tipo, _, Peso, _),
    Unidades is truncate(Kilos / (Peso / 1000)).

% 2) Descripción del alfajor, día, mes y unidades aproximadas de un ciclo.
regla2(Codigo, Descripcion, Dia, Mes, Unidades) :-
    ciclo(Codigo, Tipo, _, fecha(Dia, Mes, _), _),
    tipo_alfajor(Tipo, Descripcion, _, _),
    regla1(Codigo, Unidades).

% 3) Si hubo algún ciclo sin ingredientes extras o con más de 1500 unidades.
regla3 :-
    ciclo(Codigo, _, Extras, _, _),
    ( Extras == [] ; regla1(Codigo, Unidades), Unidades > 1500 ), !.

% 4) Importe de venta de un ciclo: kilos × precio por kilo.
regla4(Codigo, Importe) :-
    ciclo(Codigo, Tipo, _, _, Kilos),
    tipo_alfajor(Tipo, _, _, PrecioKg),
    Importe is Kilos * PrecioKg.

% 5) Importe acumulado de todos los ciclos de un tipo de alfajor.
regla5(Tipo, Total) :-
    findall(Importe, ( ciclo(Codigo, Tipo, _, _, _), regla4(Codigo, Importe) ), Importes),
    sum_list(Importes, Total).

% 6) Lista de tuplas (descripción, ganancia acumulada) de los 4 tipos.
regla6(Lista) :-
    findall((Descripcion, Total), ( tipo_alfajor(Tipo, Descripcion, _, _), regla5(Tipo, Total) ), Lista).

% Recuperatorio
% 7) Ciclos de un tipo de alfajor con más de 200 kg.
regla7(Tipo, Ciclos) :-
    findall(Codigo, ( ciclo(Codigo, Tipo, _, _, Kilos), Kilos > 200 ), Ciclos).

% 8) Cuántos ciclos de un tipo usaron dulce de leche ('D').
regla8(Tipo, Cantidad) :-
    findall(Codigo, ( ciclo(Codigo, Tipo, Extras, _, _), member('D', Extras) ), Ciclos),
    length(Ciclos, Cantidad).
