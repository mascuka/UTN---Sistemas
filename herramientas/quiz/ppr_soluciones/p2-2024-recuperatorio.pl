:- encoding(utf8).
% Paradigmas de Programación · Recuperatorio del 2º parcial práctico · 24/07/2024
% Paradigma lógico: excursiones y sus coordinadores.

% excursion(NroExcursion, DniCoordinador, fecha(Dia, Mes, Anio), Servicios, CodCategoria)
excursion(1, '20.000.000', fecha(1, 5, 2024), ['A', 'B', 'C'], 1).
excursion(2, '15.000.000', fecha(1, 5, 2024), ['B', 'E'], 1).
excursion(3, '8.000.000', fecha(2, 5, 2024), ['A', 'B', 'C', 'D', 'E'], 2).
excursion(4, '20.000.000', fecha(3, 5, 2024), ['A'], 1).
excursion(5, '12.000.000', fecha(3, 5, 2024), ['C', 'D', 'E'], 3).
excursion(6, '15.000.000', fecha(3, 5, 2024), ['B', 'D'], 1).

% coordinador(Dni, Nombre, Apellido)
coordinador('8.000.000', 'Emilia', 'Carbo').
coordinador('12.000.000', 'Dario', 'Luna').
coordinador('15.000.000', 'Mel', 'Asani').
coordinador('20.000.000', 'Alex', 'Pra').

% categoria(CodCategoria, Descripcion)
categoria(1, 'coordinador corporativo').
categoria(2, 'coordinador internacional').
categoria(3, 'coordinador de grupos').

% 1) Excursiones de los días 1 o 2 de mayo de 2024: el mes y el año se fijan en la fecha
%    y el día se filtra con un or, así no entra ningún otro día aunque se agreguen hechos.
regla1(Nro, Nombre, Apellido, DescCategoria) :-
    excursion(Nro, Dni, fecha(Dia, 5, 2024), _, CodCategoria),
    ( Dia =:= 1 ; Dia =:= 2 ),
    coordinador(Dni, Nombre, Apellido),
    categoria(CodCategoria, DescCategoria).

% 2) Apellidos (sin repetir) de los coordinadores con alguna excursión de 3 o más servicios.
regla2(Lista) :-
    findall(Apellido,
            ( excursion(_, Dni, _, Servicios, _),
              length(Servicios, Cantidad),
              Cantidad >= 3,
              coordinador(Dni, _, Apellido) ),
            Apellidos),
    list_to_set(Apellidos, Lista).
