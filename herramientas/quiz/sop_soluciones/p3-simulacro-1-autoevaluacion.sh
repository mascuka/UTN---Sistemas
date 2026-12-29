#!/bin/bash
# Simulacro del 3º parcial (laboratorio) · pregunta 1: shell script de autoevaluación final
# Uso: ./p3-simulacro-1-autoevaluacion.sh [directorio ...]

op=x
until test "$op" = d
do
    echo "a) Cantidad de archivos regulares de cada directorio recibido"
    echo "b) Porcentaje de pares e impares de n números"
    echo "c) Última línea de cada archivo regular de un directorio"
    echo "d) Salir"
    echo -n "Opción: "
    read op
    case $op in
    a)  if test $# -eq 0
        then
            echo "No se recibió ningún argumento posicional"
        else
            hubo=0
            for arg in "$@"
            do
                if test -d "$arg"
                then
                    cant=$(find "$arg" -maxdepth 1 -type f | wc -l)
                    echo "$arg: $cant archivo(s) regular(es)"
                    hubo=1
                fi
            done
            if test $hubo -eq 0
            then
                echo "Ninguno de los argumentos es un directorio válido"
            fi
        fi ;;
    b)  n=0
        until test "$n" -gt 0 2> /dev/null
        do
            echo -n "¿Cuántos números va a ingresar? (mayor que 0): "
            read n
        done
        pares=0
        i=1
        while test $i -le $n
        do
            echo -n "Número $i: "
            read num
            if test $(expr $num % 2) -eq 0
            then
                pares=$(expr $pares + 1)
            fi
            i=$(expr $i + 1)
        done
        impares=$(expr $n - $pares)
        echo "Pares: $(expr $pares \* 100 / $n) %"
        echo "Impares: $(expr $impares \* 100 / $n) %" ;;
    c)  echo -n "Ruta del directorio: "
        read dir
        while test ! -d "$dir"
        do
            echo -n "No es un directorio válido. Ruta del directorio: "
            read dir
        done
        for archivo in "$dir"/*
        do
            if test -f "$archivo"
            then
                echo "$archivo: $(tail -1 "$archivo")"
            fi
        done ;;
    d)  echo "Fin" ;;
    *)  echo "Opción incorrecta" ;;
    esac
done
