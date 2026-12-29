:- encoding(utf8).
% Paradigmas de Programación · Recuperatorio del 2º parcial práctico · 04/07/2018
% Paradigma lógico: usuarios y descargas de un sitio.

% hoy(Dia, Mes, Anio)
hoy(30, 06, 2018).

% usuario(Codigo, trial(Nombre, fecha(Dia, Mes, Anio))) o usuario(Codigo, premium(Nombre, CuotaMensual))
usuario(2, trial(guille, fecha(10, 06, 2012))).
usuario(3, trial(luis, fecha(29, 04, 2013))).
usuario(4, trial(carlos, fecha(12, 06, 2013))).
usuario(5, premium(mario, 10000)).

% descarga(NombreUsuario, CodigoDescarga)
descarga(guille, xdx456).
descarga(carlos, hty459).
descarga(mario, hgt111).
descarga(guille, hgt111).
descarga(luis, fds159).
descarga(mario, hpp822).

% archivo(CodigoDescarga, TamanioMB, Categoria)
archivo(xdx456, 20, musica).
archivo(hty459, 45, libro).
archivo(hgt111, 72, libro).
archivo(hpp822, 5000, pelicula).
archivo(fds159, 30, musica).

% 1) Usuarios trial registrados en lo que va del mes: mismo mes y año que hoy, hasta hoy.
regla1(Nombres) :-
    hoy(DiaHoy, Mes, Anio),
    findall(Nombre,
            ( usuario(_, trial(Nombre, fecha(Dia, Mes, Anio))), Dia =< DiaHoy ),
            Nombres).

% 2) Cuántas descargas pasaron los 300 MB.
regla2(Cantidad) :-
    findall(Cod, ( descarga(_, Cod), archivo(Cod, Tamanio, _), Tamanio > 300 ), Lista),
    length(Lista, Cantidad).

% El nombre de un usuario, sea trial o premium.
nombre(Codigo, Nombre) :- usuario(Codigo, trial(Nombre, _)).
nombre(Codigo, Nombre) :- usuario(Codigo, premium(Nombre, _)).

% 3) Si el usuario bajó al menos un libro.
regla3(Codigo) :-
    nombre(Codigo, Nombre),
    descarga(Nombre, Cod),
    archivo(Cod, _, libro), !.
