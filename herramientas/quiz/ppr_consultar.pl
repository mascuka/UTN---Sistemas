:- initialization(main, main).
main :-
    current_prolog_flag(argv, [Arch|Qs]),
    load_files(Arch, [silent(true)]),
    forall(member(Q, Qs), consulta(Q)).
consulta(Q) :-
    term_string(T, Q, [variable_names(Vs)]),
    format("?- ~w.~n", [Q]),
    findall(Vs, call(T), Sols),
    (   Sols == [] -> writeln('false.')
    ;   Vs == [] -> writeln('true.')
    ;   mostrar(Sols)
    ),
    nl.
mostrar([S]) :- !, ligaduras(S), writeln('.').
mostrar([S|R]) :- ligaduras(S), writeln(' ;'), mostrar(R).
ligaduras([N=V]) :- !, format("~w = ~W", [N, V, [quoted(true), spacing(next_argument)]]).
ligaduras([N=V|R]) :- format("~w = ~W,~n", [N, V, [quoted(true), spacing(next_argument)]]), ligaduras(R).
