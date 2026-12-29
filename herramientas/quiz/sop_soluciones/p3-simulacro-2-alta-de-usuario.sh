#!/bin/bash
# Simulacro del 3º parcial (laboratorio) · pregunta 2
# Uso (como root, para poder dar de alta al usuario): ./p3-simulacro-2-alta-de-usuario.sh [directorio]

op=x
until test "$op" = d
do
    echo "a) Porcentaje de archivos regulares del directorio recibido"
    echo "b) Dar de alta un usuario"
    echo "c) Uso estimado de disco del directorio"
    echo "d) Salir"
    echo -n "Opción: "
    read op
    case $op in
    a)  if test $# -eq 0
        then
            echo "No se recibió ningún parámetro posicional"
        elif test ! -d "$1"
        then
            echo "$1 no es un directorio válido"
        else
            total=$(ls -A "$1" | wc -l)
            regulares=$(find "$1" -maxdepth 1 -type f | wc -l)
            if test $total -eq 0
            then
                echo "El directorio está vacío"
            else
                echo "Archivos regulares: $(expr $regulares \* 100 / $total) %"
            fi
        fi ;;
    b)  echo -n "Nombre del usuario: "
        read usuario
        while cut -d: -f1 /etc/passwd | grep -q "^$usuario$"
        do
            echo -n "El usuario ya existe. Ingrese otro nombre: "
            read usuario
        done
        useradd -s /bin/bash "$usuario" && echo "Se dio de alta al usuario $usuario" || echo "No se pudo dar de alta al usuario $usuario" ;;
    c)  dir=$1
        while test ! -d "$dir"
        do
            echo -n "Ingrese un directorio válido: "
            read dir
        done
        du -sh "$dir" | cut -f1 ;;
    d)  echo "Fin" ;;
    *)  echo "Opción incorrecta" ;;
    esac
done
