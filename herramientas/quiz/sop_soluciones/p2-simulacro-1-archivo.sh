#!/bin/bash
# Simulacro del 2º parcial (laboratorio) · pregunta 1
# a) lee un texto  b) lee el nombre de un archivo  c) lo crea en el directorio de conexión con ese texto
# d) informa si se pudo crear, con órdenes condicionales (&& y ||)

echo "Ingrese un texto:"
read texto
echo "Ingrese el nombre del archivo a crear:"
read nombre

echo "$texto" > ~/"$nombre" && echo "Se creó el archivo ~/$nombre" || echo "No se pudo crear el archivo ~/$nombre"
