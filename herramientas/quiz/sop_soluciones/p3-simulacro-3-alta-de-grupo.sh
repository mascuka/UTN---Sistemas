#!/bin/bash
# Simulacro del 3º parcial (laboratorio) · pregunta 3
# Uso (como root, para poder crear el grupo): ./p3-simulacro-3-alta-de-grupo.sh [ruta ...]

op=x
until test "$op" = d
do
    echo "a) Cantidad de rutas a archivos regulares recibidas"
    echo "b) Dar de alta un grupo"
    echo "c) i-nodos de cada sistema de archivos montado"
    echo "d) Salir"
    echo -n "Opción: "
    read op
    case $op in
    a)  cant=0
        for ruta in "$@"
        do
            if test -f "$ruta"
            then
                cant=$(expr $cant + 1)
            fi
        done
        echo "Rutas a archivos regulares: $cant" ;;
    b)  echo -n "Nombre del grupo: "
        read grupo
        while cut -d: -f1 /etc/group | grep -q "^$grupo$"
        do
            echo -n "El grupo ya existe. Ingrese otro nombre: "
            read grupo
        done
        groupadd "$grupo" && gpasswd -a $(whoami) "$grupo" ;;
    c)  df -i | tr -s " " | cut -d" " -f3,4,5,6 ;;
    d)  echo "Fin" ;;
    *)  echo "Opción incorrecta" ;;
    esac
done
