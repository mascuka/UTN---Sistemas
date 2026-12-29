#!/bin/bash
# TP3 · Shell script integrador: reportes de memoria RAM
# a) genera un reporte de la RAM, un registro por cada minuto que falta para terminar la hora vigente
# b) muestra el último reporte, de a 10 líneas por página
# c) muestra el uso de disco de ~/reportes_ram y la cantidad de archivos, y sale con ENTER

dir=~/reportes_ram
if test ! -d "$dir"
then
    mkdir "$dir"
fi

op=x
until test "$op" = c
do
    echo "a) Generar reporte de memoria RAM en hora vigente"
    echo "b) Mostrar último reporte generado"
    echo "c) Salir"
    echo -n "Opción: "
    read op
    case $op in
    a)  archivo="$dir/reporte_$(date +%Y_%m_%d_%H_%M)"
        touch "$archivo"
        restantes=$(expr 59 - $(date +%M))
        registros=0
        while test $registros -lt $restantes
        do
            sleep $(expr 60 - $(date +%S))          # espera a que empiece el minuto siguiente
            memoria=$(free -k -w | grep "^Mem:" | tr -s " " | cut -d" " -f2,3,4,6,7)
            set -- $memoria                       # $1 total, $2 usada, $3 libre, $4 búfer, $5 caché
            echo "$(date +%H:%M):$1:$2:$3:$(expr $4 + $5)" >> "$archivo"
            registros=$(expr $registros + 1)
        done
        echo "Terminó la carga de $archivo: $registros registro(s)" ;;
    b)  ultimo=$(ls "$dir" | tail -1)
        if test -z "$ultimo"
        then
            echo "Todavía no se generó ningún reporte"
        else
            more -10 "$dir/$ultimo"
        fi ;;
    c)  du -sh "$dir"
        echo "Archivos: $(ls "$dir" | wc -l)"
        echo -n "Presione ENTER para salir"
        read enter ;;
    *)  echo "Opción incorrecta" ;;
    esac
done
