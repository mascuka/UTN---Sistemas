#!/usr/bin/env python3
"""Sistemas Operativos (15): los apuntes armados para practicar, en PDF.
  · Un machete de comandos por parcial (lo que se da en las clases prácticas y se toma en el laboratorio, con las
    opciones que aparecen en los cuestionarios): reemplaza las diapositivas de las clases 1 a 32, que son muchas y dicen
    lo mismo, y el mapa mental de comandos del 2º parcial.
  · Los TP resueltos: TP1 (instalación de Ubuntu en VirtualBox, comandos y gestores de paquetes) y TP3 (shell script de
    reportes de memoria RAM, con el código de sop_soluciones/ y un ejemplo de ejecución). Sin nombres del grupo: las
    capturas del informe original mostraban el usuario de un integrante, así que se pasan en limpio.
Desde la raíz:  python3 herramientas/quiz/sop_apuntes.py
"""
import html, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import aco  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'sistemas-operativos')
SOL = os.path.join(AQUI, 'sop_soluciones')
E = lambda s: html.escape(s, quote=False)

CSS = """
@page { size: A4; margin: 13mm 13mm 16mm; }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 8.6pt; line-height: 1.36; color: #1f2328; margin: 0; }
h1 { font-size: 15pt; margin: 0 0 1pt; color: #0f3d66; }
.sub { color: #57606a; font-size: 8.6pt; margin: 0 0 8pt; border-bottom: 1.2pt solid #0f3d66; padding-bottom: 5pt; }
h2 { font-size: 10.6pt; color: #fff; background: #0f3d66; padding: 2.5pt 7pt; margin: 10pt 0 4pt; border-radius: 2pt; break-after: avoid; }
h3 { font-size: 9.4pt; color: #0f3d66; margin: 7pt 0 2pt; break-after: avoid; }
p { margin: 2pt 0 4pt; }
table { border-collapse: collapse; width: 100%; margin: 2pt 0 5pt; }
td, th { border: .6pt solid #c9d1d9; padding: 2pt 4pt; vertical-align: top; text-align: left; }
th { background: #eef3f8; font-size: 8pt; }
tr { break-inside: avoid; }
td.c { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; white-space: pre-wrap; width: 33%; color: #0b3b2e; }
td.e { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.6pt; white-space: pre-wrap; width: 32%; color: #333; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; background: #f1f4f8; padding: 0 2pt; border-radius: 1.5pt; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.7pt; line-height: 1.3; background: #f6f8fa; border: .6pt solid #d0d7de; padding: 4pt 6pt;
  margin: 2pt 0 6pt; white-space: pre-wrap; break-inside: avoid; }
pre.term { background: #300a24; color: #f2f2f2; border: none; }
pre.term b { color: #8ae234; } pre.term i { color: #729fcf; font-style: normal; font-weight: 700; } pre.term .tec { color: #fbbf24; font-weight: 700; }
.dato { background: #fff8c5; border-left: 3pt solid #d4a72c; padding: 3pt 6pt; margin: 4pt 0 6pt; break-inside: avoid; }
.dos { columns: 2; column-gap: 12pt; } .dos > * { break-inside: avoid; }
ul { margin: 1pt 0 4pt 14pt; padding: 0; } li { margin: 1pt 0; }
.consigna { border: .8pt solid #0f3d66; border-radius: 3pt; padding: 5pt 8pt; margin: 4pt 0 8pt; background: #f8fbff; }
"""


def tabla(filas, cab=('Comando', 'Para qué', 'Ejemplo')):
    h = '<table><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        c, q = f[0], f[1]
        ej = f[2] if len(f) > 2 else ''
        h += f'<tr><td class="c">{E(c)}</td><td>{q}</td><td class="e">{E(ej)}</td></tr>'
    return h + '</table>'


def doc(titulo, sub, cuerpo):
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<h1>{titulo}</h1><div class="sub">{sub}</div>{cuerpo}</body></html>')


# ═════════════════════════════ 1º parcial ═════════════════════════════
C1 = ''.join([
    '<h2>Rutas y directorios</h2>',
    '<p><b>Absoluta</b>: empieza en <code>/</code> (<code>/home/alumno/dir1</code>). <b>Relativa</b>: desde donde estoy; <code>.</code> es el actual, '
    '<code>..</code> el de arriba y <code>~</code> el directorio de conexión (home). Para subir n niveles: <code>../</code> n veces '
    '(desde <code>~/dir1/sdir1/ssdir1</code> hasta <code>/</code> son 5: ssdir1, sdir1, dir1, alumno, home).</p>',
    tabla([
        ('pwd', 'Muestra la ruta absoluta del directorio actual.'),
        ('cd dir · cd · cd .. · cd -', 'Cambia de directorio; solo, va al home; <code>cd -</code> vuelve al anterior.', 'cd ~/dir1/sdir1'),
        ('ls -l -a -i -R -1 -d', 'Lista: <b>-l</b> largo (permisos, enlaces, dueño, grupo, tamaño, fecha), <b>-a</b> ocultos, <b>-i</b> i-nodo, '
         '<b>-R</b> recursivo, <b>-1</b> un nombre por renglón, <b>-d</b> el directorio y no su contenido.', 'ls -li /bin\nls -R ~/'),
        ('mkdir -p', 'Crea directorios. Sin <b>-p</b> el padre tiene que existir; con <b>-p</b> crea los intermedios.', 'mkdir -p dir2/sdir2/ssdir2'),
        ('rmdir · rm -r -i -f', '<b>rmdir</b> borra directorios vacíos; <b>rm -r</b> borra con todo lo de adentro; <b>-i</b> pide confirmación.', 'rm -i ~/dir1/archivo'),
        ('cp -r -i origen destino', 'Copia (con <b>-r</b>, directorios enteros). Si el destino es un directorio, la copia queda adentro con el mismo nombre.', 'cp ../../../comandos ./comandos2'),
        ('mv origen destino', 'Mueve o renombra (mismo i-nodo si queda en el mismo sistema de archivos).', 'mv archi_* ~/backup'),
        ('touch archivo', 'Crea un archivo vacío o actualiza su fecha.'),
    ]),
    '<h2>Ver el contenido</h2>',
    tabla([
        ('cat archivo…', 'Muestra (y concatena) archivos.', 'cat par_* > restaurado'),
        ('more -N · more +N', 'Pagina: <b>-N</b> renglones por página; <b>+N</b> empieza en el renglón N. Espacio avanza una página, Enter un renglón, q sale.', 'more -10 /etc/passwd'),
        ('head -N · tail -N · tail +N', 'Los primeros N renglones · los últimos N · desde el renglón N hasta el final.', 'head -4 f | tail -2   (3º y 4º)'),
        ('wc -l -w -c', 'Cuenta renglones, palabras y bytes.', 'ls -1 /bin | wc -l'),
        ('file archivo', 'Dice qué tipo de contenido tiene.'),
    ]),
    '<h2>Enlaces e i-nodos</h2>',
    '<p>Cada archivo es un <b>i-nodo</b> (permisos, dueño, tamaño, bloques); el nombre es solo una entrada de directorio que apunta a él.</p>',
    tabla([
        ('ln origen enlace', '<b>Enlace duro</b>: otra entrada al mismo i-nodo (mismo número en <code>ls -i</code>, sube el contador de enlaces). '
         'No sirve entre sistemas de archivos ni para directorios. El archivo existe mientras quede algún enlace.', 'ln ./file1 ../dir2/sdir2/file1_duro'),
        ('ln -s destino enlace', '<b>Enlace simbólico</b>: un archivo nuevo (tipo <code>l</code>, otro i-nodo) que guarda la <b>ruta</b>. Si se borra el original queda roto. '
         'Una ruta relativa se interpreta <b>desde el directorio donde queda el enlace</b>.', 'cd ~/dir1\nln -s ../../dir1/file1 ../dir2/sdir2/file1_simb'),
        ('find ~ -inum N | wc -l', 'Cuántos enlaces duros tiene el i-nodo N (debajo del home).'),
    ]),
    '<h2>Redirecciones y tuberías</h2>',
    tabla([
        ('> · 1>', 'La salida estándar a un archivo; <b>pisa</b> lo que tenía.', 'cat ./archi_* > ./restaurado'),
        ('>>', 'La salida estándar al <b>final</b> del archivo.', 'date >> restaurado'),
        ('< · 0<', 'La entrada estándar desde un archivo (para comandos que solo leen la entrada, como <b>tr</b>).', 'tr -s "-" " " 0< ~/mundiales'),
        ('2> · 2>> · 2>&1 · &>', 'Los errores a un archivo · los errores al mismo lugar que la salida · las dos cosas.', 'find / -name x 2> /dev/null'),
        ('c1 | c2', 'Tubería: la salida de c1 es la entrada de c2.', 'ls -l /dev | grep "^b"'),
        ('tee archivo', 'Muestra y además guarda lo que le llega.', 'ls | tee lista'),
    ]),
    '<h2>Filtros</h2>',
    tabla([
        ('grep "patrón" · egrep', 'Renglones que cumplen el patrón. <b>-v</b> los que no, <b>-c</b> cuenta, <b>-n</b> número de renglón, <b>-i</b> sin distinguir mayúsculas.', 'grep "^m.[k,s]"'),
        ('sort -t"sep" -kN -n -r -u', 'Ordena: <b>-t</b> separador, <b>-k</b> campo, <b>-n</b> numérico, <b>-r</b> de mayor a menor, <b>-u</b> sin repetidos.', 'sort -t"-" -k1nr ~/mundiales'),
        ('cut -d"sep" -fN · cut -cN-M', 'Corta campos (<b>-d</b> separador, <b>-f</b> campos) o caracteres (<b>-c</b>).', 'cut -d"-" -f3\ncut -d: -f1,3 /etc/passwd'),
        ('tr "a" "b" · tr -s · tr -d', 'Reemplaza caracteres, <b>-s</b> junta repetidos, <b>-d</b> borra. Solo lee la entrada estándar.', 'tr -s " " < f\ntr "a-z" "A-Z" < f'),
        ('uniq -c', 'Quita renglones repetidos seguidos (antes, sort); <b>-c</b> los cuenta.'),
        ('diff -s f1 f2 · cmp f1 f2', 'Diferencias renglón por renglón (<b>-s</b> avisa si son idénticos) · primer byte distinto.', 'diff -s ~/parcial ~/restaurado'),
    ]),
    '<h3>Expresiones regulares de grep</h3>',
    tabla([
        ('^  $', 'Comienzo y fin del renglón.', 'grep "^b"   grep "[0-9]$"'),
        ('.', 'Un carácter cualquiera.', 'grep "^m.s"'),
        ('[abc] [a,u] [a-z] [^0-9]', 'Uno de esos caracteres · un rango · cualquiera menos esos. <code>[a,u]</code> es a, coma o u: <b>no</b> es un rango.', 'grep "^c[a,u][l,t]"'),
        ('x*', 'x repetido 0 o más veces.', 'grep "^ab*c"'),
    ], ('Símbolo', 'Significa', 'Ejemplo')),
    '<h2>Buscar archivos: find</h2>',
    '<p><code>find RUTA CRITERIOS [ACCIÓN]</code>. Busca recursivamente desde RUTA.</p>',
    tabla([
        ('-name "par_*"', 'Por nombre (con comodines entre comillas).'),
        ('-type f d l b c p', 'Regular, directorio, enlace simbólico, especial de bloque, de carácter, tubería.'),
        ('-size +0c -size -10k -size 2M', 'Tamaño mayor, menor o igual (c bytes, k KiB, M MiB).'),
        ('-inum N · -links N · -empty', 'Por i-nodo · por cantidad de enlaces · vacíos.'),
        ('-user u · -group g · -uid N · -gid N · -perm 644', 'Por dueño, grupo o permisos.'),
        ('-maxdepth 1', 'Sin bajar a los subdirectorios.'),
        ('-exec comando {} \\;', 'Aplica el comando a cada uno ({} es el archivo encontrado).', 'find ~/d -name "par_*" -size +0c -exec ls -i {} \\;'),
    ], ('Criterio', 'Qué busca', 'Ejemplo')),
    '<h2>Dividir, comprimir y respaldar</h2>',
    tabla([
        ('split -N · split -l N', 'Divide cada N renglones. El último argumento es el prefijo, con la ruta (sin prefijo: xaa, xab…).', 'split -10 ~/archivo archi_'),
        ('split -b N', 'Divide cada N bytes (100, 10k, 1m).', 'split -b 100 ~/parcial ~/d/par_'),
        ('gzip -1 … -9 archivo', 'Comprime y deja archivo.gz en el mismo lugar: <b>-1</b> el más rápido, <b>-9</b> el más chico (por defecto -6).', 'gzip -9 ~/backup/respaldo.tar'),
        ('gzip -d · gunzip archivo.gz', 'Descomprime y devuelve el original.', 'gunzip ~/backups/respaldo1.tar.gz'),
        ('zcat archivo.gz', 'Muestra el contenido sin descomprimir el archivo.'),
        ('tar cvf destino.tar archivos…', '<b>c</b> crea, <b>v</b> muestra lo que hace, <b>f</b> va seguido del .tar. Después, lo que se respalda.', 'tar cvf ~/backups/respaldo1.tar ~/dir1/a1 ~/dir1/a2'),
        ('tar tvf · tar xvf', 'Lista el contenido · extrae en el directorio actual (todo, si no se nombra nada).', 'tar xvf ~/backup/respaldo.tar'),
        ('tar czvf x.tar.gz · tar xzvf', 'Con <b>z</b>, además comprime o descomprime con gzip.'),
    ]),
    '<h2>Permisos</h2>',
    '<div class="dos"><div><p><code>ls -l</code>: <code>-rwxr-x---  2 alumno alumnos 512 jun 8 10:00 notas</code></p>'
    '<ul><li>1º carácter, el <b>tipo</b>: <code>-</code> regular, <code>d</code> directorio, <code>l</code> enlace simbólico, <code>b</code> especial de bloque '
    '(discos), <code>c</code> especial de carácter (terminales), <code>p</code> tubería, <code>s</code> socket.</li>'
    '<li>Después, de a tres: <b>u</b> dueño, <b>g</b> grupo, <b>o</b> otros (r lectura, w escritura, x ejecución).</li>'
    '<li>El número es la cantidad de enlaces duros.</li></ul></div>'
    '<div><p><b>Numérico</b>: r = 4, w = 2, x = 1 y se suman por clase: <code>chmod 754 f</code> = rwxr-xr--.</p>'
    '<p><b>Simbólico</b>: <code>chmod u+x,g-w,o=r f</code>. <b>+</b> agrega y <b>−</b> quita sin tocar lo demás; <b>=</b> deja exactamente eso en la clase nombrada '
    '(lo demás de esa clase se quita); las clases que no se nombran no cambian. <code>a</code> = todas.</p>'
    '<p><code>chown usuario[:grupo] f</code>, <code>chgrp grupo f</code>, <code>umask 022</code> (permisos que se sacan al crear: archivos 644, directorios 755).</p></div></div>',
    '<h2>Del 1º parcial 2024 (resueltos en Parciales)</h2>',
    '<pre>tr -s "-" " " 0&lt; ~/mundiales                          # reemplazar - por blanco, en pantalla\n'
    'cat ~/mundiales | sort -t"-" -k1nr | head -1 | cut -d"-" -f3    # ganador del mundial más reciente\n'
    'ls -l /dev | grep "^b" | grep "[0-9]$"                # especiales de bloque que terminan en dígito\n'
    'ls -1 /bin | grep "^m.[k,s]" | wc -l                  # 1º m, 2º cualquiera, 3º k o s\n'
    'mkdir ~/dir_splitted_files; split -b 100 ~/parcial ~/dir_splitted_files/par_\n'
    'cat ~/dir_splitted_files/par_* &gt; ~/restaurado; diff -s ~/parcial ~/restaurado</pre>',
])

# ═════════════════════════════ 2º parcial ═════════════════════════════
CRON = ('<pre>* 18 6 8 1-5 date &gt;&gt; h0                  # cada minuto de las 18, el 6 de agosto, de lunes a viernes\n'
        '1-5 18 6 8 * date &gt;&gt; h1                  # 18:01 a 18:05 del 6 de agosto\n'
        '2,5,9 18 1-15 8 5 date &gt;&gt; h2             # 18:02, 18:05 y 18:09, 1ª quincena de agosto, los viernes\n'
        '*/2 18 * 8 5-6 date &gt;&gt; h3                # cada 2 minutos de las 18, en agosto, viernes y sábados\n'
        '3-5,8,9,12,14-20 18,19 * 8-9 2-5 date &gt;&gt; h5   # esos minutos de las 18 y 19, agosto y septiembre, martes a viernes</pre>')
C2 = ''.join([
    '<h2>Procesos</h2>',
    tabla([
        ('ps · ps -e · ps -f · ps -ef', 'Procesos de la terminal · todos · formato completo (UID, PID, PPID, C, STIME, TTY, TIME, CMD) · todos y completo.', 'ps -ef | grep sleep'),
        ('ps -l', 'Formato largo: estado (S), <b>PRI</b> y <b>NI</b>.', 'ps -l'),
        ('ps aux', 'Todos, estilo BSD: %CPU, %MEM, STAT.'),
        ('pstree -p', 'El árbol de procesos (quién creó a quién), con PID.'),
        ('top', 'Procesos en tiempo real (q sale, k manda una señal, r cambia la prioridad).'),
        ('/proc/PID/', 'Sistema de archivos virtual: un directorio por proceso; <code>/proc/meminfo</code>, <code>/proc/cpuinfo</code>.'),
    ]),
    '<p>Estados en <code>ps</code>: <b>R</b> ejecutándose o listo, <b>S</b> durmiendo (espera un evento), <b>D</b> espera de E/S sin interrupción, '
    '<b>T</b> detenido (suspendido), <b>Z</b> zombi (terminó y el padre no recogió su estado).</p>',
    '<h2>Primer plano, segundo plano y señales</h2>',
    tabla([
        ('comando &', 'Lo lanza en <b>segundo plano</b>: muestra [tarea] PID y la terminal queda libre.', 'sleep 3m &'),
        ('jobs · jobs -l', 'Las tareas suspendidas y en segundo plano de esta terminal (con -l, el PID).'),
        ('fg N · fg %N', 'Trae la tarea N a <b>primer plano</b> (y la reanuda si estaba suspendida).', 'fg 1'),
        ('bg N', 'Reanuda la tarea N suspendida, en segundo plano.', 'bg 2'),
        ('Ctrl z · Ctrl c', 'Al proceso en primer plano: lo <b>suspende</b> (SIGTSTP) · lo <b>interrumpe</b> y termina (SIGINT).'),
        ('kill -SEÑAL PID · kill -SEÑAL %N', 'Manda una señal a un proceso (por PID) o a una tarea (con %). Sin señal, SIGTERM.', 'kill -19 12345\nkill -SIGKILL %3'),
        ('kill -l · killall nombre', 'Lista las señales · señal a todos los procesos con ese nombre.'),
        ('nohup comando &', 'Sigue corriendo aunque se cierre la terminal (ignora SIGHUP).'),
    ]),
    tabla([
        ('1 SIGHUP', 'Se cerró la terminal.'), ('2 SIGINT', 'Interrupción (Ctrl c). Termina.'), ('9 SIGKILL', 'Mata: no se puede ignorar.'),
        ('15 SIGTERM', 'Pide terminar (la de kill por defecto).'), ('18 SIGCONT', 'Reanuda un proceso detenido.'),
        ('19 SIGSTOP', 'Suspende: no se puede ignorar.'), ('20 SIGTSTP', 'Suspensión desde la terminal (Ctrl z).'),
    ], ('Señal', 'Qué hace')),
    '<div class="dato">Desde la <b>misma terminal</b>, con el proceso en primer plano, no se puede escribir un kill: solo Ctrl z o Ctrl c. '
    'Con el proceso en segundo plano, Ctrl z y Ctrl c no le llegan: se usa kill (con el PID o con %tarea; <code>kill -19 3</code> sería el PID 3).</div>',
    '<h2>Prioridad: nice y renice</h2>',
    '<p><b>PRI = 80 + NI</b> (lo que muestra <code>ps -l</code>). NI va de −20 (más prioridad) a 19 (menos); por defecto 0. Menor PRI = más prioridad. '
    'Bajar el NI (subir la prioridad) solo lo puede hacer root.</p>',
    tabla([
        ('nice -N comando', 'Al <b>lanzarlo</b>: NI = +N (baja la prioridad). Sin número, +10.', 'nice -15 sleep 20m &     # PRI 95'),
        ('nice --N comando', 'Al lanzarlo: NI = −N (sube la prioridad). El primer guion es el de la opción.', 'nice --10 sleep 20m &    # PRI 70'),
        ('renice +N PID', 'A un proceso que <b>ya corre</b>: NI = +N (baja la prioridad).', 'renice +10 12345         # PRI 90'),
        ('renice -N PID', 'Ya corriendo: NI = −N (sube la prioridad).', 'renice -14 12345         # PRI 66'),
    ]),
    '<h2>Líneas de órdenes</h2>',
    tabla([
        ('c1 ; c2', 'Secuenciales: c1 y después c2, sin condición.'),
        ('c1 && c2', 'c2 solo si c1 terminó bien (código 0).', 'echo "$t" > ~/f && echo Creado'),
        ('c1 || c2', 'c2 solo si c1 falló.', '... || echo "No se pudo"'),
        ('(c1 ; c2) > f', 'Grupo de órdenes: la redirección toma la salida de todos. Sin paréntesis, solo la del último.', '(date ; pwd) > ~/archivo'),
        ('c1 | c2', 'Tubería.'),
        ('echo $?', 'El código de salida del último comando (0 = bien).'),
    ]),
    '<h3>Variables y shell scripts (introducción)</h3>',
    tabla([
        ('v=valor · echo $v', 'Asignar (sin espacios alrededor del =) y usar.', 'n=5; echo "n vale $n"'),
        ('v=$(comando) · v=`comando`', 'Sustitución de comandos: guarda la salida.', 'hoy=$(date +%d/%m)'),
        ('read v', 'Lee de teclado.', 'read nombre'),
        ('export v · unset v · env · set', 'Pasa la variable al entorno (la ven los procesos hijos) · la borra · variables de entorno · todas.'),
        ('#!/bin/bash · chmod u+x s.sh · ./s.sh', 'Primer renglón del script · darle ejecución · ejecutarlo (o <code>bash s.sh</code>).'),
    ]),
    '<h2>Planificar tareas</h2>',
    tabla([
        ('sleep N[s m h]', 'Espera (temporización).', 'sleep 20m &'),
        ('at HORA · at now + 5 minutes', 'Una vez a esa hora: se escriben los comandos y se termina con Ctrl d.', 'at 18:30'),
        ('atq · atrm N · batch', 'Lista las tareas de at · borra la N · ejecuta cuando la carga del sistema es baja.'),
        ('uptime', 'Hace cuánto está encendido, usuarios y carga promedio.'),
        ('crontab archivo · crontab -e · crontab -l · crontab -r', 'Instala la tabla de tareas periódicas · la edita · la muestra · la borra.', 'crontab tareas'),
    ]),
    '<p><b>Campos de crontab</b>: <code>minuto hora día-del-mes mes día-de-la-semana comando</code> · minuto 0-59, hora 0-23, día 1-31, mes 1-12, '
    'día de la semana 0-7 (0 y 7 domingo, 1 lunes … 5 viernes, 6 sábado). <code>*</code> todos, <code>1,15</code> lista, <code>1-15</code> rango, '
    '<code>*/2</code> cada 2. Ejercicios de la clase práctica (con su resolución):</p>', CRON,
    '<div class="dato">Para el parcial, día del mes y día de la semana juntos se leen como «y» (los viernes de la primera quincena: '
    '<code>0 20 1-15 10-12 5</code>). El cron de Linux, cuando se fijan los dos, corre si se cumple cualquiera de los dos.</div>',
    '<h2>Memoria</h2>',
    tabla([
        ('free -k -m -g -h', 'Memoria física (Mem), de intercambio (Swap), compartida, búferes y caché, en KiB, MiB, GiB o legible.', 'free -m'),
        ('free -sN -cM', 'Un informe cada N segundos, M informes. El 1º sale en el segundo 0: en T segundos entran T/N + 1.', 'free -s2 -c7   # 12 s'),
        ('vmstat intervalo cantidad', 'Procesos (r, b), memoria, swap (si, so), E/S (bi, bo), sistema y CPU (us, sy, id, wa).', 'vmstat 60 5'),
        ('cat /proc/meminfo', 'MemTotal, MemFree, Buffers, Cached, SwapTotal, SwapFree…'),
        ('dmesg', 'Buffer de mensajes del núcleo (lo que detectó al arrancar).', 'dmesg | grep -i memory'),
    ]),
    '<pre class="term">$ free\n             total       used       free     shared    buffers     cached\n'
    'Mem:        961680     942316      19364          0      81268     540548\n'
    '-/+ buffers/cache:     320500     641180\nSwap:      1028088          0    1028088</pre>'
    '<p>Mem <b>used</b> incluye búferes y caché; la fila <b>-/+ buffers/cache</b> da la usada sin ellos (942316 − 81268 − 540548 = 320500) y la libre contándolos. '
    'Swap <b>total</b> es el tamaño del área de intercambio.</p>',
    '<h3>Archivo de intercambio</h3>',
    '<pre>sudo dd if=/dev/zero of=/var/file1_swap bs=256K count=2048    # tamaño = bs × count = 512 MiB\n'
    'sudo chmod 600 /var/file1_swap\nsudo mkswap /var/file1_swap        # le da formato de área de intercambio\n'
    'sudo swapon /var/file1_swap        # lo activa      ·  swapon -s  (o cat /proc/swaps) los muestra\n'
    'sudo swapoff /var/file1_swap       # lo desactiva\n'
    '# para que se monte al arrancar, en /etc/fstab:\n/var/file1_swap   none   swap   sw   0   0</pre>'
    '<p>Unidades: K = 1024 bytes (KiB), M = 1024 K (MiB), G = 1024 M. Cuentas del parcial: 256 MiB en 8192 bloques → bs = 32K; '
    '512 MiB de a 256 KiB → count = 524288 / 256 = 2048.</p>',
    '<h2>Bits especiales y atributos</h2>',
    tabla([
        ('chmod u+s · 4xxx', '<b>SUID</b>: el programa corre con los permisos del dueño (<code>/usr/bin/passwd</code>). Se ve una <b>s</b> en la x del dueño (S si no tiene x).', 'chmod 4755 prog'),
        ('chmod g+s · 2xxx', '<b>SGID</b>: corre con el grupo del archivo; en un directorio, lo que se crea adentro hereda el grupo.'),
        ('chmod o+t · 1xxx', '<b>Sticky</b>: en un directorio, cada uno solo borra lo suyo (<code>/tmp</code>). Se ve una <b>t</b>.', 'chmod 1777 compartido'),
        ('chattr +i · +a · lsattr', 'Atributos: inmutable (ni root lo modifica ni lo borra) · solo se puede agregar al final · los muestra.', 'sudo chattr +i f'),
    ]),
])

# ═════════════════════════════ 3º parcial ═════════════════════════════
C3 = ''.join([
    '<h2>Shell scripts</h2>',
    '<div class="dos"><div><h3>Variables especiales</h3>' + tabla([
        ('$0', 'Nombre del script.'), ('$1 … $9 ${10}', 'Parámetros posicionales.'), ('$#', 'Cantidad de parámetros.'),
        ('$@ · $*', 'Todos los parámetros (<code>"$@"</code>, uno por uno).'), ('$?', 'Código de salida del último comando.'),
        ('$$ · $!', 'PID del script · del último proceso en segundo plano.'), ('shift', 'Corre los parámetros: $2 pasa a $1.'),
    ], ('Variable', 'Qué tiene')) + '</div><div><h3>echo, read y expr</h3>' + tabla([
        ('echo -n "texto"', 'Sin salto de renglón al final (para pedir un dato).'),
        ('echo -e "a\\tb\\n"', 'Interpreta \\n (salto), \\t (tabulador), \\c.'),
        ('read v · read -p "msj" v', 'Lee de teclado.'),
        ('expr 3 + 4 · expr $a \\* $b', 'Cuentas enteras (con espacios); * se escapa. / da la división entera y % el resto.'),
        ('n=$(expr $n + 1)', 'Para guardar el resultado.'),
    ], ('Comando', 'Para qué')) + '</div></div>',
    '<h3>test (o [ ])</h3>',
    '<div class="dos"><div>' + tabla([
        ('-e f', 'Existe.'), ('-f f', 'Es un archivo regular.'), ('-d f', 'Es un directorio.'), ('-L f', 'Es un enlace simbólico.'),
        ('-b f · -c f · -p f', 'Especial de bloque · de carácter · tubería.'), ('-r f · -w f · -x f', 'Tiene permiso de lectura, escritura, ejecución.'),
        ('-s f', 'Existe y no está vacío.'),
    ], ('Archivos', '')) + '</div><div>' + tabla([
        ('-z "$s" · -n "$s"', 'Cadena vacía · no vacía.'), ('"$a" = "$b" · !=', 'Cadenas iguales · distintas.'),
        ('$a -eq -ne $b', 'Números iguales · distintos.'), ('-gt -ge -lt -le', 'Mayor, mayor o igual, menor, menor o igual.'),
        ('! · -a · -o', 'No · y · o.'),
    ], ('Cadenas y números', '')) + '</div></div>',
    '<h3>Estructuras</h3>',
    '<div class="dos"><pre>if test -d "$1"\nthen\n    echo "Es un directorio"\nelif test -f "$1"\nthen\n    echo "Es un archivo regular"\nelse\n    echo "No existe"\nfi</pre>'
    '<pre>case $op in\na)  echo "Opción a" ;;\nb|B) echo "Opción b" ;;\n*)  echo "Opción incorrecta" ;;\nesac</pre>'
    '<pre>for arg in "$@"          # cada parámetro\ndo\n    echo "$arg"\ndone\nfor f in "$dir"/*         # cada archivo del directorio\ndo\n    test -f "$f" &amp;&amp; tail -1 "$f"\ndone</pre>'
    '<pre>while test ! -d "$dir"   # mientras NO se cumpla…\ndo\n    echo -n "Directorio: "; read dir\ndone\nuntil test "$op" = d      # hasta que se cumpla\ndo\n    read op\ndone</pre>'
    '<pre>n=0                       # validar un número &gt; 0\nuntil test "$n" -gt 0 2&gt; /dev/null\ndo\n    echo -n "n (&gt; 0): "; read n\ndone</pre>'
    '<pre>mostrar() {               # función: $1 es SU parámetro\n    echo "Hola $1"\n    return 0\n}\nmostrar Ana\n# break sale del ciclo; continue pasa a la vuelta siguiente</pre></div>',
    '<pre>while read linea          # leer un archivo renglón por renglón\ndo\n    echo "$linea"\ndone &lt; archivo</pre>',
    '<p>Los scripts completos de los simulacros 2024 (menú con <code>until</code> y <code>case</code>, alta de usuario y de grupo con validación) están, con su ejecución, '
    'en <b>Parciales</b> del 3º; el TP3, en <b>Trabajos prácticos</b>.</p>',
    '<h2>Usuarios y grupos</h2>',
    '<pre>/etc/passwd   usuario:x:UID:GID:comentario:directorio_de_conexión:shell     alumno:x:1001:1001:Alumno:/home/alumno:/bin/bash\n'
    '/etc/shadow   usuario:contraseña_cifrada:último_cambio:mín:máx:aviso:inactividad:vencimiento:\n'
    '/etc/group    grupo:x:GID:miembros                                         sop:x:1002:alumno,ana\n'
    '/etc/gshadow  las contraseñas de los grupos</pre>',
    tabla([
        ('useradd -m -d dir -s shell -g grupo -G g1,g2 -c "coment" usuario', 'Alta de usuario (<b>-m</b> crea el home). <code>adduser</code> lo hace preguntando.', 'useradd -s /bin/bash alumno'),
        ('passwd usuario', 'Le pone o cambia la contraseña.'),
        ('usermod -d dir [-m] usuario', 'Nuevo directorio de conexión (con -m, mueve lo que había).', 'usermod -d /home/tester30 legajo200'),
        ('usermod -l nuevo viejo · -s · -g · -aG grupo', 'Renombra · cambia el shell · el grupo primario · lo agrega a un grupo secundario.'),
        ('userdel -r usuario', 'Baja (con -r, borra el home).'),
        ('groupadd grupo · groupdel grupo', 'Alta y baja de grupo.'),
        ('groupmod -n nuevo actual · -g GID', 'Renombra el grupo · le cambia el GID.', 'groupmod -n team1243 team1000'),
        ('gpasswd -a usuario grupo · -d', 'Agrega o saca a un usuario de un grupo.', 'gpasswd -a $(whoami) sop'),
        ('chown usuario[:grupo] f · chgrp grupo f', 'Cambia dueño y grupo (-R, recursivo).'),
        ('id · groups · whoami · su - u · sudo', 'UID, GID y grupos · grupos · usuario actual · cambiar de usuario · como root.'),
        ('chsh -s /bin/bash usuario', 'Cambia el shell (los válidos están en /etc/shells).'),
        ('/etc/login.defs', 'Valores por defecto: PASS_MAX_DAYS, PASS_MIN_DAYS, PASS_WARN_AGE, UID_MIN, UID_MAX, GID_MIN, UMASK, CREATE_HOME.'),
        ('cut -d: -f1 /etc/passwd | grep -q "^$u$"', 'Para validar en un script si el usuario ya existe (igual con /etc/group).'),
    ]),
    '<h2>Discos: particiones, formato y montaje</h2>',
    '<p>En <code>/dev</code>: <code>sda</code> el 1º disco, <code>sda1</code> su 1ª partición, <code>sdb</code> el 2º, <code>sr0</code> el lector de CD; '
    'los discos son archivos <b>especiales de bloque</b> (b) y las terminales, <b>de carácter</b> (c). Un disco con MBR tiene hasta <b>4 particiones primarias</b> '
    '(o 3 y una extendida con lógicas adentro).</p>',
    tabla([
        ('fdisk -l', 'Lista discos y particiones.'),
        ('fdisk /dev/sdb', 'Particionar: <b>n</b> nueva (p primaria, e extendida), <b>d</b> borrar, <b>p</b> mostrar, <b>t</b> tipo (83 Linux, 82 swap), '
         '<b>a</b> marcar como activa (booteable), <b>w</b> guardar y salir, <b>q</b> salir sin guardar.'),
        ('mkfs -t ext4 /dev/sdb1 · mkfs.ext4', 'Da formato (crea el sistema de archivos). También mkfs.vfat, mkswap.'),
        ('mount -t ext4 /dev/sdb1 /mnt/datos', 'Monta: el <b>punto de montaje es un directorio</b> (vacío, creado antes con mkdir). Sin argumentos, lista lo montado.'),
        ('umount /mnt/datos', 'Desmonta (no tiene que estar en uso).'),
        ('/etc/fstab', 'Lo que se monta al arrancar: <code>dispositivo punto tipo opciones dump orden</code>. <code>mount -a</code> monta todo lo de fstab.'),
        ('df -h · df -T · df -i', 'Espacio usado y libre de cada sistema de archivos montado · con el tipo · <b>i-nodos</b> (usados, libres, %).', 'df -i | tr -s " " | cut -d" " -f3-6'),
        ('du -sh dir · du -h', 'Espacio que ocupa el directorio, solo el total · de cada cosa.', 'du -sh ~/reportes_ram'),
        ('lsblk · blkid', 'Árbol de discos y particiones · UUID y tipo de cada una.'),
    ]),
    '<h2>Impresión y comunicación</h2>',
    tabla([
        ('lpr -P impresora archivo · lpr -#3 archivo', 'Imprime · 3 copias.'), ('lpq', 'La cola de impresión.'),
        ('lprm N · lprm -', 'Saca el trabajo N · todos los míos.', 'lprm -P PDF - -U $LOGNAME'), ('lpstat -p -d', 'Impresoras y la predeterminada.'),
        ('who · w · users · last', 'Quién está conectado (y en qué terminal) · qué hace · solo nombres · últimas conexiones.'),
        ('write usuario [tty]', 'Mensaje a otro usuario conectado (se termina con Ctrl d).'), ('wall "mensaje"', 'Mensaje a todos.'),
        ('mesg n · mesg y', 'No recibir · recibir mensajes.'), ('mail -s "asunto" usuario · mail', 'Correo local: enviar · leer.'),
    ]),
    '<h2>Editor vi</h2>',
    '<p>Arranca en modo <b>comando</b>. <b>i</b>, <b>a</b> u <b>o</b> pasan a <b>inserción</b> (antes del cursor, después, renglón nuevo); <b>Esc</b> vuelve a comando; '
    '<b>:</b> abre el modo <b>línea</b>. <code>:w</code> guarda, <code>:q</code> sale, <code>:q!</code> sale sin guardar, <code>:wq</code> o <code>:x</code> o <code>ZZ</code> guarda y sale. '
    'En comando: <code>x</code> borra un carácter, <code>dd</code> el renglón, <code>yy</code> copia, <code>p</code> pega, <code>u</code> deshace, <code>/texto</code> busca '
    '(<code>n</code> el siguiente), <code>gg</code> y <code>G</code> primer y último renglón, <code>:N</code> va al renglón N, <code>:set number</code> numera.</p>',
    '<h2>Lo que se tomó en el 3º parcial 2024 (resuelto)</h2>',
    '<h3>Script con menú (25 puntos sobre 100)</h3>',
    '<p>Realizar un shell script, gestionado mediante menú de opciones, que permita: <b>a)</b> a partir del listado de todos los argumentos posicionales que recibe '
    'el script, procesar cada uno y contar los que correspondan a rutas a directorios existentes; si no se recibe ningún parámetro posicional, mostrar el mensaje '
    'correspondiente (no se lee nada por teclado). <b>b)</b> Mostrar el <b>espacio estimado de uso de disco del directorio /etc</b>, solo el total y en la unidad por '
    'defecto (sin validar el directorio, sin pedirlo por teclado ni por parámetro y sin mostrar cada archivo). <b>c)</b> Salir. La opción se ingresa en mayúscula '
    'y el menú lo da la consigna (los <code>echo</code> y el <code>read op</code>).</p>',
    f'<pre>{E(open(os.path.join(SOL, "p3-2024-directorios-y-etc.sh"), encoding="utf-8").read())}</pre>',
    '<p><b>Cuidado</b>: «unidad por defecto» es <code>du -s</code> sin <code>-h</code> (bloques de 1 KB) y «solo el total» es la <code>-s</code>. '
    'El <code>2&gt; /dev/null</code> esconde los avisos de permiso de los archivos de /etc que un usuario común no puede leer.</p>',
    '<h3>Comandos de usuarios y grupos, como root</h3>',
    '<pre># 1. Crear dos usuarios: sop1 y sop2\nuseradd -m -s /bin/bash sop1\nuseradd -m -s /bin/bash sop2\n'
    '# 2. Crear un grupo sistemas\ngroupadd sistemas\n'
    '# 3. Asignar sop1 y sop2 al grupo sistemas como grupo secundario\nusermod -aG sistemas sop1\ngpasswd -a sop2 sistemas          # cualquiera de las dos formas\n'
    '# 4. Modificar el directorio de conexión de sop1 a /opt/home-sop1 (-m mueve lo que tenía)\nusermod -d /opt/home-sop1 -m sop1\n'
    '# 5. Un archivo en el directorio de conexión de sop1 que solo puedan leer y escribir sop1 y el grupo sistemas\n'
    'touch /opt/home-sop1/datos.txt\nchown sop1:sistemas /opt/home-sop1/datos.txt\nchmod 660 /opt/home-sop1/datos.txt     # rw-rw----\n'
    '# 6. Cambiar el shell inicial de sop1 por el comando free (al entrar, muestra la memoria y sale)\nusermod -s /usr/bin/free sop1        # o: chsh -s /usr/bin/free sop1</pre>',
    '<h3>Del simulacro 2022: grupos, particiones y mensajes</h3>',
    '<pre># 1 y 2. Crear 4 grupos y un usuario que esté en los 4\ngroupadd grupo1; groupadd grupo2; groupadd grupo3; groupadd grupo4\n'
    'useradd -m -G grupo1,grupo2,grupo3,grupo4 usuario1\n# 3. Borrar el usuario (con su directorio de conexión)\nuserdel -r usuario1\n'
    '# 4. Particionar un disco de 1 GB en una partición primaria y una lógica de igual tamaño\nfdisk /dev/sdb\n'
    '   n  p  1  Enter  +512M        # primaria 1, de 512 MB\n   n  e  2  Enter  Enter        # extendida con todo lo que queda\n'
    '   n  l     Enter  Enter        # lógica (sdb5) adentro de la extendida\n   p                            # revisar\n   w                            # guardar y salir\n'
    '# 5. Activar la recepción de mensajes\nmesg y</pre>',
])

MACHETES = [
    ('p1/practico/comandos-del-1er-parcial.pdf', 'Comandos del 1º parcial', 'Rutas, archivos, enlaces, redirecciones, filtros, find, split, gzip, tar y permisos · '
     'lo que se toma en el laboratorio', C1),
    ('p2/practico/comandos-del-2do-parcial.pdf', 'Comandos del 2º parcial', 'Procesos, señales, prioridades, líneas de órdenes, at y crontab, memoria y archivo de '
     'intercambio, bits especiales', C2),
    ('p3/practico/shell-scripts-y-comandos-del-3er-parcial.pdf', 'Shell scripts y comandos del 3º parcial', 'Estructuras de los scripts, test, usuarios y grupos, '
     'discos y montaje, impresión, comunicación y vi', C3),
]


# ═════════════════════════════ TP ═════════════════════════════
def term(t):
    """terminal de Ubuntu: el prompt en verde y azul"""
    t = E(t)
    return '<pre class="term">' + re.sub(r'^(alumno@alumno-VirtualBox):(~)\$', r'<b>\1</b>:<i>\2</i>$', t, flags=re.M) + '</pre>'


P = 'alumno@alumno-VirtualBox:~$'
TP1 = ''.join([
    '<div class="consigna"><b>Consignas</b><ol style="margin:2pt 0 0 14pt;padding:0">'
    '<li>Instalar en el equipo un virtualizador (se recomienda VirtualBox, virtualbox.org).</li>'
    '<li>Descargar la ISO de Ubuntu Desktop (con poca RAM, Ubuntu Server, que no tiene interfaz gráfica).</li>'
    '<li>Crear una máquina virtual con el virtualizador del punto 1.</li><li>Instalar en ella el sistema operativo del punto 2.</li>'
    '<li>Ejecutar y describir: <code>uname -a</code>, <code>pwd</code>, <code>ls -l /</code>, <code>whoami</code>, <code>exit</code>.</li>'
    '<li>Instalar <b>mousepad</b> y <b>leafpad</b> por línea de comandos. ¿Qué gestor de paquetes se usó en cada caso?</li>'
    '<li>Mostrar los paquetes instalados con cada gestor.</li></ol></div>',
    '<h2>1 · Instalar VirtualBox</h2>',
    '<p>En <b>virtualbox.org</b> → <i>Download VirtualBox</i> → <i>Windows hosts</i> (o el sistema del equipo) y se ejecuta el instalador con las opciones por defecto '
    '(si pide <i>Python Core / win32api</i>, se puede seguir sin eso).</p>',
    '<h2>2 · Descargar Ubuntu</h2><p>En <b>ubuntu.com/download/desktop</b> → <i>Download 22.04 LTS</i>: baja un archivo <code>.iso</code> de unos 4,7 GB.</p>',
    '<h2>3 · Crear la máquina virtual</h2>',
    tabla([
        ('Nueva', 'Nombre de la máquina, carpeta, la imagen ISO, tipo <b>Linux</b>, versión <b>Ubuntu (64-bit)</b>.'),
        ('Hardware', 'Memoria base <b>4096 MB</b> (lo que recomienda Ubuntu) y 1 o 2 procesadores, según los que tenga el equipo anfitrión.'),
        ('Disco duro', 'Crear un disco virtual de <b>25 GB</b> como mínimo (reservado dinámicamente: ocupa en el equipo lo que se va usando).'),
        ('Terminar', 'Se ve el resumen y la máquina queda en la lista de la izquierda.'),
    ], ('Paso', 'Qué se elige')),
    '<h2>4 · Instalar Ubuntu en la máquina virtual</h2>',
    '<ol style="margin:0 0 4pt 14pt;padding:0"><li><b>Iniciar</b>. Si avisa que no hay sistema operativo, se elige la ISO como disco óptico y <i>Montar y reintentar arranque</i>.</li>'
    '<li><i>Try or Install Ubuntu</i> → idioma <b>Español</b> → <i>Instalar Ubuntu</i> → teclado <b>Spanish - Spanish</b> (o Latinoamericano).</li>'
    '<li><i>Instalación normal</i> → <i>Borrar disco e instalar Ubuntu</i> (borra solo el disco virtual) → <i>Continuar</i> → ubicación.</li>'
    '<li>Nombre, nombre del equipo, <b>usuario</b> y contraseña → esperar → <i>Reiniciar ahora</i> → entrar con el usuario creado.</li></ol>',
    '<div class="dato">Para que la ventana se adapte y funcione el portapapeles: <i>Dispositivos → Insertar imagen de CD de las Guest Additions</i> y ejecutar el instalador. '
    'El video «Aprende Máquinas Virtuales» (en esta parte) muestra todo el proceso.</div>',
    '<h2>5 · Comandos en la Terminal</h2>',
    '<p>La Terminal se abre desde <i>Mostrar aplicaciones</i> → «terminal», o con <b>Ctrl Alt T</b>.</p>',
    term(f'{P} uname -a\nLinux alumno-VirtualBox 6.5.0-28-generic #29~22.04.1-Ubuntu SMP PREEMPT_DYNAMIC Thu Apr  4 14:39:20 UTC 2 x86_64 x86_64 x86_64 GNU/Linux'),
    tabla([
        ('uname -a', '<b>Unix name</b>: datos del sistema; <b>-a</b>, todos: núcleo (Linux), nombre del equipo, versión del núcleo (6.5.0-28-generic), '
         'compilación (#29~22.04.1-Ubuntu, SMP = con multiprocesamiento simétrico, PREEMPT_DYNAMIC = apropiativo), fecha de compilación, arquitectura '
         '(x86_64, 64 bits) y sistema (GNU/Linux: el núcleo Linux más las herramientas GNU).'),
        ('pwd', '<b>Print working directory</b>: la ruta absoluta del directorio actual (al abrir la terminal, el de conexión).'),
        ('ls -l /', 'Lista en formato largo la raíz: tipo y permisos, enlaces, dueño, grupo, tamaño, fecha y nombre. <code>bin -> usr/bin</code> es un enlace simbólico.'),
        ('whoami', 'El nombre del usuario actual.'),
        ('exit', 'Termina la sesión del shell: cierra la terminal.'),
    ], ('Comando', 'Qué hace')),
    term(f'{P} pwd\n/home/alumno\n{P} whoami\nalumno\n{P} ls -l /\ntotal 2744400\n'
         'lrwxrwxrwx   1 root root          7 abr 21 13:06 bin -> usr/bin\ndrwxr-xr-x   4 root root       4096 abr 21 13:24 boot\n'
         'drwxr-xr-x  19 root root       4060 abr 21 13:32 dev\ndrwxr-xr-x 130 root root      12288 abr 21 13:24 etc\n'
         'drwxr-xr-x   3 root root       4096 abr 21 13:13 home\nlrwxrwxrwx   1 root root          7 abr 21 13:06 lib -> usr/lib\n'
         'drwx------   2 root root      16384 abr 21 13:05 lost+found\ndrwxr-xr-x   2 root root       4096 feb 20 16:22 media\n'
         'drwxr-xr-x   2 root root       4096 feb 20 16:22 mnt\ndr-xr-xr-x 260 root root          0 abr 21 13:32 proc\n'
         'drwx------   4 root root       4096 abr 21 13:32 root\nlrwxrwxrwx   1 root root          8 abr 21 13:06 sbin -> usr/sbin\n'
         '-rw-------   1 root root 2810183680 abr 21 13:06 swapfile\ndrwxrwxrwt  18 root root       4096 abr 21 13:40 tmp\n'
         'drwxr-xr-x  14 root root       4096 feb 20 16:24 usr\ndrwxr-xr-x  14 root root       4096 feb 20 16:28 var\n'
         f'{P} exit'),
    '<h2>6 · Instalar mousepad y leafpad</h2>',
    '<p><b>mousepad</b> está en los repositorios de Ubuntu: se instala con <b>apt</b> (Advanced Packaging Tool, el gestor de paquetes .deb). '
    '<code>sudo</code> lo ejecuta como superusuario (pide la contraseña del usuario).</p>',
    term(f'{P} sudo apt install mousepad\nLeyendo lista de paquetes... Hecho\nCreando árbol de dependencias... Hecho\n...\n'
         'Desempaquetando mousepad (0.5.8-1) ...\nConfigurando mousepad (0.5.8-1) ...'),
    '<p><b>leafpad</b> ya no está en los repositorios de apt:</p>',
    term(f'{P} sudo apt install leafpad\nLeyendo lista de paquetes... Hecho\nEl paquete leafpad no está disponible, pero algún otro paquete hace referencia\n'
         'a él. Esto puede significar que el paquete falta, está obsoleto o sólo se\nencuentra disponible desde alguna otra fuente\n\n'
         'E: El paquete «leafpad» no tiene un candidato para la instalación'),
    '<p>así que se instala con <b>snap</b>, el gestor de paquetes de Canonical (paquetes que traen sus dependencias adentro):</p>',
    term(f'{P} sudo snap install leafpad\nSe ha instalado leafpad 0.8.18.1 por Ken VanDine'),
    '<h2>7 · Paquetes instalados con cada gestor</h2>',
    term(f'{P} apt list --installed | grep mousepad\nmousepad/jammy,now 0.5.8-1 amd64 [instalado]\n'
         f'{P} snap list\nNombre             Versión           Rev    Seguimiento       Editor        Notas\n'
         'bare               1.0               5      latest/stable     canonical✓    base\n'
         'core               16-2.61.2         16928  latest/stable     canonical✓    core\n'
         'core18             20231027          2812   latest/stable     canonical✓    base\n'
         'core22             20240111          1122   latest/stable     canonical✓    base\n'
         'firefox            123.0-3           3836   latest/stable/…   mozilla✓      -\n'
         'gnome-42-2204      0+git.ff35a85     141    latest/stable/…   canonical✓    -\n'
         'gtk-common-themes  0.1-81-g442e511   1535   latest/stable/…   canonical✓    -\n'
         'leafpad            0.8.18.1          81     latest/stable     ken-vandine   -'),
    '<p><code>apt list --installed</code> sin el grep muestra todos los paquetes de apt (son cientos); <code>snap list</code> muestra los de snap. '
    'Para desinstalar: <code>sudo apt remove mousepad</code> y <code>sudo snap remove leafpad</code>.</p>',
])


def tp3():
    codigo = open(os.path.join(SOL, 'tp3-reportes-ram.sh'), encoding='utf-8').read()
    ejemplo = (f'{P} ./tp3-reportes-ram.sh\na) Generar reporte de memoria RAM en hora vigente\nb) Mostrar último reporte generado\nc) Salir\n'
               'Opción: <tec>b</tec>\nTodavía no se generó ningún reporte\n…\nOpción: <tec>a</tec>                         (son las 18:54: se queda cargando hasta las 18:59)\n'
               'Terminó la carga de /home/alumno/reportes_ram/reporte_2024_08_27_18_54: 5 registro(s)\n…\nOpción: <tec>b</tec>\n'
               '18:55:2022256:760612:255612:995032\n18:56:2022256:760604:255612:993500\n18:57:2022256:762184:255612:993460\n'
               '18:58:2022256:762160:255612:993484\n18:59:2022256:762064:255612:993580\n…\nOpción: <tec>c</tec>\n8,0K\t/home/alumno/reportes_ram\nArchivos: 1\n'
               'Presione ENTER para salir<tec>↵</tec>')
    ej = re.sub(r'&lt;tec&gt;(.*?)&lt;/tec&gt;', r'<span class="tec">\1</span>', E(ejemplo))
    ej = re.sub(r'^(alumno@alumno-VirtualBox):(~)\$', r'<b>\1</b>:<i>\2</i>$', ej, flags=re.M)
    return ''.join([
        '<div class="consigna"><p><b>Enunciado.</b> El centro de cómputos de una institución educativa necesita un shell script que le permita obtener algunos reportes '
        'sobre la memoria RAM de sus equipos. El script muestra un menú con estas opciones:</p>'
        '<p style="margin-left:12pt">a) Generar reporte de memoria RAM en hora vigente. &nbsp; b) Mostrar último reporte generado. &nbsp; c) Salir.</p>'
        '<ul><li>Al iniciar, verificar si existe <code>~/reportes_ram</code>; si no, crearlo (vacío).</li>'
        '<li><b>a)</b> Crear el archivo vacío <code>~/reportes_ram/reporte_AAAA_mm_DD_HH_MM</code> (año de 4 dígitos, mes, día, hora 00-23 y minutos, de 2 dígitos) y, '
        '<b>por cada minuto que reste de la hora actual</b>, agregarle un registro en KiB con el formato <code>HORA:MINUTOS:TOTAL:OCUPADA:LIBRE:BÚFER/CACHÉ</code> '
        '(BÚFER/CACHÉ es un único campo: la suma de búfer y caché), tomando los datos de <code>date</code> y <code>free</code>. Por ejemplo, creado a las 18:54 '
        'del 27/08/2024 se llama <code>reporte_2024_08_27_18_54</code> y tiene los registros de 18:55 a 18:59. Recién cuando termina de cargar vuelve al menú, '
        'informando que terminó y cuántos registros cargó.</li>'
        '<li><b>b)</b> Mostrar el último reporte paginado de a 10 renglones; si todavía no hay ninguno, avisarlo.</li>'
        '<li><b>c)</b> Mostrar el uso estimado en disco de <code>~/reportes_ram</code> y, debajo, la cantidad de archivos que tiene; esperar que se presione ENTER y salir.</li></ul>'
        '<p>Se entrega solo el o los archivos del script (sin informe). No se aprueba si tiene algún error de sintaxis o de interpretación.</p></div>',
        '<h2>Resolución: tp3-reportes-ram.sh</h2>', f'<pre>{E(codigo)}</pre>',
        '<h3>Cómo está pensado</h3><ul>'
        '<li><b>Cuántos registros</b>: si el archivo se crea en el minuto MM, faltan los minutos MM+1 … 59, o sea <b>59 − MM</b> (a las 18:54, 5 registros).</li>'
        '<li><b>Un registro por minuto</b>: antes de cada uno, <code>sleep $(expr 60 - $(date +%S))</code> espera exactamente hasta que empieza el minuto siguiente, '
        'así la hora del registro es la de ese minuto y no se corre con lo que tarda el resto.</li>'
        '<li><b>Los campos</b>: <code>free -k -w</code> separa búfer (columna 6) y caché (7); <code>tr -s " "</code> junta los blancos para poder cortar con <code>cut -d" "</code> '
        'y <code>set --</code> deja los valores en $1 … $5. BÚFER/CACHÉ es <code>expr $4 + $5</code> (sin -w, free los muestra juntos en buff/cache).</li>'
        '<li><b>El último reporte</b>: por el formato AAAA_mm_DD_HH_MM, el orden alfabético de <code>ls</code> es el cronológico, así que el último es <code>ls | tail -1</code>.</li></ul>',
        '<div style="break-inside:avoid"><h3>Ejemplo de ejecución</h3><p>En amarillo, lo que se escribe por teclado.</p>', f'<pre class="term">{ej}</pre></div>',
    ])


def main():
    hechos = []
    for dest, titulo, sub, cuerpo in MACHETES:
        n = aco.html_a_pdf(doc(titulo, sub, cuerpo), os.path.join(MAT, dest), f'Sistemas Operativos · {titulo}', f'SOP · {titulo}')
        hechos.append((dest, n))
    n = aco.html_a_pdf(doc('TP1 · Instalación del sistema operativo y de aplicaciones', 'Resuelto: VirtualBox, Ubuntu 22.04, comandos básicos y gestores de paquetes (apt y snap)', TP1),
                       os.path.join(MAT, 'tp', 'tp1-instalacion-de-ubuntu-resuelto.pdf'), 'Sistemas Operativos · TP1 resuelto', 'SOP · TP1 resuelto')
    hechos.append(('tp/tp1-instalacion-de-ubuntu-resuelto.pdf', n))
    n = aco.html_a_pdf(doc('TP3 · Shell script integrador: reportes de memoria RAM', 'Administración de procesos, memoria y entrada/salida · 2024 · resuelto', tp3()),
                       os.path.join(MAT, 'tp', 'tp3-reportes-de-memoria-ram-resuelto.pdf'), 'Sistemas Operativos · TP3 resuelto', 'SOP · TP3 resuelto')
    hechos.append(('tp/tp3-reportes-de-memoria-ram-resuelto.pdf', n))
    for d, n in hechos: print(f'material/sistemas-operativos/{d}: {n} págs.')


if __name__ == '__main__':
    main()
