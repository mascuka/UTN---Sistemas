:- encoding(utf8).
% Paradigmas de Programación · 2º parcial · Tema 2.1 (2022)
% Paradigma lógico: funciones de un cine en la semana del 25 de mayo.

% función(CodFuncion, CodPelicula, fecha(Dia, Mes, Anio), ButacasNoVendidas, Tarifa, CodSala)
función(fun1, peli3, fecha(21, 5, 2022), [12, 20, 30], 200, sal1).
función(fun2, peli1, fecha(21, 5, 2022), [1, 10], 220, sal2).
función(fun3, peli1, fecha(22, 5, 2022), [2, 12, 14, 20, 23], 180, sal3).
función(fun4, peli2, fecha(22, 5, 2022), [], 220, sal4).
función(fun5, peli3, fecha(23, 5, 2022), [20, 21, 25], 150, sal1).
función(fun6, peli2, fecha(23, 5, 2022), [30, 31], 180, sal2).
función(fun7, peli2, fecha(24, 5, 2022), [4, 18, 19, 30, 33], 220, sal1).
función(fun8, peli1, fecha(25, 5, 2022), [], 300, sal2).
función(fun9, peli2, fecha(25, 5, 2022), [], 300, sal3).
función(fun10, peli1, fecha(25, 5, 2022), [], 300, sal4).

% sala(CodSala, Descripcion, Proyector3D, Capacidad)
sala(sal1, 'Sala 1 - 3D - 50', si, 50).
sala(sal2, 'Sala 2 – común - 40', no, 40).
sala(sal3, 'Sala 3 – común - 30', no, 30).
sala(sal4, 'Sala 4 - 3D - 40', si, 40).

% película(CodPelicula, Titulo, AnioFilmacion)
película(peli1, 'La Dama y el Vagabundo', 1997).
película(peli2, '100 Dálmatas', 2001).
película(peli3, 'Pluto y sus Amigos', 2019).
película(peli4, 'Aristoperros', 2020).

% 1) Si el 25/05/2022 se proyectó alguna de las dos películas.
regla1(Peli1, Peli2) :-
    ( función(_, Peli1, fecha(25, 5, 2022), _, _, _)
    ; función(_, Peli2, fecha(25, 5, 2022), _, _, _) ), !.

% 2) Título de la película y descripción de la sala de una función.
regla2(CodFuncion, Titulo, Sala) :-
    función(CodFuncion, CodPelicula, _, _, _, CodSala),
    película(CodPelicula, Titulo, _),
    sala(CodSala, Sala, _, _).

% 3) Funciones en las que quedaron sin vender N butacas o más.
regla3(N, Funciones) :-
    findall(CodFuncion,
            ( función(CodFuncion, _, _, NoVendidas, _, _),
              length(NoVendidas, Cantidad),
              Cantidad >= N ),
            Funciones).
