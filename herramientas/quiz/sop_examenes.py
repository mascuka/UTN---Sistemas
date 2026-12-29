# Sistemas Operativos (15): los exámenes del aula virtual (2021, 2023 y 2024), transcriptos de las revisiones y de las hojas impresas.
# De acá salen las hojas resueltas (sop_parciales.py) y una parte del quiz (sop_quiz.py).
# Cada pregunta: Q(enunciado, opciones, por qué, …). La correcta empieza con «✓» (en «varias», todas las correctas).
# La clave es la del campus revisada con las filminas y las guías de la cátedra; los comandos se probaron en bash.
# Las revisiones (con los datos del intento) no se publican.
from collections import namedtuple

_Q = namedtuple('_Q', 'en ops ex tipo pts pre nota sec script entrada')


def Q(en, ops, ex, tipo='una', pts='5,00', pre=None, nota=None, sec='cmd', script=None, entrada=None):
    """tipo: una · varias · script (se sube el archivo; la solución está en sop_soluciones/) · escribir (ops = [la respuesta])
          · huecos (en con [[respuesta]] en cada hueco) · abierta (script = lo que entra en el cuadro, ex = el desarrollo)
    pre: lo que va entre el enunciado y las opciones (contenido de un archivo, salida de un comando, un árbol)
    nota: lo que se escribe a mano debajo de las opciones · sec: tema del quiz (U1…U7 o cmd)"""
    return _Q(en, ops, ex, tipo, pts, pre, nota, sec, script, entrada)


def arbol(*filas):
    """jerarquía de directorios como la muestra el campus: (nivel, nombre, es_directorio)"""
    return ('arbol', filas)


def archivo(*renglones):
    return ('archivo', renglones)


def free(total, used, free_, shared, buffers, cached, bc_used, bc_free, sw_total, sw_used, sw_free):
    return ('term', ['$ free',
                     f'{"":12}{"total":>11}{"used":>11}{"free":>11}{"shared":>11}{"buffers":>11}{"cached":>11}',
                     f'{"Mem:":12}{total:>11}{used:>11}{free_:>11}{shared:>11}{buffers:>11}{cached:>11}',
                     f'{"-/+ buffers/cache:":<23}{bc_used:>11}{bc_free:>11}',
                     f'{"Swap:":12}{sw_total:>11}{sw_used:>11}{sw_free:>11}'])


MUNDIALES = archivo('2010-Sudáfrica-España-145', '2014-Brasil-Alemania-171', '2018-Rusia-Francia-169', '2022-Catar-Argentina-172')
MUNDIALES_TXT = ('Dado el archivo ~/mundiales con el siguiente contenido:', 'Cada registro contiene los datos del resultado final de los últimos 4 mundiales de fútbol.\n'
                 'La estructura de cada registro es la siguiente:\nAño:PaísAnfitrión:PaísGanador:CantidadTotalDeGoles')

# ───────────────────────── 1º parcial · sábado 8 de junio de 2024 ─────────────────────────
P1_2024 = [
    Q('En la Arquitectura del Sistema Operativo Windows, cuáles son componentes del modo núcleo?',
      ['Procesos de servicios', '✓HAL (Capa de abstracción de hardware)', '✓Sistema Ejecutivo', 'Aplicaciones', 'Procesos de soporte de sistemas'],
      'En modo núcleo corren el Ejecutivo, el núcleo (microkernel), la HAL, los controladores de dispositivos y el sistema de ventanas y gráficos. '
      'Los procesos de servicios, de soporte del sistema, los subsistemas de entorno y las aplicaciones corren en modo usuario.', tipo='varias', sec='U1'),
    Q('En la Arquitectura del Sistema Operativo Windows, cuáles son componentes del modo usuario?',
      ['✓Procesos de servicios', '✓Procesos de soporte de sistemas', 'HAL (Capa de abstracción de hardware)', 'Sistema Ejecutivo', '✓Aplicaciones'],
      'Modo usuario: procesos de soporte del sistema (logon, administrador de sesión), procesos de servicios, subsistemas de entorno y aplicaciones. '
      'La HAL y el Ejecutivo son del modo núcleo.', tipo='varias', sec='U1'),
    Q('Los permisos de acceso sobre los archivos son:',
      ['Dependientes del Sistema Operativo', '✓Específicos para cada usuario', 'Específicos de los procesos', 'Independientes del usuario que acceda al archivo'],
      'Los permisos dicen qué puede hacer cada usuario (o clase de usuarios: dueño, grupo y otros) con el archivo: leer, escribir, ejecutar.', sec='U2'),
    Q('El disco duro permite como máximo:',
      ['Cuatro Unidades Lógicas', 'Cuatro discos lógicos', 'Ocho particiones', '✓Cuatro particiones'],
      'La tabla de particiones del MBR tiene lugar para 4 entradas: hasta 4 particiones primarias (o 3 primarias y una extendida con unidades lógicas adentro).', sec='U2'),
    Q('La Tabla MFT',
      ['Se usa con discos que requieren protección mediante permisos de acceso', '✓Se usa generalmente en Windows', 'Se usa en un sistema de archivo ext2',
       'Se usa generalmente en Linux'],
      'La MFT (Master File Table) es la estructura central de NTFS, el sistema de archivos de Windows. ext2 (Linux) usa i-nodos.', sec='U2'),
    Q('¿Qué mecanismo se utilizan los SO para evitar que alguien acapare demasiado espacio del disco?:',
      ['Se usan sectores no contiguos', 'Se incrementa el Sistemas de Archivos', 'Se asignan espacios compartidos de disco', '✓Se asignan cuotas de disco.',
       'Se implementan tablas de acceso al disco'],
      'Las cuotas de disco ponen un límite (flexible y estricto) a la cantidad de bloques y archivos de cada usuario.', sec='U2'),
    Q('Una conmutación de proceso se produce cuando:',
      ['✓Se bloquea o termina un proceso', 'Una aplicación realiza una llamada al Sistema Operativo', 'Se crea un proceso', 'La CPU recibe una interrupción'],
      'Hay cambio de proceso cuando el que está en ejecución deja la CPU: se bloquea (pide E/S), termina o se le acaba el quantum. '
      'Una llamada al sistema o una interrupción producen un cambio de modo, que no siempre termina en un cambio de proceso.', sec='U3'),
    Q('Los procesos que están en el estado de EJECUCIÓN:',
      ['Siempre ejecutan código del kernel', 'Comparten la CPU con otros procesos', '✓Ejecutan código del usuario y código del kernel',
       'Acceden a los recursos del sistema cuando ejecutan código del usuario'],
      'El proceso en ejecución alterna entre modo usuario (su código) y modo núcleo (cuando hace una llamada al sistema o atiende una interrupción).', sec='U3'),
    Q('Un proceso pasa de BLOQUEADO EN MEMORIA a BLOQUEADO EN DISCO:',
      ['Cuando el Sistema Operativo necesita disponer de los recursos otorgados a este proceso', 'Cuando tiene muy baja prioridad',
       '✓Cuando el Sistema Operativo necesita disponer más memoria libre', 'Cuando tiene suficiente prioridad para ejecutarse'],
      'Suspender (pasar a disco) libera memoria principal: el SO lo hace cuando necesita lugar para otros procesos.', sec='U3'),
    Q('Los procesos que están en el estado de LISTO:',
      ['✓Esperan ser elegidos por el planificador, para ser ejecutados', 'Esperan un recurso que solicitaron', 'Esperan ser ejecutados cuando se cumpla el QUANTUM',
       'Siempre esperan que su prioridad sea las más elevada para ejecutarse'],
      'Listo: tiene todo para ejecutarse menos la CPU; espera que el planificador a corto plazo lo elija. El que espera un recurso está bloqueado.', sec='U3'),
    Q(MUNDIALES_TXT[0] + '\n' + MUNDIALES_TXT[1] + '\nMostrar por pantalla el contenido del archivo ~/mundiales de manera que se reemplace cada guion medio ("-") por un blanco (" ").',
      ['tr -s "-" " " 1> ~/mundiales', 'cat ~/mundiales | wc -l', 'tr -s "-" " " >> ~/mundiales', 'cat ~/mundiales | tr " " "-"', '✓tr -s "-" " " 0< ~/mundiales',
       'cat ~/mundiales | tr -s " " < ~/mundiales', 'cat ~/mundiales | tr -d " " < ~/mundiales', 'cat ~/mundiales | rm -r', 'tr -s "-" " " 2> ~/mundiales',
       'tr -s "-" " " ~/mundiales'],
      'tr solo lee de la entrada estándar: hay que redirigirla desde el archivo (0< o <) y la salida queda en la pantalla. '
      '«tr … ~/mundiales» da error (tr no recibe archivos) y las que usan 1> o >> escriben en el archivo en vez de mostrarlo.',
      pre=MUNDIALES, nota='tr lee de la entrada estándar → 0&lt; ~/mundiales; la salida va a la pantalla'),
    Q('Suponiendo que se encuentra en su directorio de conexión, y que dispone del archivo ~/backups/respaldo1.tar.\n'
      'Comprimir el archivo ~/backups/respaldo1.tar de manera tal que el tiempo que demore la compresión sea el menor posible (aunque el archivo resultante tras la compresión sea de mayor tamaño). '
      'El archivo comprimido se deberá ubicar en el mismo directorio ~/backups.\nLuego, descomprimirlo, para obtener nuevamente el archivo ~/backups/respado1.tar en su tamaño original.',
      ['tar czvf ~/backups/respaldo1.tar\ngunzip ~/backups/respaldo1.tar.gz', 'gzip -9 ~/backups/respaldo1.tar\ngzip -d ~/backups/respaldo1.tar',
       'zcat ~/backups/respaldo1.tar\ntar czvf ~/backups/respaldo1.tar.gz', 'tar czvf ~/backups/respaldo1.tar\ntar ~/backups/respaldo1.tar.gz',
       'gzip -d -1 ~/backups/respaldo1.tar\ngunzip -d ~/backups/respaldo1.tar.gz', 'gzip ~/backups/respaldo1.tar\ngunzip -d ~/backups/respaldo1.tar',
       'gzip ~/backups/respaldo1\ngunzip -d ~/backups/respaldo1.tar.zip', '✓gzip -1 ~/backups/respaldo1.tar\ngunzip ~/backups/respaldo1.tar.gz'],
      'gzip -1 es la compresión más rápida (y la menos compacta; -9 es la más compacta). gzip deja respaldo1.tar.gz en el mismo directorio y gunzip (o gzip -d) '
      'recibe el .gz y devuelve el .tar.', nota='-1 = más rápido · -9 = más chico'),
    Q('Considerando la siguiente jerarquía de directorios y archivos a partir de su directorio de conexión:\n'
      'Suponiendo que usted se encuentra en el directorio ~/dir1, crear un enlace duro del archivo ~/dir1/file1, bajo el subdirectorio ~/dir2/sdir2. '
      'El nombre del enlace se deberá llamar file1_duro. Utilizar rutas relativas.',
      ['ln -d ../file1 ../../dir2/sdir2/file1_duro', 'ln ../file1 ../../dir2/sdir2/file1_duro', 'ln -d file1 ./file1_duro', 'ln ../../../file1 ../../../dir2/sdir2/file1_duro',
       '✓ln ./file1 ../dir2/sdir2/file1_duro', 'ln ../../../file1 ../../../dir2/sdir2/file1_duro', 'ln ./file1 ./file1_duro', 'ln ../../dir1/file1_duro ../dir2/sdir2/file1',
       'ln /home/estudiante2k10/dir1/sdir1/ssdir1/file1 file1_duro', 'ln -d ../file1 ../../../dir2/sdir2/file1_duro'],
      'Desde ~/dir1 el archivo es ./file1 y para llegar a ~/dir2/sdir2 se sube uno (..) y se baja: ../dir2/sdir2/file1_duro. ln sin -s hace el enlace duro.',
      pre=arbol((0, '/', 1), (1, 'home', 1), (2, 'estudiante2k10', 1), (3, 'dir1', 1), (4, 'file1', 0), (3, 'dir2', 1), (4, 'sdir2', 1), (3, 'backup', 1))),
    Q('Mostrar por pantalla el listado extendido de aquellos archivos especiales tipo bloque del directorio /dev, tales que su nombre finalice con un dígito '
      '(es decir, que finalice con: 0, o 1, o 2, o 3, o 4, o 5, o 6, o 7, u 8, o 9).',
      ['✓ls -l /dev | grep "^b" | grep "[0-9]$"', 'ls -l /dev | grep -v "block" "[0|9]"', 'ls -l /dev | egrep "block" | wc -l', 'ls -l /dev | grep "b" | grep "[0-9]"',
       'ls -l /dev | grep -v "block" "[0,9]"', 'ls -l /dev | wc -l', 'ls -l /dev | grep -v "block" "[0-9]"', 'ls -l /dev | grep "^b" | grep "[0-9]"', 'ls -l /dev | egrep "block"',
       'ls -l /dev | grep "^b" | grep "[0,9]$"'],
      'En ls -l el primer carácter es el tipo: b = especial de bloque → grep "^b". El nombre es lo último del renglón → grep "[0-9]$". '
      '"[0,9]" solo acepta 0, coma o 9.', nota='^b = tipo bloque · [0-9]$ = termina en dígito'),
    Q('Mostrar la cantidad de archivos del directorio /bin, tal que su nombre estén conformado de la siguiente manera:\n1) Su primer carácter sea la letra: "m"\n'
      '3) Su tercer carácter sea la letra: "k" o la letra: "s".\nSe aclara que su segundo carácter puede ser cualquiera, y que puede tener 3 o más caracteres el nombre de cada archivo.',
      ['ls -1 /bin | grep "m*[k-s]$" | wc', 'ls -1 /bin | grep "^m[s][k]" | wc -l', 'ls -1 /bin | grep "^m.[k-s]" | wc -l', 'ls -1 /bin | grep "m[s][k]" | wc -l',
       'ls -1 /bin | grep "^m[^s][^k]$" | wc -l', '✓ls -1 /bin | grep "^m.[k,s]" | wc -l', 'ls -1 /bin | grep "m[k][s]$" | wc -l', 'ls -li /bin | egrep "m*[k,s]"',
       'ls -1 /bin | egrep "m.[k][s]$" | wc', 'ls -1 /bin | grep "m.[k-s]$" | wc -l'],
      '^m = empieza con m, el punto = cualquier carácter y [k,s] = k o s (la coma sobra pero no molesta). [k-s] sería cualquier letra de la k a la s. '
      'Sin $ al final porque puede tener más caracteres; wc -l cuenta los renglones.', nota='^m . [k,s] → 1º m, 2º cualquiera, 3º k o s'),
    Q(MUNDIALES_TXT[0] + '\n' + MUNDIALES_TXT[1] + '\nSabiendo a priori que sólo tenemos 4 registros. Teniendo en cuenta que hay 4 campos y que el separador de campos es el símbolo "-". '
      'Mostrar el nombre del "país ganador" (tercer campo) del mundial más reciente, es decir, de aquel cuyo año (primer campo) tenga el valor más alto.',
      ['cat ~/mundiales | sort -k3n | cut -d"-" -f1', 'cat ~/mundiales | sort -t":" -k4r | head -1 | cut -t":" -f1', 'cat ~/mundiales | tr -t"-" -kn | head -2 | cut -t"-" -f3',
       'cat ~/mundiales | sort -t"-" -k1n | head -1 | cut -d"-" -f3', '✓cat ~/mundiales | sort -t"-" -k1nr | head -1 | cut -d"-" -f3',
       'sort -t"-" -k4n mundiales | head -1 | wc -t"-" -f3', 'cat ~/mundiales | sort -k1n | tail -1 | cut -t"-" -f3', 'sort -t"-" -k4  ~/mundiales | head -1 | cut -t"-" -f3',
       'cat ~/mundiales | sort -t"-" -k4n | head -1 | cut -t"-" -f3', 'cat ~/mundiales | sort -t"-" -k1nr | tail -1 | cut -d"-" -f3'],
      'sort -t"-" -k1nr ordena por el año (campo 1), numérico y de mayor a menor; head -1 se queda con el más reciente y cut -d"-" -f3 muestra el país ganador. '
      'En sort el separador es -t y en cut es -d.', pre=MUNDIALES, nota='sort -t (separador) · cut -d (separador) · r = de mayor a menor'),
    Q('A partir de su directorio de conexión, mostrar el número de i-nodo de cada uno de los archivos no vacíos (es decir, que su tamaño sea mayor que 0 bytes), '
      'cuyo nombre tienen como prefijo "par_", ubicados bajo el directorio ~/dir_splitted_files.',
      ['ls -l ~/dir_splitted_files', 'find ~/dir_splitted_files  -name "par_" -inum', 'ls -li ~/dir_splitted_files/par_', 'ls -l ~/dir_splitted_files | find -name "par_*"',
       '✓find ~/dir_splitted_files  -name "par_*" -size +0c  -exec ls -i {} \\;', 'find ~/dir_splitted_files  -name "par_" -empty  -exec inum {} \\;', 'ls -li ~/dir_splitted_files',
       'find ~/dir_splitted_files  -name * -empty 0c', 'find ~/dir_splitted_files  -name "par_" -size 0c  -exec ls -l {} \\;', 'ls -i ~/dir_splitted_files | find -name "par_*"'],
      'find filtra por nombre (-name "par_*"), por tamaño (-size +0c = más de 0 bytes) y a cada uno le aplica ls -i, que muestra el i-nodo. {} es el archivo encontrado y \\; cierra el -exec.'),
    Q('Suponiendo que su directorio de conexión es /home/estudiante2k10, y que se encuentra bajo su directorio de conexión. Seleccionar la opción correcta que permita crear bajo su '
      'directorio de conexión la siguiente jerarquía de subdirectorios (la que está indicada en negrita):',
      ['mkdir -p dir1/sdir1\nmkdir dir2 backups\nmkdir dir2/sdir2/ssdir2', '✓mkdir -p dir1/sdir1\nmkdir dir2 backups\nmkdir dir2/sdir2\nmkdir dir2/sdir2/ssdir2',
       'mkdir -p dir1 dir2 backups\nmkdir dir2/sdir2/ssdir2\nmkdir dir1/sdir1', 'mkdir backups dir1/sdir1\nmkdir dir1/sdir1\nmkdir dir2/sdir2/ssdir',
       'mkdir -p dir1 dir2\nmkdir -p backups\nmkdir dir1/sdir1\nmkdir dir2/sdir2/ssdir2', 'mkdir dir1/sdir1\nmkdir -p backups\nmkdir dir2/sdir2/ssdir2',
       'mkdir -p backups dir1/sdir1\nmkdir -p dir1/sdir1\nmkdir dir2/sdir2/ssdir2', 'mkdir -p backups dir1 dir2\nmkdir -p sdir1\nmkdir -p sdir2\nmkdir -p ssdir2'],
      'mkdir sin -p no crea los directorios intermedios: para hacer dir2/sdir2/ssdir2 tiene que existir dir2/sdir2. La única secuencia en la que nunca falta el padre es la b. '
      '(mkdir -p dir1/sdir1 sí crea dir1 de paso.)',
      pre=arbol((0, '/', 1), (1, 'home', 1), (2, 'estudiante2k10', 1), (3, '**dir1', 1), (4, '**sdir1', 1), (3, '**dir2', 1), (4, '**sdir2', 1), (5, '**ssdir2', 1),
                (3, '**backups', 1)), nota='sin -p el padre tiene que existir: primero dir2/sdir2, después ssdir2'),
    Q('Desde su directorio de conexión, realizar lo siguiente:\nCrear el directorio ~/dir_splitted_files.\nDividir el archivo ~/parcial en archivos de 100 bytes cada uno. '
      'El prefijo de cada archivo que se genere tras la división deberá ser "par_". Al momento de realizar la división del archivo ~/parcial, cada uno de los archivos resultantes de la '
      'división se deberán ubicar dentro del directorio ~/dir_splitted_files.\nLuego, a partir de todos los archivos resultantes de la división, reconstruir el contenido del archivo original. '
      'El archivo reconstruido de esta manera se deberá llamar: restaurado, y se deberá ubicar bajo su directorio de conexión.\nFinalmente, comparar si el archivo ~/parcial y el archivo '
      '~/restaurado son iguales, mostrando un mensaje por pantalla en caso de ser ambos iguales.',
      ['mkdir ~/dir_splitted_files\nsplit -b 100 ~/parcial\nmv ~/dir_splitted_files/par_ > ~/restaurado\ndiff -s ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\nsplit -100 ~/parcial ~/dir_splitted_files/par_\nrm -r ~/dir_splitted_files/par_* > ~/restaurado\ndiff -s ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\nsplit -l 100 ~/parcial ~/dir_splitted_files/par_\ncat ~/dir_splitted_files/par_ > ~/restaurado\ndiff ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\nsplit -l 100 ~/parcial\ncat ~/dir_splitted_files > ~/restaurado\ndiff -s ~/parcial ~/restaurado',
       '✓mkdir ~/dir_splitted_files\nsplit -b 100 ~/parcial ~/dir_splitted_files/par_\ncat ~/dir_splitted_files/par_* > ~/restaurado\ndiff -s ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\ncmp 100 ~/parcial ~/dir_splitted_files/par_\nsplit ~/dir_splitted_files/par_* > ~/restaurado\ndiff -s ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\nsplit -b 100 ~/parcial ~/dir_splitted_files/\ncat ~/dir_splitted_files/* > ~/restaurado\nln -s ~/parcial ~/restaurado',
       'mkdir ~/dir_splitted_files\nmv -100 ~/parcial ~/dir_splitted_files/par_\ncat ~/dir_splitted_files/par_* > ~/restaurado\ndiff -s ~/parcial ~/restaurado'],
      'split -b 100 corta por bytes (-l o -100 cortan por líneas) y el último argumento es el prefijo con la ruta: ~/dir_splitted_files/par_. '
      'cat par_* los junta en orden (par_aa, par_ab…) y diff -s avisa «son idénticos» cuando lo son.', nota='-b = bytes · -l = líneas · diff -s avisa si son iguales'),
    Q('Suponiendo que usted se encuentra en su directorio de conexión, realizar una copia de respaldo de los siguientes archivos: ~/dir1/archivo1 y ~/dir1/archivo2. '
      'La copia de respaldo se deberá llamar: respaldo1.tar, y ubicarse bajo el directorio ~/backups.',
      ['tar tvf ~/backups/respaldo1.tar', 'tar cvf ~/backups/respaldo1.tar ~/dir1', 'tar xvf ~/backups/respaldo1.tar', 'tar tvf ~/backups/respaldo1.tar ~/dir1/archivo1 ~/dir1/archivo2',
       'tar cvf ~/backups/respaldo1.tar', '✓tar cvf ~/backups/respaldo1.tar ~/dir1/archivo1 ~/dir1/archivo2', 'tar tvf ~/dir1/archivo1 ~/dir1/archivo2 ~/backups/respaldo1.tar',
       'tar cvf ~/dir1/archivo1 ~/dir1/archivo2 ~/backups/respaldo1.tar', 'tar xvf ~/backups/respaldo1.tar ~/dir1/archivo1 ~/dir1/archivo2',
       'tar xvf ~/dir1/archivo1 ~/dir1/archivo2 ~/backups/respaldo1.tar'],
      'tar c crea (x extrae, t lista), v muestra lo que hace y f va seguido del nombre del .tar; después, lo que se respalda.', nota='c crear · x extraer · t listar · f archivo.tar'),
]

# ───────────────────────── 1º parcial · cuestionario de laboratorio (martes 4 de junio de 2024) ─────────────────────────
P1_LAB_2024 = [
    Q('Suponiendo que se encuentra en su directorio de conexión, y que dispone del archivo ~/backup/respaldo.tar.\nComprimir el archivo ~/backup/respaldo.tar de manera tal que el archivo '
      'comprimido resultante sea el de menor tamaño posible (es decir, que ocupe el menor tamaño en disco). El archivo comprimido se deberá ubicar en el mismo directorio ~/backup.\n'
      'Luego, descomprimirlo, para obtener nuevamente el archivo ~/backup/respado.tar en su tamaño original.',
      ['gzip -6 ~/backup/respaldo.tar\ngzip ~/backup/respaldo.tar', 'gzip -1 ~/backup/respaldo.tar\ngunzip ~/backup/respaldo.tar', 'gzip -9 ~/backup/respaldo.tar\ngzip ~/backup/respaldo.tar.gz',
       'gzip -d ~/backup/respaldo.tar\ngzip -1 ~/backup/respaldo.tar.gz', 'gzip -1 ~/backup/respaldo.tar\ngzip -9 ~/backup/respaldo.tar.gz', '✓gzip -9 ~/backup/respaldo.tar\ngzip -d ~/backup/respaldo.tar.gz',
       'gzip -1 ~/backup/respaldo.tar\ngzip -d ~/backup/respaldo.tar', 'gzip -9 ~/backup/respaldo.tar\ngzip  ~/backup/respaldo.tar.gz'],
      'gzip -9 da el archivo más chico (y tarda más). Para descomprimir, gzip -d (o gunzip) sobre el .gz: sin -d, gzip intenta comprimirlo otra vez.', pts='10,00', nota='-9 = el más chico · -d descomprime'),
    Q('Considerando la siguiente jerarquía de directorios y archivos a partir de su directorio de conexión:\nSuponiendo que usted se encuentra en el directorio ~/dir1/sdir1/ssdir1, '
      'crear un enlace duro del archivo ~/dir1/sdir1/ssdir1/file1, bajo el subdirectorio ~/dir2/sdir2. El nombre del enlace se deberá llamar file1_duro. Utilizar rutas relativas.',
      ['✓ln file1 ../../../dir2/sdir2/file1_duro', 'ln /home/estudiante2k10/dir1/sdir1/ssdir1/file1 file1_duro', 'ln -s file1 file1_duro', 'mv file1 file1_duro', 'ln file1 file1_duro',
       'ln -s ../../../file1 ../../../dir2/sdir2/file1_duro', 'cp -r ./ ../../file1_duro', 'ln ../../../file1 ../../../dir2/sdir2/file1_duro', 'cp file1 file1_duro',
       'cp ./dir1/sdir1/ssdir1/file1 ./dir2/sdir2/file1_duro'],
      'Desde ssdir1, file1 está ahí mismo; subiendo tres niveles (ssdir1 → sdir1 → dir1 → ~) se llega al directorio de conexión y de ahí a dir2/sdir2.', pts='10,00',
      pre=arbol((0, 'home', 1), (1, 'estudiante2k10', 1), (2, 'dir1', 1), (3, 'sdir1', 1), (4, 'ssdir1', 1), (5, 'file1', 0), (2, 'dir2', 1), (3, 'sdir2', 1), (2, 'backup', 1))),
    Q('Considerando la siguiente jerarquía de directorios y archivos a partir de su directorio de conexión:\nSuponiendo que usted se encuentra en el directorio ~/dir1, crear un enlace '
      'simbólico del archivo ~/dir1/file1, bajo el subdirectorio ~/dir2/sdir2. El nombre del enlace se deberá llamar file1_simb. Utilizar rutas relativas.',
      ['ln -s file1 ../dir2/sdir2/file1_simb', 'ln /home/estudiante2k10/dir1/sdir1/ssdir1/file1 file1_duro', 'ln ../file1 ../../../dir2/sdir2/file1_simb',
       'ln -s ../file1 ../../dir2/sdir2/file1_simb', 'ln -s file1 ./file1_simb', 'ln -s ../../../file1 ../../../dir2/sdir2/file1_duro', 'ln  ../file1 ../../dir2/sdir2/file1_simb',
       'ln -s file1 file1_duro', 'ln -s ../../../file1 ../../../dir2/sdir2/file1_simb', '✓ln -s ../../dir1/file1 ../dir2/sdir2/file1_simb'],
      'Un enlace simbólico guarda la ruta tal cual se escribió, y una ruta relativa se interpreta desde donde queda el enlace (~/dir2/sdir2), no desde donde se ejecutó ln. '
      'Desde ~/dir2/sdir2, ../../dir1/file1 llega a ~/dir1/file1. «ln -s file1 ../dir2/sdir2/file1_simb» deja un enlace roto que apunta a ~/dir2/sdir2/file1.', pts='10,00',
      pre=arbol((0, '/', 1), (1, 'home', 1), (2, 'estudiante2k10', 1), (3, 'dir1', 1), (4, 'file1', 0), (3, 'dir2', 1), (4, 'sdir2', 1), (3, 'backup', 1)),
      nota='la ruta del simbólico se lee desde donde queda el enlace (~/dir2/sdir2)'),
    Q('Mostrar la cantidad de archivos del directorio /bin tales que sus nombres estén conformados de la siguiente manera:\n1) Su primera letra sea la letra: "c"\n'
      '2) Su segunda letra sea la letra: "a" o la letra: "u".\n3) Su tercera letra sea la letra: "l" o la letra: "t".',
      ['ls -1 /bin | grep "c[a-u][l-t]" | wc -l', 'ls -1 /bin | grep "^c[a-u][l-t]" | wc -l', 'ls -li /bin | grep "c[a-u][l-t]$" | wc -l', '✓ls -1 /bin | grep "^c[a,u][l,t]" | wc -l',
       'ls -1 /bin | grep "c[a-u][l-t]$" | wc -l', 'ls -1 /bin | grep "^c[a-u][l,t]" | wc -l', 'ls -1 /bin | grep "c[a,u][l,t]" | wc -l', 'ls -1 /bin | grep "^c[a,u][l-t]" | wc -l',
       'ls -1 /bin | grep "c[a,u][l,t]$" | wc -l', 'ls -li /bin | grep "c[a,u][l,t]$" | wc -l'],
      '^c ancla al comienzo del nombre; [a,u] es a o u y [l,t] es l o t. [a-u] sería cualquier letra de la a a la u.', pts='10,00'),
    Q('Dado el archivo ~/resultados con el siguiente contenido:\nSabiendo a priori que sólo tenemos 5 registros, y que el primero es la cabecera. Teniendo en cuenta que hay 4 campos y que '
      'el separador de campos es el símbolo "*". Mostrar el puntaje más alto obtenido.',
      ['tail -5 ~/resultados | sort -t"*" -k4nr | tail -1 | cut -d":" -f4', '✓tail -5 ~/resultados | sort -t"*" -k4n | tail -1 | cut -d"*" -f4',
       'tail -5 ~/resultados | sort -t"*" -k4n | head -1 | cut -d":" -f4', 'tail -5 ~/resultados | sort -t"*" -k4n | wc -l', 'tail -4 ~/resultados | sort -t"*" -k4nr | head -5',
       'tail -5 ~/resultados | sort -t" " -k4 | tail -1 | cut -d":" -f4', 'tail -5 ~/resultados | sort -k4nr | head -1 | cut -d":" -f4', 'tail -5 ~/resultados | sort -t" " -k4 | wc -l',
       'tail -5 ~/resultados | sort -t":" -k4r | tail -1 | cut -d":" -f4', 'tail -4 ~/resultados | sort -t"*" -k3n | head -1 | cut -d":" -f4'],
      'tail -5 deja afuera la cabecera, sort -t"*" -k4n ordena por puntaje de menor a mayor, tail -1 toma el último (el más alto) y cut -d"*" -f4 muestra solo el puntaje.', pts='10,00',
      pre=archivo('Id*Nombre*Localidad*Puntaje', '3333*Lara*Córdoba*2500', '1111*Tina*Tanti*2900', '2222*Tovo*Tanti*1500', '5555*Lali*Quimilí*2200', '4444*Lila*Pilar*1900')),
    Q('A partir de su directorio de conexión, contar y mostrar la cantidad de enlaces duros al archivo cuyo número de i-nodo es igual a 55555.',
      ['find ~/ -inum 55555 -exec rm {} \\;', 'find ~/ -inum 55555 -exec wc {} \\;', 'find ~/ -size 55555 -exec rm {} \\;', 'find ~/ -uid 55555 -exec rm {} \\;',
       'find ~/ -size 55555 -exec cat {} \\;', '✓find ~/ -inum 55555 | wc -l', 'ls -l 5555', 'find ~/ -links 55555 -exec rm {} \\;', 'ls -i 5555', 'find ~/ -inum 55555 -exec cat {} \\;',
       'find ~/ -name 55555 -exec rm {} \\;'],
      'Todos los enlaces duros de un archivo comparten el i-nodo: find -inum 55555 los encuentra (uno por renglón) y wc -l los cuenta.', pts='10,00'),
    Q('Redireccionar el contenido de todos los archivos cuyo nombre tiene como prefijo "archi_", a otro archivo llamado restaurado. Si el archivo restaurado ya existía y tenía algún contenido, '
      'el mismo se deberá sobre escribir por el contenido de todos los archivos cuyo nombre comienzan con "archi_". Trabajar localmente dentro del directorio actual, y considerar que todos los '
      'archivos se encuentran también dentro del directorio actual.\nLuego, al archivo restaurado agregarle la fecha y hora del sistema, manteniendo en contenido que ya tenía.',
      ['✓cat ./archi_* > ./restaurado\ndate >> restaurado', 'cat ./archi_* 2> ./restaurado\ndate 2> restaurado', 'cat ./archi_* 1> ./restaurado\ndate 1> restaurado',
       'cat ./archi_* > ./restaurado\ndate > restaurado', 'find ./archi_* > ./restaurado\ndate >> restaurado', 'find ./archi_* >> ./restaurado\ndate >> restaurado',
       'cat ./archi_* 0> ./restaurado\ndate 0>> restaurado', 'cat ./archi_ 1> ./restaurado\ndate > restaurado'],
      '> (o 1>) reemplaza el contenido y >> agrega al final. 2> redirige los errores, no la salida. find mostraría los nombres, no el contenido.', pts='10,00', nota='&gt; pisa · &gt;&gt; agrega'),
    Q('Considerando la siguiente jerarquía de directorios a partir de su directorio de conexión:\nSuponiendo que se encuentra en su directorio de conexión, moverse al subdirectorio ssdir1. '
      'Desde allí, mostrar en forma paginada, a razón de 10 líneas por página el archivo /etc/passwd. Utilizar en TODOS los casos, rutas relativas.',
      ['mkdir ../dir1/sdir1/ssdir1\nmore -10 ../etc/passwd', 'cd dir1/sdir1/ssdir1\ncat ../../../etc/passwd', 'cd ../../../dir1/sdir1/ssdir1\nmore -10 /etc/passwd',
       'cd ../dir1/sdir1/ssdir1\nmore -10 ../etc/passwd', '✓cd dir1/sdir1/ssdir1\nmore -10 ../../../../../etc/passwd', 'cd ../../dir1/sdir1/ssdir1\ncat ../../../../etc/passwd',
       'cp dir1/sdir1/ssdir1\nls -l /etc/passwd', 'cd dir1/sdir1/ssdir1\nmore -10 ../../../etc/passwd'],
      'ssdir1 es /home/estudiante_2k10/dir1/sdir1/ssdir1: para llegar a / hay que subir cinco veces (ssdir1, sdir1, dir1, estudiante_2k10, home). more -10 pagina de a 10 líneas.',
      pts='10,00', pre=arbol((0, '/', 1), (1, 'etc', 1), (2, 'passwd', 0), (1, 'home', 1), (2, 'estudiante_2k10', 1), (3, 'dir1', 1), (4, 'sdir1', 1), (5, 'ssdir1', 1),
                             (3, 'dir2', 1), (4, 'sdir2', 1), (3, 'backup', 1)),
      nota='desde ssdir1 hasta / son 5 niveles: ../../../../../etc/passwd'),
    Q('Estando bajo su directorio de conexión, dividir el archivo ~/archivo en archivos de 10 líneas cada uno. El prefijo de cada archivo que se genere tras la división deberá ser "archi_". '
      'Mover todos los archivos resultantes de la división al directorio ~/backup.',
      ['split -b10 -a2 ~/archivo archi_\ncp archi_* ../backup', 'split -b10 -a2 ~/archivo archi_\nmv archi_* ~/backup', '✓split -10 ~/archivo archi_\nmv archi_* ~/backup',
       'split -b10 -a1 ~/archivo archi_\nln archi_* ~/backup/archi_*', 'split -10 -a2 ~/archivo archi_\nmv archi_* ../backup/archi_*', 'split -b10 ~/archivo archi_\nmv archi_ ~/backup/archivo',
       'split -l10 ~/archivo archi_\ncp archi_* ~/backup/archivo', 'split -l10 ~/archivo archi_\nmv archi_ ~/backup'],
      'split -10 (igual que -l 10) corta cada 10 líneas; -b10 cortaría cada 10 bytes. mv archi_* mueve todos los pedazos (sin el * buscaría un archivo llamado archi_).', pts='10,00'),
    Q('Suponiendo que usted se encuentra en su directorio de conexión, y que dispone del archivo respaldo.tar dentro del directorio ~/backup.\n'
      'Extraer dentro de su directorio de conexión todos los archivos que estuviesen respaldados en respaldo.tar.',
      ['tar tvf ~/ ~/backup/respaldo.tar', 'tar cvf ~/backup/respaldo.tar archivo1', 'tar cvf ~/backup/respaldo.tar ~/', 'tar xvf ~/ ~/backup/respaldo.tar', 'tar tvf ~/backup/respaldo.tar',
       'tar xvf ~/backup/respaldo.tar archivo1 archivo2 archivo3', 'tar cvf ~/backup/respaldo.tar', 'tar tvf ~/backup/respaldo.tar archivo1', 'tar cvf archivo1 ~/backup/respaldo.tar',
       '✓tar xvf ~/backup/respaldo.tar'],
      'tar x extrae en el directorio actual (el de conexión) y, sin nombrar archivos, extrae todos.', pts='10,00'),
]

# ───────────────────────── 2º parcial · viernes 4 de octubre de 2024 ─────────────────────────
FREE_2024 = free(961680, 942316, 19364, 0, 81268, 540548, 320500, 641180, 1028088, 0, 1028088)
FREE_SIM = free(4098952, 1740376, 2358576, 0, 70876, 882008, 787492, 3311460, 4157436, 0, 4157436)
SECUENCIAL = 'Los comandos se ejecutan secuencialmente'

P2_2024 = [
    Q('Dada la salida que genera el siguiente comando:\n<b>El valor 1028088 ubicado en la columna "total" es:</b>',
      ['El total de área swap utilizada sin incluir buffers y caché.', 'El porcentaje de memoria RAM utilizada.', 'El total memoria física más área swap utilizada.',
       'El total de área swap utilizada incluyendo buffers y caché.', 'El tamaño total de memoria RAM más el tamaño del área de swap.', 'El tamaño total de memoria RAM utilizada.',
       '✓El tamaño del área swap.', 'El tamaño total de memoria RAM libre.'],
      'La fila Swap muestra total (tamaño del área de intercambio), used y free; la fila Mem, lo mismo para la RAM.', pre=FREE_2024),
    Q('La técnica de la memoria virtual...',
      ['Permite que los procesos puedan acceder a las páginas de otros procesos, por lo tanto es de uso limitado',
       'Permite que se utilice directamente la memoria secundaria como memoria principal incluso por la U.C.P',
       'Permite que se ejecuten concurrentemente más procesos de los que cabrían en memoria física, no obstante ningún proceso puede ocupar más que la memoria física total disponible.',
       '✓Permite la ejecución de procesos que ocupan más que la memoria física disponible de forma totalmente transparente para el programador.'],
      'Con memoria virtual solo están en RAM las partes que se usan: un proceso puede ser más grande que la memoria física y el programador no se entera.', pts='6,30', sec='U4'),
    Q('Al ejecutarse la siguiente línea de ordenes:\n(ps ; date; pstree) > ~/archivo',
      ['Se muestran por pantalla las salidas de los comandos ps y date, y se redirecciona la salida del comando pstree a ~/archivo.', 'No se redirecciona la salida de ningún comando a ~/archivo.',
       '✓Las salidas correspondientes los comandos: ps, date y pstree se redireccionan a ~/archivo.', 'Sólo la salida del comando pstree se redirecciona a ~/archivo.'],
      'Los paréntesis forman un grupo de órdenes: la redirección se aplica a la salida de todo el grupo.'),
    Q('¿Cuál de estas operaciones en un sistema de paginación por demanda corre a cargo del hardware?',
      ['Colocar el valor adecuado en el bit de validez', 'Aplicación de la política de reemplazo de páginas', '✓Traducción de dirección lógica a dirección física', 'Confección de la tabla de páginas'],
      'La traducción la hace la MMU (hardware) en cada acceso a memoria. El reemplazo, la tabla de páginas y el bit de validez los maneja el SO.', pts='6,30', sec='U4'),
    Q('Dado un proceso que se encuentra ejecutándose en segundo plano, cuyo PID es 12345, y su número de tarea es 5.\nSeleccionar qué acción se debería ejecutar para poder "suspenderlo".',
      ['kill -SIGINT 12345', 'kill -SIGINT 5', 'kill -9 12345', 'Ctrl z', 'kill -SIGKILL 5', 'kill -2 12345', '✓kill -SIGSTOP 12345', 'Ctrl c'],
      'Suspender es la señal SIGSTOP (19) y se manda con kill al PID (o a %5, la tarea). Ctrl z solo sirve con el proceso en primer plano; SIGINT (2) y SIGKILL (9) lo terminan. '
      'kill 5 apuntaría al PID 5, no a la tarea 5.', nota='suspender = SIGSTOP (-19) · terminar = SIGINT (-2) o SIGKILL (-9)'),
    Q('En la transferencia de mensajes, qué elemento NO forma parte de la cabecera del mensaje?',
      ['Longitud', 'Destino', 'Origen', '✓Código de identificación del mensaje', 'CRC (Código de Redundancia Cíclica)'],
      'En el formato de la cátedra la cabecera lleva origen, destino, número de secuencia, CRC y longitud; después vienen los datos.', pts='6,20', sec='U3'),
    Q('Escribir la configuración necesaria para planificar mediante el comando crontab, la tarea de borrar todos los archivos regulares que existen en su directorio de conexión, los días '
      'viernes, durante la primera quincena del último trimestre del corriente año, a las 20:00 hs.',
      ['* 20 1-15 10,12 5 find ~/ -type f -exec rm {} \\;', '0 20 15 3 * find ~/ -type f -exec rm {} \\;', '* 20 1-15 10,12 * find ~/ -type f -exec rm {} \\;',
       '20 0 1,15 10,12 * find ~/ -type f -exec rm {} \\;', '* 20 15 3 5 find ~/ -type f -exec rm {} \\;', '0 20 1,15 10,12 5 find ~/ -type f -exec rm {} \\;',
       '0 20 15 3 5 find ~/ -type f -exec rm {} \\;', '✓0 20 1-15 10-12 5 find ~/ -type f -exec rm {} \\;'],
      'Campos: minuto (0), hora (20), día del mes (1-15), mes (10-12, octubre a diciembre) y día de la semana (5 = viernes). «1,15» serían solo los días 1 y 15 '
      'y «*» en el minuto lo correría cada minuto de las 20.', nota='min hora día-mes mes día-semana → 0 20 1-15 10-12 5'),
    Q('Genere un archivo llamado file3_swap bajo el directorio /var, para luego ser utilizado como archivo de intercambio. Este archivo deberá manejar 1024 bloques de 32KiB cada uno.',
      ['dd if=/dev/zero of=/var/file3_swap bs=32768k count=1024', 'dd if=/dev/zero of=/var/file3_swap bs=1024 count=32K', 'dd if=/var/file3_swap of=/dev/zero bs=32768 count=2048',
       'dd if=/dev/zero of=/var/file3_swap bs=32 count=1024', 'dd if=/dev/zero of=/var/file3_swap bs=2048 count=32768', '✓dd if=/dev/zero of=/var/file3_swap bs=32K count=1024',
       'dd if=/var/file3_swap of=/dev/zero bs=2048 count=1K', 'dd if=/dev/zero of=/var/file3_swap bs=64k count=2048'],
      'dd copia de if (entrada: /dev/zero, ceros) a of (el archivo nuevo): bs es el tamaño de cada bloque (32K) y count la cantidad de bloques (1024).', nota='bs = tamaño del bloque · count = cuántos bloques'),
    Q('Aumente la prioridad por defecto en 10 puntos del proceso asociado a una temporización de 20 minutos en el momento de lanzar su ejecución en segundo plano. '
      'El resultado es que el valor de PRI para el proceso asociado a dicha temporización tome el valor 70.',
      ['renice -10 sleep 20m &', 'nice --70 sleep 20m &', 'nice -70 sleep 20m &', 'renice +10 sleep 20m &', 'nice -10 sleep 20m', 'nice -10 sleep 20m &', '✓nice --10 sleep 20m &',
       'renice +70 sleep 20m &'],
      'nice se usa al lanzar el proceso y renice con uno que ya corre (por PID). En nice el número va después de un guion: «nice -10» suma 10 (baja la prioridad) y «nice --10» resta 10 '
      '(PRI = 80 + NI = 70, sube la prioridad). & lo manda a segundo plano.', nota='PRI = 80 + NI → NI = −10 → nice --10'),
    Q('Generar x informes en total, sobre memoria física, de intercambio, compartida y de buffer. La frecuencia entre cada informe debe ser de 2 segundos. El tiempo total en el que se '
      'deberán terminar de imprimir por pantalla todos los informes es 12 segundos.',
      ['free -s2 -c6', 'free -s6 -c2', 'free -s12 -c2', '✓free -s2 -c7', 'free -s2 -c12', 'free -s2 -c5', 'free -s7 -c2', 'free 12 2'],
      'El primer informe sale en el segundo 0 y después uno cada 2 s: 0, 2, 4, 6, 8, 10 y 12 → 7 informes (12 / 2 + 1).', nota='0, 2, 4, 6, 8, 10, 12 → 7 informes'),
    Q('¿Cuál de estos tamaños de página es más apropiado para los sistemas actuales?',
      ['1 Byte', '✓2048 bytes.', '65536 bytes.', '5000 bytes.'],
      'La página tiene que ser potencia de 2 (5000 no sirve) y chica, para no desperdiciar en fragmentación interna; 1 byte haría la tabla de páginas gigante. De las opciones, 2048.',
      pts='6,30', sec='U4'),
    Q('Disminuya la prioridad por defecto en 10 puntos del proceso cuyo PID es igual a 12345. El resultado es que el valor de PRI para el proceso asociado a dicha temporización tome el valor 90.',
      ['✓renice +10 12345', 'renice -10 12345', 'nice --10 12345', 'nice +10 12345', 'nice -10 12345'],
      'El proceso ya existe (tiene PID): renice. +10 sube el NI, o sea que baja la prioridad: PRI = 80 + 10 = 90.'),
    Q('Generar 5 informes en total sobre procesos, uso de memoria, intercambio, uso de CPU. La frecuencia entre cada uno deberá ser de 1 minuto.',
      ['vmstat 1 5', 'vmstat 5 60', 'free 60 5', 'free 5 60', '✓vmstat 60 5', 'free 5 1', 'vmstat 5 1', 'free 1 5'],
      'vmstat informa procesos, memoria, swap, E/S y CPU; recibe primero el intervalo en segundos (60) y después la cantidad (5). free solo informa memoria.', nota='vmstat intervalo cantidad'),
    Q('Al ejecutar: chmod g=xr,u=w archivo',
      ['Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Todos los restantes permisos quedan denegados. automáticamente.',
       'Se asignan permisos de ejecución y escritura al grupo, y permiso de escritura al dueño. Todos los restantes permisos quedan denegados. automáticamente.',
       'Ninguna de las respuestas es correcta.',
       'Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Todos los restantes permisos quedan sin cambios.',
       '✓Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Los restantes permisos del grupo y el dueño quedan automáticamente denegados, en tanto que los permisos de los otros quedan sin cambios.'],
      '«=» deja exactamente esos permisos en la clase nombrada (lo demás de esa clase se quita); las clases que no se nombran (acá, los otros) no cambian. «+» y «−» agregan o quitan sin tocar el resto.'),
    Q('En un Mapa de Bits:...',
      ['Ocupa menos espacio que la lista enlazada', '✓Todas son correctas', 'Requiere 1 bit por cada bloque de disco', 'Un disco con N bloques, necesita un mapa de bits con N bits'],
      'Para administrar los bloques libres, el mapa de bits usa un bit por bloque (N bloques → N bits) y en general ocupa menos que la lista enlazada de bloques libres.', pts='6,20', sec='U2'),
    Q('En la implementación de hilos a nivel de usuario, quien se encarga de mantener el contexto de los hilos es:',
      ['✓La biblioteca de hilos', 'El kernel del sistema operativo', 'El administrador de tareas', 'El administrador de memoria'],
      'En los ULT todo el trabajo de los hilos (crearlos, planificarlos, guardar y restaurar su contexto) lo hace una biblioteca en modo usuario; el núcleo no sabe que existen.', pts='6,30', sec='U3'),
    Q('En el Procesamiento Paralelo, quienes tienen una Memoria Distribuída Débilmente acoplada?',
      ['✓Las Agrupaciones o Clústers', '', 'La arquitectura Maestro / Esclavo', 'El Multiprocesamiento Simétrico SMP'],
      'Los clústers son computadoras completas, cada una con su memoria, unidas por una red: memoria distribuida, débilmente acoplados. SMP y maestro/esclavo comparten la memoria.',
      pts='6,20', sec='U3'),
    Q('Cuál de las siguientes es una característica del planificador a mediano plazo:',
      ['Es el planificador que se ejecuta con menor frecuencia', 'Selecciona un proceso de la cola de listos y les asigna el procesador',
       '✓Es el que se encarga de suspender y activar procesos entre la memoria RAM y el disco', 'Es el que permite controlar el grado de multiprogramación'],
      'El de mediano plazo hace el intercambio (swapping): suspende y reactiva procesos entre RAM y disco. El de largo plazo es el menos frecuente y controla el grado de multiprogramación; '
      'el de corto plazo elige de la cola de listos.', pts='6,20', sec='U3'),
]

# ───────────────────────── 2º parcial · simulacro de laboratorio (lunes 30 de septiembre de 2024) ─────────────────────────
P2_SIM1 = [
    Q('Realice un shell script que permita realizar lo siguiente:\na) Leer por teclado un texto.\nb) Leer por teclado el nombre de un archivo a crear bajo su directorio de conexión.\n'
      'c) Bajo su directorio de conexión, crear el archivo regular cuyo nombre sea el que se haya leído por teclado en el punto b), de manera tal que el contenido de este archivo sea lo que '
      'se leyó por teclado en el punto a).\nd) Informar mediante el uso de comandos secuenciales, condicionales, tuberías, o grupos de órdenes, según corresponda, si se pudo o no crear el archivo.\n'
      'Adjuntar el archivo correspondiente al shell script requerido, o copiar el código del shell script en el área de texto de esta consigna.',
      None, '', tipo='script', pts='1,00', script='p2-simulacro-1-archivo.sh', entrada='Hola, esto es una prueba\nsaludo.txt\n'),
    Q('Genere un archivo llamado file2_swap bajo el directorio /var, para luego ser utilizado como archivo de intercambio. Este archivo deberá manejar 8192 bloques, de manera tal que el '
      'tamaño total del archivo sea de 256 MiB.',
      ['dd if=/dev/zero of=/var/file2_swap bs=256M count=8192', 'dd if=/dev/zero of=/var/file2_swap bs=8192 count=32', 'dd if=/dev/zero of=/var/file2_swap bs=64K count=8192',
       '✓dd if=/dev/zero of=/var/file2_swap bs=32K count=8192', 'dd if=/dev/zero of=/var/file2_swap bs=8192 count=64', 'dd if=/dev/zero of=/var/file2_swap bs=8192 count=256M',
       'dd if=/dev/zero of=/var/file2_swap bs=8192 count=16K', 'dd if=/dev/zero of=/var/file2_swap bs=16K count=8192'],
      '256 MiB / 8192 bloques = 262144 bytes / 8 = 32 KiB por bloque → bs=32K count=8192.', pts='1,00', nota='256 MiB / 8192 = 32 KiB → bs=32K'),
    Q('Genere un archivo llamado file1_swap bajo el directorio /var, para luego ser utilizado como archivo de intercambio. Este archivo deberá manejar x bloques de 256 KiB cada uno, de '
      'manera tal que el tamaño total del archivo sea de 512 MiB.',
      ['dd if=/dev/zero of=/var/file1_swap bs=256 count=512', 'dd if=/dev/zero of=/var/file1_swap bs=256 count=512K', '✓dd if=/dev/zero of=/var/file1_swap bs=256K count=2048',
       'dd if=/dev/zero of=/var/file1_swap bs=1024 count=512K', 'dd if=/dev/zero of=/var/file1_swap bs=256K count=512', 'dd if=/dev/zero of=/var/file1_swap bs=256K count=1024',
       'dd if=/dev/zero of=/var/file1_swap bs=2048 count=512K', 'cp if=/dev/zero of=/var/file1_swap bs=256K count=1024'],
      '512 MiB = 524288 KiB; 524288 / 256 = 2048 bloques → bs=256K count=2048.', pts='1,00', nota='512 MiB = 524288 KiB · 524288 / 256 = 2048'),
    Q('Genere un archivo llamado file3_swap bajo el directorio /var, para luego ser utilizado como archivo de intercambio. Este archivo deberá manejar 4096 bloques de 16KiB cada uno.',
      ['dd if=/var/file3_swap of=/dev/zero bs=16384 count=4096', 'dd if=/dev/zero of=/var/file3_swap bs=4096 count=16384', 'dd if=/dev/zero of=/var/file3_swap bs=16 count=4096',
       'dd if=/var/file3_swap of=/dev/zero bs=4096 count=16K', 'dd if=/dev/zero of=/var/file3_swap bs=16384K count=4096', '✓dd if=/dev/zero of=/var/file3_swap bs=16K count=4096',
       'dd if=/dev/zero of=/var/file3_swap bs=4096 count=16K', 'dd if=/dev/zero of=/var/file3_swap bs=4096 count=16384K'],
      'bs es el tamaño del bloque (16K) y count la cantidad (4096). bs=4096 count=16K da el mismo tamaño total pero con otros bloques; las que tienen if=/var/file3_swap van al revés.', pts='1,00'),
    Q('Aumentar la prioridad por defecto en 14 puntos del proceso cuyo PID es igual a 12345. El resultado es que el valor de PRI para el proceso asociado a dicha temporización tome el valor 66.',
      ['nice +14 12345', 'nice -14 12345', 'renice +14 12345', 'nice --14 12345', '✓renice -14 12345'],
      'Ya está corriendo (tiene PID) → renice. Aumentar la prioridad es bajar el NI: −14 → PRI = 80 − 14 = 66.', pts='1,00'),
    Q('Al ejecutar: chmod og=rx archivo',
      ['Se asignan permisos de ejecución y escritura al grupo y a los otros. Los restantes permisos de los otros y del grupo quedan denegados automáticamente. Los permisos del dueño quedan sin cambios.',
       'Ninguna de las respuestas es correcta.', 'Se asignan permisos de ejecución y lectura al grupo y a los otros. Todos los restantes permisos quedan sin cambios.',
       'Se asignan permisos de ejecución y lectura al grupo y a los otros. Los restantes permisos de los otros y del grupo, y los permisos del dueño quedan denegados automáticamente.',
       '✓Se asignan permisos de ejecución y lectura al grupo y a los otros. Los restantes permisos de los otros y del grupo quedan denegados automáticamente. Los permisos del dueño quedan sin cambios.'],
      '«og=rx» deja exactamente r y x al grupo y a los otros (se les quita la w); el dueño no se nombra, así que no cambia.', pts='1,00'),
    Q('Al ejecutar: chmod g+xr,u+w archivo',
      ['Se asigna permiso de ejecución y lectura al grupo, y permiso de escritura a los otros. Todos los restantes permisos quedan sin cambios.',
       'Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Todos los restantes permisos quedan denegados automáticamente.',
       'Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Los restantes permisos del grupo y el dueño quedan automáticamente denegados, en tanto que los permisos de los otros quedan sin cambios.',
       '✓Se asignan permisos de ejecución y lectura al grupo, y permiso de escritura al dueño. Todos los restantes permisos quedan sin cambios.'],
      '«+» agrega los permisos nombrados y no toca nada más (u es el dueño, no los otros).', pts='1,00'),
    Q('Escribir la configuración necesaria para planificar mediante el comando crontab, la tarea de borrar todos los archivos regulares que existen en su directorio de conexión, durante la '
      'primera semana de los siguientes meses: febrero, agosto y octubre del corriente año, a las 18:15 hs.',
      ['✓15 18 1-7 2,8,10 * find ~/ -type f -exec rm {} \\;', '15 18 * 2,8,10 * find ~/ -type f -exec rm {} \\;', '15 18 2,8-10 1-7 * find ~/ -type f -exec rm {} \\;',
       '15 18 * 2,8,10 7 find ~/ -type f -exec rm {} \\;', '18 15 */7 2,8-10 * find ~/ -type f -exec rm {} \\;', '18 15 7 2-8 * find ~/ -type f -exec rm {} \\;',
       '18 15 7 1,2,8,10 * find ~/ -type f -exec rm {} \\;', '15 18 1,7 2,8-10 * find ~/ -type f -exec rm {} \\;'],
      'Minuto 15, hora 18, días 1 a 7, meses 2, 8 y 10 (separados por coma; 8-10 incluiría septiembre) y cualquier día de la semana.', pts='1,00', nota='15 18 1-7 2,8,10 *'),
    Q('Disminuya la prioridad por defecto en 8 puntos del proceso cuyo PID es igual a 12345. El resultado es que el valor de PRI para el proceso asociado a dicha temporización tome el valor 88.',
      ['nice --8 12345', '✓renice +8 12345', 'nice +8 12345', 'nice -8 12345', 'renice -8 12345'],
      'Proceso que ya corre → renice; disminuir la prioridad es subir el NI: +8 → PRI = 88.', pts='1,00'),
    Q('Generar x informes en total, sobre memoria física, de intercambio, compartida y de buffer. La frecuencia entre cada informe debe ser de 3 segundos. El tiempo total en el que se '
      'deberán terminar de imprimir por pantalla todos los informes es 15 segundos.',
      ['free -s15 -c3', 'free -s15 -c6', 'free -s15 -c5', 'free -s5 -c3', 'free -s6 -c3', '✓free -s3 -c6', 'free -s3 -c15', 'free -s3 -c5'],
      'Informes en los segundos 0, 3, 6, 9, 12 y 15 → 6 informes (15 / 3 + 1), cada 3 s: free -s3 -c6.', pts='1,00', nota='0, 3, 6, 9, 12, 15 → 6'),
    Q('Generar 5 informes en total, sobre memoria física, de intercambio, compartida y de buffer. El tiempo total en el que se deberán terminar de imprimir por pantalla todos los informes es 20 segundos.',
      ['✓free -s5 -c5', 'free -s4 -c5', 'free -s20 -c5', 'vmstat -s5 -c5', 'free -s5 -c30', 'free 4 5', 'vmstat -s20 -c5', 'free 5 4'],
      '5 informes dejan 4 intervalos entre el primero (segundo 0) y el último (segundo 20): 20 / 4 = 5 s.', pts='1,00', nota='5 informes → 4 intervalos → 20 / 4 = 5 s'),
    Q('Generar 10 informes en total, sobre memoria física, de intercambio, compartida y de buffer. La frecuencia entre cada informe a generar deberá ser de 2 segundos.',
      ['free -s2 -c6', 'vmstat -s10 -c2', 'vmstat 10 2', 'free -s10 -c2', 'free -s6 -c2', '✓free -s2 -c10', 'free 6 2', 'vmstat 10 2 20'],
      'free -s es el intervalo en segundos y -c la cantidad de informes.', pts='1,00'),
    Q('a) Realice una temporización de 3 minutos en segundo plano.\nb) Suponiendo que el PID del proceso asociado a dicha temporización es 12345, y su número de tarea es igual a 1, realizar '
      'luego lo siguiente:\nb.1) Relanzar su ejecución en primer plano.\nb.2) Suspender su ejecución.\nb.3) Consultar el listado de los procesos suspendidos y en segundo plano.',
      ['a) sleep 3m &\nb.1) bg 1\nb.2) kill -9 12345\nb.3) jobs', 'a) sleep 3m\nb.1) fg 1\nb.2) se presionan las teclas Ctrl z\nb.3) ps',
       'a) sleep 3m &\nb.1) fg 1\nb.2) kill -9 12345\nb.3) jobs', '✓a) sleep 3m &\nb.1) fg 1\nb.2) se presionan las teclas Ctrl z\nb.3) jobs',
       'a) sleep 3m\nb.1) bg 1\nb.2) se presionan las teclas Ctrl z\nb.3) jobs'],
      '& lo lanza en segundo plano, fg lo trae a primer plano, Ctrl z suspende al que está en primer plano y jobs lista las tareas suspendidas y en segundo plano. kill -9 lo terminaría.', pts='1,00'),
    Q('Aumente la prioridad por defecto en 12 puntos del proceso asociado a una temporización de 20 minutos en el momento de lanzar su ejecución en segundo plano. El resultado es que el valor '
      'de PRI para el proceso asociado a dicha temporización tome el valor 68.',
      ['nice -12 sleep 20m &', 'nice -12 sleep 20m', 'renice +12 sleep 20m &', '✓nice --12 sleep 20m &', 'renice -12 sleep 20m &'],
      'Al lanzarlo → nice. NI = −12 → se escribe «nice --12» (el primer guion es el de la opción). PRI = 80 − 12 = 68.', pts='1,00'),
    Q('Disminuya la prioridad por defecto en 15 puntos del proceso asociado a una temporización de 20 minutos en el momento de lanzar su ejecución en segundo plano. El resultado es que el valor '
      'de PRI para el proceso asociado a dicha temporización tome el valor 95.',
      ['renice -15 sleep 20m &', 'nice -15 sleep 20m', '✓nice -15 sleep 20m &', 'renice +15 sleep 20m &', 'nice --15 sleep 20m &'],
      '«nice -15» suma 15 al NI (baja la prioridad): PRI = 80 + 15 = 95. Sin & no queda en segundo plano.', pts='1,00'),
    Q('Listar la siguiente información de los procesos que se estén ejecutando en el sistema: PID, TIME, TTY, COMMAND, UID, PPID, C, STIME.',
      ['✓ps -ef', 'top', 'cat /proc/meminfo', 'pstree'],
      'ps -e muestra todos los procesos y -f el formato completo: UID, PID, PPID, C, STIME, TTY, TIME y CMD.', pts='1,00'),
]

# ───────────────────────── 2º parcial · simulacro 2 adicional (jueves 3 de octubre de 2024) ─────────────────────────
P2_SIM2 = [
    Q('Dada la salida que genera el siguiente comando:\n<b>2358576 es:</b>',
      ['Buffers y caché libre', 'Memoria virtual libre', '✓Memoria física libre', 'Memoria de intercambio libre'],
      'Está en la fila Mem, columna free: memoria física (RAM) libre.', pts='1,00', pre=FREE_SIM),
    Q('Dada la salida que genera el siguiente comando:\n<b>1740376 es:</b>',
      ['El tamaño total del área de swap', 'El total de memoria física utilizada sin incluir buffers y caché', 'El total swap utilizada incluyendo buffers y caché', 'El tamaño total de la memoria física',
       'El tamaño total del área de swap utilizada', 'El total de memoria virtual utilizada', '✓El total de memoria física utilizada incluyendo buffers y caché',
       'El tamaño total de swap utilizada sin incluir buffers y caché'],
      'Fila Mem, columna used: la RAM usada contando buffers y caché. Sin buffers y caché es el valor de la fila «-/+ buffers/cache» (787492).', pts='1,00', pre=FREE_SIM),
    Q('Dada la siguiente línea de comandos:\n<b>comando1 &amp;&amp; comando2</b>',
      ['El segundo comando se ejecuta si la ejecución del primer comando fracasa', 'El segundo comando se ejecuta cualquiera sea el resultado de la ejecución correspondiente al primer comando',
       '✓El segundo comando se ejecuta si la ejecución del primer comando fue exitosa', 'Los comandos se ejecutan concurrentemente', 'La salida del primer comando pasa como entrada del segundo comando',
       'El primer comando se ejecutaría únicamente si la ejecución del segundo comando fracasa', 'El primer comando se ejecutaría sólo si se cumple la condición que el segundo comando se ejecute con éxito',
       SECUENCIAL],
      '&& es el «y» condicional: el segundo solo corre si el primero terminó bien (código de salida 0).', pts='1,00'),
    Q('Dada la siguiente línea de comandos:\n<b>comando1 || comando2</b>',
      ['El segundo comando se ejecuta si el primer comando se ejecuta exitosamente', 'El segundo comando se ejecuta cualquiera sea el resultado de la ejecución correspondiente al primer comando',
       '✓El segundo comando se ejecuta sólo si la ejecución del primer comando fracasa', 'El primer comando se ejecutaría únicamente si el la ejecución del segundo comando fracasa',
       'El primer comando se ejecuta sólo si la ejecución del segundo comando es exitosa.', SECUENCIAL, 'Ambos comandos se ejecutan siempre en forma concurrente',
       'La salida del primer comando pasa como entrada del segundo comando'],
      '|| es el «o» condicional: el segundo corre solo si el primero falló.', pts='1,00'),
    Q('Dada la siguiente línea de comandos:\n<b>comando1; comando2</b>',
      ['La salida del primer comando es redireccionada a un archivo.', '✓' + SECUENCIAL, 'El segundo comando se ejecuta si la ejecución del primer comando fracasa',
       'El primer comando se ejecuta sólo si la ejecución del segundo comando es exitosa', 'Ambos comandos se ejecutan en forma concurrente', 'La salida del primer comando pasa como entrada del segundo comando',
       'El primer comando se ejecuta sólo si la ejecución del segundo comando fracasa', 'El segundo comando se ejecuta si el primer comando se ejecuta exitosamente'],
      'El punto y coma separa órdenes secuenciales: corre una y después la otra, sin condición.', pts='1,00'),
    Q('Al ejecutarse la siguiente línea de ordenes:\n<b>date ; pwd &gt; ~/archivo</b>',
      ['✓Sólo la salida del comando date se muestra por pantalla y la salida del comando pwd se redirecciona a ~/archivo.',
       'Las salidas correspondientes tanto al comando date y como al comando pwd se muestran por pantalla. No hay redireccionamiento alguno a ~/archivo.',
       'No se muestra ninguna salida por pantalla.  Las salidas correspondientes tanto al comando date y como al comando pwd se redireccionan a ~/archivo.',
       'Sólo la salida del comando pwd se muestra por pantalla y la salida del comando date se redirecciona a ~/archivo.'],
      'Sin paréntesis, la redirección es solo del último comando (pwd); date sale por pantalla.', pts='1,00'),
    Q('Al ejecutarse la siguiente línea de ordenes:\n<b>(date ; pwd) &gt; ~/archivo</b>',
      ['✓No se muestra ninguna salida por pantalla.  Las salidas correspondientes tanto al comando date y como al comando pwd se redireccionan a ~/archivo.',
       'Las salidas correspondientes tanto al comando date y como al comando pwd se muestran por pantalla. No hay redireccionamiento alguno a ~/archivo.',
       'Sólo la salida del comando date se muestra por pantalla y la salida del comando pwd se redirecciona a ~/archivo.',
       'Sólo la salida del comando pwd se muestra por pantalla y la salida del comando date se redirecciona a ~/archivo.'],
      'Con paréntesis es un grupo de órdenes: la redirección toma la salida de los dos.', pts='1,00'),
    Q('<b>Dado un proceso que se encuentra suspendido, cuyo PID es 2222, y su número de tarea es 2.\nSeleccionar la línea de comandos correcta para poder reanudar su ejecución en segundo plano.</b>',
      ['kill -SIGINT 2', 'Ctrl z', 'kill -SIGINT 2222', '✓bg 2', 'Ctrl c', 'kill -SIGINT %2', 'jobs', 'fg 2'],
      'bg reanuda una tarea suspendida en segundo plano y fg, en primer plano. Reciben el número de tarea.', pts='1,00', nota='bg → 2º plano · fg → 1º plano'),
    Q('<b>Dado un proceso que se encuentra suspendido, cuyo PID es 4444, y su número de tarea es 4.\nSeleccionar la línea de comandos correcta para poder reanudar su ejecución en primer plano.</b>',
      ['Ctrl c', 'Ctrl z', 'kill -SIGINT 4444', 'kill -SIGINT 4', '✓fg 4', 'kill -SIGINT %4', 'jobs', 'bg 4'],
      'fg trae la tarea a primer plano y la reanuda.', pts='1,00'),
    Q('<b>Dado un proceso que se encuentra ejecutándose en segundo plano, cuyo PID es 12345, y su número de tarea es 1.\nSeleccionar qué acción se debería ejecutar para poder "suspenderlo".</b>',
      ['✓kill -19 12345', 'kill -SIGINT 1', 'Ctrl z', 'kill -SIGSTOP 1', 'Ctrl c', 'kill -9 12345', 'kill -2 12345', 'kill -SIGKILL 1'],
      'La señal 19 es SIGSTOP (suspender). Con kill va el PID, o %1 si se usa el número de tarea: «kill -SIGSTOP 1» apuntaría al PID 1. Ctrl z no llega a un proceso en segundo plano.',
      pts='1,00', nota='kill va con el PID; la tarea, con %'),
    Q('<b>Dado un proceso que se encuentra ejecutándose en segundo plano, cuyo PID es 12345, y su número de tarea es 1.\nSeleccionar qué acción se debería ejecutar para poder "matarlo" desde la misma terminal en la que se está ejecutando.</b>',
      ['kill -19 1', 'Ctrl z', 'kill -2 1', '✓kill -SIGKILL 12345', 'kill -SIGSTOP 12345', 'kill -9 1', 'Ctrl c', 'kill -SIGINT 12345'],
      'SIGKILL (9) termina el proceso sin que lo pueda ignorar. Ctrl c solo llega al de primer plano, y «kill -9 1» apuntaría al PID 1.', pts='1,00'),
    Q('<b>Dado un proceso que se encuentra ejecutándose en primer plano, cuyo PID es 12345.\nSeleccionar qué acción se debería ejecutar para poder "suspenderlo" desde la misma terminal en la que se está ejecutando.</b>',
      ['kill -9 12345', 'kill -2 12345', 'kill -19 12345', 'Ctrl c', 'kill -SIGSTOP 12345', '✓Ctrl z', 'kill -SIGKILL 12345', 'kill -SIGINT 12345'],
      'Con el proceso en primer plano la terminal está ocupada: lo único que se puede hacer desde ahí es Ctrl z (suspender) o Ctrl c (interrumpir).', pts='1,00'),
    Q('<b>Dado un proceso que se encuentra ejecutándose en primer plano, cuyo PID es 12345.\nSeleccionar qué acción se debería ejecutar para poder "matarlo" desde la misma terminal en la que se está ejecutando.</b>',
      ['kill -9 12345', 'kill -SIGSTOP 12345', 'Ctrl z', 'kill -SIGKILL 12345', 'kill -2 12345', 'kill -19 12345', 'kill -SIGINT 12345', '✓Ctrl c'],
      'Desde la misma terminal, con el proceso en primer plano, no se puede escribir un kill: Ctrl c le manda SIGINT y lo termina.', pts='1,00'),
    Q('<b>Dado un proceso que se encuentra ejecutándose en segundo plano, cuyo PID es 3333, y su número de tarea es 3.\nSeleccionar la línea de comandos correcta para poder suspenderlo.</b>',
      ['Ctrl c', 'kill -SIGKILL %3333', 'kill -SIGINT %3333', 'kill -SIGINT 3', 'Ctrl z', 'kill -19 %3333', '✓kill -19 %3', 'kill -19 3'],
      '19 = SIGSTOP y %3 es la tarea 3 (sin % sería el PID 3; %3333 sería la tarea 3333).', pts='1,00'),
    Q('Dada la salida que genera el siguiente comando:\n<b>4157436 ubicado en la columna "total" es:</b>',
      ['El porcentaje de RAM utilizada', 'El total de área swap utilizada sin incluir buffers y caché.', 'La cantidad de memoria física utilizada.', 'La cantidad de memoria física libre.',
       'El total de área swap utilizada incluyendo buffers y caché.', 'El total memoria física más área swap utilizada.', '✓El tamaño del área swap.', 'El tamaño total de memoria física.'],
      'Fila Swap, columna total: el tamaño del área de intercambio.', pts='1,00', pre=FREE_SIM),
    Q('<b>Generar tres informes en total sobre procesos, uso de memoria, intercambio, uso de CPU. La frecuencia entre cada uno deberá ser de dos minutos.</b>',
      ['vmstat 3 120', 'vmstat 3 2', '✓vmstat 120 3', 'vmstat 2 3', 'free 120 3', 'free 3 2', 'free 3 120', 'free 2 3'],
      'vmstat intervalo cantidad: 120 segundos, 3 informes. free no informa procesos ni CPU.', pts='1,00'),
]

# ───────────────────────── 3º parcial · simulacro de laboratorio (noviembre de 2024) ─────────────────────────
ENTREGA = ('<u>Condiciones generales de entrega:</u>\nSe deberá generar un archivo regular y renombrarlo con el siguiente formato: <b>legajo-apellido-nombre</b>. Este archivo se deberá '
           'adjuntar al cuestionario del tercer parcial como respuesta a esta consigna, y deberá contener la codificación completa correspondiente a la resolución del shell script requerido.')
P3_SIM = [
    Q('<b>Shell script de auto evaluación final.</b>\nRealice un shell script que permita que el usuario seleccione y realice todas las siguientes acciones, hasta que decida finalizar:\n'
      'a) Evaluar para cada uno de los argumentos posicionales recibidos al ejecutar el shell script si corresponde a un directorio, y en tal caso, mostrar la cantidad de archivos regulares '
      'que contiene. En caso de no haberse recibido al menos un argumento posicional o que ninguno haya correspondido a un directorio válido, informar la situación según corresponda.\n'
      'b) Leer n números por teclado. La cantidad n se deberá leer por teclado previamente, validando mediante una estructura repetitiva que sea mayor que 0 (en caso contrario, repetir la lectura). '
      'Mostrar el porcentaje de números pares e impares sobre el total de los n números leídos por teclado.\n'
      'c) Mostrar la última línea de cada uno de los archivos regulares de un directorio, cuya ruta se deberá leer por teclado. Validar el directorio mediante un ciclo. Utilizar ciclo for para '
      'procesar los archivos de dicho directorio.\nd) Salir.\n\n' + ENTREGA,
      None, '', tipo='script', pts='30,00', script='p3-simulacro-1-autoevaluacion.sh', entrada='a\nb\n0\n4\n7\n12\n5\n8\nc\nnoexiste\nnotas\nd\n'),
    Q('Realizar un shellscript, gestionado mediante menú de opciones, que permita realizar las siguientes tareas:\n'
      'a) A partir de un directorio cuya ruta se recibe como primer parámetro posicional, calcular y mostrar el porcentaje entero de archivos regulares dentro de éste. En caso de no recibirse '
      'ningún parámetro posicional, o en caso de que el primer parámetro posicional recibido no sea la ruta a un directorio válido, mostrar los mensajes correspondientes.\n'
      'Consideraciones: no se deberá leer por teclado la ruta a un directorio válido en ninguno de los dos últimos casos mencionados anteriormente.\n'
      'b) Dar de alta a un usuario cuyo nombre se deberá leer por teclado. Validar que el nombre ingresado no esté registrado en el archivo correspondiente. En caso de haberse leído por teclado '
      'un nombre de usuario ya existente, se deberá volver a solicitar el ingreso de otro nombre de usuario hasta que se haya leído algún nombre no existente dentro del archivo en el cual se '
      'registran los usuarios. El Shell que se le deberá asignar al momento de dar de alta a dicho usuario es: /bin/bash. Informar si se pudo realizar el alta requerida o no.\n'
      'c) Mostrar el espacio estimado de uso de disco del directorio recibido como primer parámetro. En caso de no recibirse un directorio válido como primer parámetro o en caso de no haberse '
      'recibido ningún parámetro posicional, se deberá leer por teclado un directorio válido; volver a solicitar el ingreso de este en caso de que no haya sido válido el directorio leído por teclado. '
      'Mostrar sólo el tamaño total del directorio en formato legible (K, M, G, por ejemplo). Consideraciones: no se deberá mostrar el uso estimado de disco de cada uno de los archivos que '
      'contuviese este directorio.\nd) Salir del programa.',
      None, '', tipo='script', pts='30,00', script='p3-simulacro-2-alta-de-usuario.sh', entrada='a\nb\nroot\nalumno_sop\nc\nd\n'),
    Q('Realizar un shellscript, gestionado mediante menú de opciones, que permita realizar las siguientes tareas:\n'
      'a) Determinar la cantidad de rutas a archivos regulares que se reciben como parámetros posicionales. Se deberán tomar todos los parámetros posicionales recibidos al momento de ejecutar el '
      'shellscript; evaluar cada uno si corresponde a la ruta de un archivo regular, y en tal caso, contarlo.\n'
      'b) Dar de alta a un grupo cuyo nombre se deberá leer por teclado. Validar que el nombre ingresado no esté registrado en el archivo correspondiente. En caso de haberse leído por teclado un '
      'nombre de grupo ya existente, se deberá volver a solicitar el ingreso de otro nombre de grupo hasta que se haya leído algún nombre no existente dentro del archivo en el cual se registran los '
      'grupos. Finalmente, agregar al usuario que ejecuta el shellscript al grupo acabado de crear.\n'
      'c) Mostrar para cada sistema de archivos montado: la cantidad de i-nodos usados, la cantidad de i-nodos libres, el porcentaje de i-nodos usados, y el punto de montaje.\nd) Salir del programa.',
      None, '', tipo='script', pts='25,00', script='p3-simulacro-3-alta-de-grupo.sh', entrada='a\nb\nroot\ngrupo_sop\nc\nd\n'),
    Q('Para asignar a un grupo "team1000" el nuevo nombre "team1243" debemos ejecutar:',
      ['✓groupmod -n team1243 team1000', 'groupmod -l team1243 team1000', 'groupmod -n team1000 team1243', 'groupmod -l team1000 team1243', 'grename team1000 team1243'],
      'groupmod -n NUEVO_NOMBRE grupo: el nombre nuevo va después de -n y el grupo que se modifica, al final.', nota='groupmod -n nuevo actual'),
    Q('Para asignar a un usuario: legajo200, un nuevo homedirectory (directorio de conexión) llamado /home/tester30, debemos ejecutar:',
      ['usermod -d /home/tester30 /home/legajo200', 'newdir -d /home/tester30 legajo200', '✓usermod -d /home/tester30 legajo200', 'usermod -d legajo200 /home/tester30',
       'usermod -d /home/legajo200 /home/tester30'],
      'usermod -d DIRECTORIO usuario: el directorio de conexión nuevo va después de -d y el usuario al final.'),
    Q('El punto de montaje es un archivo de tipo:',
      ['especial de bloque', 'tubería', 'especial de carácter', 'regular', '✓directorio'],
      'Se monta sobre un directorio (por ejemplo /media/pendrive): desde ahí se ve la raíz del sistema de archivos montado.'),
]

# ───────────────────── 3º parcial teórico 2K4 · lunes 1 de noviembre de 2021 (30 preguntas de 1 punto) ─────────────────────
P3_2K4_2021 = [
    Q('Determine si la siguiente afirmación es verdadera o falsa: La confidencialidad asegura que el sistema verifique la identidad de los usuarios.:', ['✓Falso', 'Verdadero'],
      'Verificar la identidad es la autenticidad. La confidencialidad (secreto) es que solo lean la información los autorizados.', pts='1,00', sec='U6'),
    Q('Cuál de las siguientes afirmaciones es correcta con respecto a la técnica de transferencia sin buffer:',
      ['Se mueve el bloque del espacio del Kernel al espacio de usuario', 'Ninguna afirmación es correcta', '✓La transferencia de los datos se realiza directamente en el espacio de usuario',
       'Permite que las operaciones de E/S se ejecuten a la misma velocidad que el proceso'],
      'Sin buffer, el dispositivo escribe directo en la memoria del proceso (que no puede irse a disco mientras tanto).', pts='1,00', sec='U5'),
    Q('Cuál de las siguientes es una desventaja que corresponde a RAID 3:',
      ['Carece de redundancia', 'Alto costo', '✓Bajo rendimiento en sistemas orientados a transacciones', 'Requiere el doble de discos para su implementación'],
      'Todos los discos participan en cada pedido: atiende uno a la vez y rinde poco con muchos pedidos chicos. Sin redundancia es RAID 0; el doble de discos, RAID 1.', pts='1,00', sec='U5'),
    Q('El tiempo de búsqueda utilizado para acceder a un disco es el tiempo:',
      ['✓Que se tarda en desplazar el cabezal hasta la pista apropiada', 'Que tarda el disco en dar una vuelta completa', 'Que se emplea en llevar los datos desde el buffer del controlador a la RAM',
       'Que se tarda en determinar cuáles bloques de disco pertenecen a un archivo'],
      'Acceso = búsqueda (mover el brazo a la pista) + retardo rotacional (que llegue el sector) + transferencia.', pts='1,00', sec='U5'),
    Q('En la Organización del sistema de entrada/salida si el procesador comprueba periódicamente el estado de E/S de cada dispositivo hasta que se completa la operación, corresponde a',
      ['✓Entrada/salida programada', 'Ninguna de las anteriores', 'Acceso directo a memoria (DMA)', 'Entrada/salida dirigida por interrupciones'],
      'En la E/S programada el procesador pregunta una y otra vez (espera activa) si el dispositivo terminó.', pts='1,00', sec='U5'),
    Q('Se realiza la comprobación de errores y acuse de recibo en el paso distribuido de mensajes de....',
      ['primitivas asíncronas', 'Servicio no fiable', 'primitivas no bloqueantes', '✓Servicio fiable'],
      'El servicio fiable garantiza la entrega (con acuse de recibo, retransmisión y control de errores). El no fiable manda y no confirma nada.', pts='1,00', sec='U7'),
    Q('¿Cuál de los siguientes no es un tipo de ataque activo?', ['Reenvío', 'Denegación de Servicios', 'Suplantación', '✓Análisis de tráfico', 'Modificación de mensajes'],
      'Analizar el tráfico es pasivo: se observan los mensajes sin tocarlos. Los activos son suplantación, reenvío, modificación y denegación de servicio.', pts='1,00', sec='U6'),
    Q('Cuál de los siguientes algoritmos de programación del brazo del disco tiene como desventaja que el brazo permanece en el centro y no atiende las solicitudes más alejadas del centro',
      ['SCAN', 'FSCAN', 'FIFO', '✓SSTF', 'C-SCAN', 'SCAN de N pasos'],
      'SSTF va siempre a la pista más cercana: si siguen llegando pedidos cerca de donde está, los de los extremos esperan indefinidamente.', pts='1,00', sec='U5'),
    Q('El tiempo para realizar la operación de lectura o escritura corresponde a:', ['Tiempo de acceso', '✓Tiempo de transferencia', 'Retardo de giro o rotacional', 'Tiempo de búsqueda'],
      'El tiempo de transferencia es el de leer o escribir los datos una vez que el sector está bajo el cabezal.', pts='1,00', sec='U5'),
    Q('¿Cuál de las siguientes no es una técnica de comunicación de Entrada/Salida?',
      ['✓Entrada/Salida por frecuencia', 'Entrada/salida dirigida por interrupciones', 'Acceso directo a memoria (DMA)', 'Entrada/salida programada'],
      'Las tres técnicas son E/S programada, por interrupciones y DMA.', pts='1,00', sec='U5'),
    Q('La compartición de memoria es más sencilla implementarla en la:', ['✓Segmentación', 'Protección de memoria.', 'Paginación', 'ninguna de las anteriores'],
      'Cada segmento es una unidad lógica (una rutina, una tabla): para compartirla basta con que dos procesos apunten al mismo segmento. Con páginas, una estructura '
      'puede quedar partida entre varias.', pts='1,00', sec='U4'),
    Q('Indique los tres algoritmos de planificación de disco correctos.', ['FIFO, DBMS, SCAN', 'DMA, DBMS, SCAN', '✓FIFO, SSTF, SCAN', 'LAST, SSTF, FIFO'],
      'Los algoritmos del brazo: FIFO, prioridad, LIFO, SSTF, SCAN, C-SCAN, SCAN de N pasos y FSCAN. DMA y DBMS no son.', pts='1,00', sec='U5'),
    Q('La integridad exige que los elementos de un sistema puedan ser modificados por:', ['Cualquier administrador', 'Cualquier usuario.', 'Los clientes del sistema', '✓Solo por partes autorizadas'],
      'Integridad: solo los autorizados modifican, y solo de las formas autorizadas.', pts='1,00', sec='U6'),
    Q('¿Cuál de las siguientes NO es una clasificación de los tipos de aplicaciones cliente/servidor?',
      ['✓Procesamiento basado en el disco', 'Procesamiento basado en mainframes (host)', 'Procesamiento basado en el servidor', 'Procesamiento basado en el cliente'],
      'Las clases son: basado en el host, en el servidor, en el cliente y cooperativo.', pts='1,00', sec='U7'),
    Q('¿Cuál de las siguientes no es una estrategia de selección de contraseña?',
      ['Verificación reactiva de las contraseñas', '✓Verificación correctiva de las contraseñas', 'Educación de los usuarios', 'Contraseñas generadas por la PC', 'Verificación proactiva de las contraseñas'],
      'Las estrategias son: educar al usuario, contraseñas generadas por la computadora, verificación reactiva y verificación proactiva.', pts='1,00', sec='U6'),
    Q('Cuál de los siguientes algoritmos de programación del brazo del disco utiliza dos colas. Cuando comienza a procesar las solicitudes de una cola, las nuevas solicitudes se almacenan en la otra cola',
      ['✓FSCAN', 'SSTF', 'SCAN', 'FIFO', 'SCAN de N pasos', 'C-SCAN'],
      'FSCAN congela una cola mientras la atiende con SCAN; lo nuevo va a la otra. SCAN de N pasos usa subcolas de N pedidos.', pts='1,00', sec='U5'),
    Q('La siguiente afirmación: es un conjunto de herramientas que brindan acceso uniforme a los recursos del sistema a través de todas las plataformas, corresponde a...',
      ['✓Middleware', 'APIs', 'Gateway', 'RPC'], 'Es la definición de middleware. Las RPC son una forma de implementarlo.', pts='1,00', sec='U7'),
    Q('Indique cuál de las siguientes amenazas es activa:', ['Análisis de tráfico', 'Lectura del archivo de contraseñas', 'Revelación de contenido de mensajes', '✓Modificación de mensajes'],
      'Las pasivas solo escuchan (revelar contenido, analizar el tráfico). Las activas cambian algo: suplantación, reenvío, modificación y denegación de servicio.', pts='1,00', sec='U6'),
    Q('Las clases de intrusos son', ['Anfitrión, abusador y encubierto', 'Ilegítimo, desautorizado y abusador', 'Parásito, oculto y residente.', '✓Suplantador, clandestino y abusador'],
      'Suplantador (usa una cuenta ajena, viene de afuera), abusador (usuario legítimo que se excede) y clandestino (toma el control como supervisor y borra rastros).', pts='1,00', sec='U6'),
    Q('¿Cuál de las siguientes es una ventaja de las agrupaciones?',
      ['Relación precio/rendimiento', 'Escalabilidad incremental', 'Escalabilidad absoluta', '✓Todas las anteriores son ventajas de las agrupaciones', 'Alta disponibilidad'],
      'Stallings: escalabilidad absoluta e incremental, alta disponibilidad y mejor relación precio/rendimiento.', pts='1,00', sec='U7'),
    Q('¿Qué tipos de ataques permite prevenir el cifrado de datos...', ['✓Pasivos', 'Disponibilidad', 'Integridad', 'Activos'],
      'Los pasivos son difíciles de detectar, así que se previenen: si se cifra, lo que se escucha no se entiende. Los activos se detectan y se recupera.', pts='1,00', sec='U6'),
    Q('En RAID 6 cuántos discos más que el total del conjunto de discos de usuario se necesitan:', ['Un disco', '✓Dos discos', 'Tres discos', 'Cuatro discos'],
      'Uno por cada una de las dos paridades.', pts='1,00', sec='U5'),
    Q('Cuál de los siguientes algoritmos de programación del brazo del disco se mueve en una dirección hasta la última pista o hasta que no haya más peticiones en ese sentido y luego invierte el movimiento en sentido contrario',
      ['FSCAN', '✓SCAN', 'C-SCAN', 'FIFO', 'SSTF', 'SCAN de N pasos'],
      'SCAN es el ascensor: va hasta el final y vuelve atendiendo. C-SCAN, en cambio, vuelve al principio sin atender.', pts='1,00', sec='U5'),
    Q('La memoria intermedia Circular (buffering):',
      ['El proceso debe detener su ejecución hasta que el bloque está cargado en la RAM', '✓Se asignan tres o más buffers intermedios en la memoria del sistema',
       'Se asigna a la operación dos buffers intermedios en la memoria del sistema', 'Permite que las operaciones de E/S se ejecuten a una velocidad más baja'],
      'Buffer doble = dos buffers; circular = más de dos, usados en anillo.', pts='1,00', sec='U5'),
    Q('El buffering es',
      ['✓Una técnica que soluciona los picos en la demanda de E/S', 'Una técnica que permite a los dispositivos mantener un ritmo constante para los procesos.',
       'Convertir el flujo de bits en bytes por medio del buffer.', 'Ninguna es correcta'],
      'Los buffers amortiguan las ráfagas: absorben los picos de demanda entre el proceso y el dispositivo.', pts='1,00', sec='U5'),
    Q('El nivel RAID 0', ['Utiliza un disco de paridad', '✓No incluye redundancia', 'Utiliza el doble de cantidad de discos que los necesarios para datos', 'Permite duplicación de los datos'],
      'RAID 0 solo reparte en bandas para ganar velocidad: si falla un disco, se pierde todo.', pts='1,00', sec='U5'),
    Q('Cuál de los siguientes algoritmos de programación del brazo del disco selecciona la solicitud de E/S que requiera el menor movimiento del brazo del disco con respecto a la posición actual',
      ['FIFO', 'C-SCAN', '✓SSTF', 'FSCAN', 'SCAN de N pasos', 'SCAN'],
      'SSTF: Shortest Service Time First, el de menor tiempo de búsqueda desde donde está el brazo.', pts='1,00', sec='U5'),
    Q('La integridad garantiza que la información:',
      ['Sólo sea leída e interpretada por personas autorizadas', '✓No se altere durante su transmisión', 'Llegue cifrada al destinatario', 'Esté disponible en todo momento'],
      'Que no se altere. Leerla solo los autorizados es confidencialidad; que esté siempre, disponibilidad.', pts='1,00', sec='U6'),
    Q('El módulo de E/S del sistema operativo tiene una estructura jerárquica organizada en capas. El uso de colas (spooling) se encuentra en la capa:',
      ['✓Capa de usuario', 'Software de Sistema Operativo Independiente del Dispositivo', 'Controlador de dispositivos', 'Manejador de interrupciones'],
      'Filmina «Capas del software de E/S»: el spooling (el demonio de impresión y su cola) es software de E/S de la capa de usuario.', pts='1,00', sec='U5'),
    Q('Un abusador es una persona no autorizada a utilizar el sistema y se hace pasar por otro usuario legítimo.:', ['✓Falso', 'Verdadero'],
      'Eso describe al suplantador. El abusador es un usuario legítimo que accede a lo que no le corresponde o abusa de sus privilegios.', pts='1,00', sec='U6'),
]

# ───────────────────── 3º parcial 2K7 · martes 7 de noviembre de 2023 (teórico y laboratorio, 100 puntos) ─────────────────────
CACHE = ('<h3>Caché de disco</h3>'
         '<p>Es una memoria intermedia (buffer) en la memoria principal con una copia de los últimos bloques leídos del disco. Cuando se pide un bloque, primero se '
         'busca en la caché: si está (acierto), se entrega sin ir al disco; si no, se lee del disco y queda en la caché. Funciona por la localidad: lo que se acaba '
         'de usar se vuelve a pedir enseguida.</p>'
         '<p><b>Cómo se entrega el bloque.</b> Copiándolo de la caché a la memoria del proceso, o dejando que el proceso lo use directo desde la caché, como memoria '
         'compartida (sin copia).</p>'
         '<p><b>Qué bloque se reemplaza</b> cuando la caché está llena:</p><ul>'
         '<li><b>LRU</b> (Least Recently Used): el que estuvo más tiempo en la caché sin ser accedido. Se lleva como una pila: el bloque que se usa pasa arriba y '
         'se reemplaza el de abajo.</li>'
         '<li><b>LFU</b> (Least Frequently Used): el que tiene menos referencias (un contador por bloque). Falla con las ráfagas: un bloque muy usado un rato junta '
         'un contador alto y queda aunque ya no se use.</li>'
         '<li><b>Reemplazo basado en la frecuencia</b>: junta los dos. La pila LRU se divide en una sección nueva y una vieja; un acierto en la nueva no suma al '
         'contador (una ráfaga no lo infla) y se reemplaza el de menor contador de la sección vieja.</li></ul>'
         '<p><b>Cuándo se escribe al disco.</b> Cada vez que el bloque se actualiza, o recién cuando se lo reemplaza.</p>')
INTRUSOS = ('<h3>Intrusos</h3>'
            '<p>Un intruso intenta entrar a un sistema al que no tiene acceso, o aumentar los privilegios que ya tiene.</p>'
            '<p><b>Tipos de intrusos</b></p><ul>'
            '<li><b>Suplantador</b> (enmascarado): no está autorizado a usar el sistema y se hace pasar por un usuario legítimo. Es de afuera.</li>'
            '<li><b>Abusador</b> (trasgresor): usuario legítimo que accede a programas, datos o recursos para los que no tiene autorización, o que abusa de sus '
            'privilegios. Es de adentro.</li>'
            '<li><b>Usuario clandestino</b>: se apodera del control de supervisión del sistema y lo usa para evadir la auditoría y los controles de acceso. Puede ser '
            'de adentro o de afuera.</li></ul>'
            '<p><b>Técnicas de intrusión</b></p>'
            '<p>Casi siempre apuntan a conseguir una contraseña. El sistema guarda un archivo que asocia cada usuario con su contraseña, protegido con cifrado '
            'unidireccional (se guarda cifrada) o con control de acceso (solo unos pocos pueden leerlo). Para descubrirla, el intruso:</p><ul>'
            '<li>prueba las contraseñas por defecto de las cuentas estándar;</li><li>prueba todas las contraseñas cortas;</li>'
            '<li>prueba las palabras del diccionario del sistema;</li><li>junta datos personales y familiares del usuario;</li>'
            '<li>prueba el número de teléfono, el DNI, la patente del auto;</li><li>usa un troyano que le pase la contraseña;</li>'
            '<li>intercepta la línea entre un usuario remoto y el sistema.</li></ul>'
            '<p><b>Contramedidas.</b> Prevención: buenas contraseñas (educación, contraseñas generadas por la computadora, verificación reactiva y proactiva). '
            'Detección: registros de auditoría y comparar el comportamiento con el de un usuario legítimo.</p>')
MALWARE = ('<h3>Software malicioso</h3>'
           '<p>Es software que tiene como objetivo infiltrarse en una computadora o en un sistema de información, o dañarlos.</p>'
           '<table class="tb"><tr><th>Requieren programa anfitrión</th><th>Independientes</th></tr>'
           '<tr><td>Puerta secreta · Bomba lógica · Troyano · <b>Virus</b></td><td><b>Gusano</b> · Zombi</td></tr></table>'
           '<p style="font-size:8.6pt">En negrita, los que se replican.</p><ul>'
           '<li><b>Puerta secreta</b> (backdoor): punto de entrada secreto en un programa que da acceso sin pasar por los controles normales. La usan los '
           'programadores para depurar y es difícil de detectar.</li>'
           '<li><b>Bomba lógica</b>: código dentro de un programa legítimo que se activa con una condición (una fecha, cierta cantidad de ejecuciones) y borra o '
           'modifica datos o detiene la máquina.</li>'
           '<li><b>Troyano</b>: programa aparentemente útil con código oculto que hace algo dañino, como cambiar los permisos de los archivos (backdoors, botnets, '
           'dialers, keyloggers).</li>'
           '<li><b>Virus</b>: se inserta en otro programa y se ejecuta en secreto cuando corre el anfitrión; infecta otros programas copiándose y suele estar hecho '
           'para un SO en particular. Fases: latente, propagación, activación y ejecución.</li>'
           '<li><b>Gusano</b>: usa la red (correo, ejecución o conexión remota) para pasar de un sistema a otro; una vez activo puede actuar como un virus o un troyano.</li>'
           '<li><b>Zombi</b> (botnet): toma el control de una PC conectada a Internet y la usa para lanzar ataques difíciles de rastrear, como la denegación de servicio.</li></ul>'
           '<p><b>Antivirus.</b> Detección (determinar la infección y ubicar el virus), identificación (cuál es) y eliminación (borrar todos sus restos).</p>')
P3_2K7_2023 = [
    Q('Al ejecutar: <b>useradd -g tasadores -G inmuebles -d /opt/inmo32 tas320</b>\nSe crea un usuario con el nombre [[tas320]]. El directorio /opt/inmo32 es '
      '[[el directorio de conexión]] y el grupo primario es [[tasadores]].', None,
      '-g es el grupo primario, -G los secundarios y -d el directorio de conexión; el usuario es el último argumento.', tipo='huecos', pts='8,50'),
    Q('Escriba el nombre del comando que permite saber los usuarios conectados y qué proceso está ejecutando (comando sin las opciones ni parámetros)', ['✓w'],
      'w muestra quién está conectado y qué está haciendo (el proceso actual). who solo dice quién y en qué terminal.', tipo='escribir'),
    Q('Escriba el nombre del comando que visualiza una línea por cada usuario conectado al sistema.', ['✓who'],
      'who: un renglón por sesión (usuario, terminal, hora). users los pone a todos en un renglón.', tipo='escribir'),
    Q('El punto de montaje es un archivo de tipo:', ['✓directorio', 'ext4', 'especial de carácter', 'especial de bloque'],
      'Se monta sobre un directorio (por ejemplo /media/pendrive); ext4 es un tipo de sistema de archivos.', pts='8,00'),
    Q('¿Cuáles son los pasos para poder utilizar una partición recién creada?',
      ['Sincronizar datos y activar partición swap', '✓Crear sistema de archivos, crear punto de montaje y montar la partición creada', 'Crear punto de montaje y activar la partición',
       'Activar punto de montaje y montar la partición creada.'],
      'mkfs (formato), mkdir (el punto de montaje) y mount.'),
    Q('Para contar los usuarios que están creados y que pertenecen al grupo 1342 debemos ejecutar:',
      ["cut -d':' -f4 /etc/passwd | wc -l | grep 1342", "✓cut -d':' -f4 /etc/passwd | grep 1342 | wc -l", "who | cut -d' ' -f4 | grep 1342 | wc -l", "grep 1342 cut -d':' -f4 /etc/passwd | wc -l"],
      'El 4º campo de /etc/passwd es el GID primario: se corta, se filtra el 1342 y se cuentan los renglones. Para no contar 13420, mejor <code>grep -x 1342</code>.', pts='8,50'),
    Q('Describa Cache de Disco', None, CACHE, tipo='abierta', pts='15,00', sec='U5',
      script='Buffer en la RAM con copia de los últimos bloques leídos del disco: si el bloque está ahí, no se va al disco. Se reemplaza por LRU, LFU o por frecuencia.'),
    Q('Describa intrusos, tipos de intrusos y técnica de intrusos', None, INTRUSOS, tipo='abierta', pts='20,00', sec='U6',
      script='Buscan entrar al sistema o subir sus privilegios. Tipos: suplantador, abusador y clandestino. Técnicas: descubrir la contraseña.'),
    Q('Los discos duros, pendrives, CD, etc, son dispositivos que se modelan por medio de ...',
      ['Archivos de configuración de discos', 'Una estructura abstracta que representa un dispositivo', 'Archivos especiales de carácter', '✓Archivos especiales de bloque'],
      'En /dev, los discos son especiales de bloque (b en ls -l); las terminales y el teclado, de carácter (c).'),
    Q('¿Con qué comando se puede configurar la contraseña a un usuario?', ['pwd', '✓passwd', '/etc/shadow', '/etc/passwd'],
      'passwd usuario. pwd muestra el directorio actual; los otros dos son archivos.'),
    Q('Describa software malicioso', None, MALWARE, tipo='abierta', pts='15,00', sec='U6',
      script='Software que busca infiltrarse o dañar. Con anfitrión: puerta secreta, bomba lógica, troyano y virus. Independientes: gusano y zombi.'),
]

EXAMENES = [
    dict(clave='p1-2024', parte='p1', archivo='parcial-2024-resuelto.pdf', datos=P1_2024, h1='Primer Parcial Sistemas Operativos', miga='2K10',
         fecha='Aula virtual · sábado 8 de junio de 2024', titulo='SOP · 1º parcial · 08/06/2024 (resuelto)', fuente='1º parcial 2024'),
    dict(clave='p1-lab-2024', parte='p1', archivo='cuestionario-de-laboratorio-2024-resuelto.pdf', datos=P1_LAB_2024, h1='Cuestionario de laboratorio para el primer parcial',
         miga='LABORATORIO', fecha='Aula virtual · martes 4 de junio de 2024', titulo='SOP · Cuestionario de laboratorio para el 1º parcial · 2024 (resuelto)', fuente='Laboratorio 1º parcial 2024'),
    dict(clave='p2-2024', parte='p2', archivo='parcial-2024-resuelto.pdf', datos=P2_2024, h1='Segundo Parcial de Sistemas Operativos G1', miga='2K10',
         fecha='Aula virtual · viernes 4 de octubre de 2024', titulo='SOP · 2º parcial · 04/10/2024 (resuelto)', fuente='2º parcial 2024'),
    dict(clave='p2-sim1', parte='p2', archivo='simulacro-de-laboratorio-2024-resuelto.pdf', datos=P2_SIM1, h1='SIMULACRO - SEGUNDO PARCIAL - LABORATORIO', miga='LABORATORIO',
         fecha='Aula virtual · lunes 30 de septiembre de 2024', titulo='SOP · Simulacro del 2º parcial (laboratorio) · 2024 (resuelto)', fuente='Simulacro 2º parcial 2024'),
    dict(clave='p2-sim2', parte='p2', archivo='simulacro-2-adicional-2024-resuelto.pdf', datos=P2_SIM2, h1='SIMULACRO 2 - ADICIONAL', miga='LABORATORIO',
         fecha='Aula virtual · jueves 3 de octubre de 2024', titulo='SOP · Simulacro 2 adicional del 2º parcial · 2024 (resuelto)', fuente='Simulacro 2 adicional 2024'),
    dict(clave='p3-sim', parte='p3', archivo='simulacro-de-laboratorio-2024-resuelto.pdf', datos=P3_SIM, h1='SIMULACRO - TERCER PARCIAL - PARTE LABORATORIO', miga='LABORATORIO',
         fecha='Aula virtual · noviembre de 2024', titulo='SOP · Simulacro del 3º parcial (laboratorio) · 2024 (resuelto)', fuente='Simulacro 3º parcial 2024'),
    dict(clave='p3-2k7-2023', parte='p3', archivo='parcial-2k7-2023-resuelto.pdf', datos=P3_2K7_2023, h1='2k7-Tercer Parcial SOP 2k7', miga='Parciales', curso='SOP-2023',
         fecha='Aula virtual · martes 7 de noviembre de 2023', titulo='SOP · 3º parcial 2K7 · 07/11/2023 (resuelto)', fuente='3º parcial 2K7 (2023)'),
    dict(clave='p3-2k4-2021', parte='p3', archivo='parcial-teorico-2k4-2021-resuelto.pdf', datos=P3_2K4_2021, h1='2k4 - Tercer Parcial Teórico', miga='PARCIALES 2K4',
         curso='ISI_SOP_2021', fecha='Aula virtual · lunes 1 de noviembre de 2021', titulo='SOP · 3º parcial teórico 2K4 · 01/11/2021 (resuelto)', fuente='3º teórico 2K4 (2021)'),
]
