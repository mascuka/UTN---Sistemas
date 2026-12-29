#!/bin/bash
# 3º parcial 2024 (laboratorio): cantidad de directorios recibidos y uso de disco de /etc
# Uso: ./p3-2024-directorios-y-etc.sh [ruta1 ruta2 ...]
op=""
until test "$op" = "C"
do
    echo -e "\nMenú de opciones: "
    echo "A) Cantidad de directorios recibidos como argumentos posicionales."
    echo "B) Espacio estimado de uso de disco del directorio /etc."
    echo "C) Salir."
    echo "Ingrese su opción: "
    read op
    case $op in
    A)  if test $# -eq 0
        then
            echo "No se recibió ningún argumento posicional."
        else
            cant=0
            for arg in "$@"
            do
                if test -d "$arg"
                then
                    cant=$(expr $cant + 1)
                fi
            done
            echo "Directorios existentes recibidos: $cant (de $# argumentos)."
        fi ;;
    B)  total=$(du -s /etc 2> /dev/null | cut -f1)
        echo "Espacio estimado de uso de disco de /etc: $total (bloques de 1 KB)" ;;
    C)  echo "Fin del programa." ;;
    *)  echo "Opción incorrecta." ;;
    esac
done
