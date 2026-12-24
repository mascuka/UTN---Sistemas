#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): los trabajos prácticos y los desafíos de 2023, resueltos.
Cada PDF tiene la consigna, el código (en herramientas/quiz/aed_soluciones/) y una corrida de ejemplo hecha acá mismo.
  · TP1 y TP2: la solución es la de la cátedra (al TP1 se le corrigió el título, que había quedado de otro año).
  · TP3 y TP4: la del grupo, corregida (validaciones que no volvían a pedir el dato, patentes de largo raro, archivo
    inexistente) y probada con los datos de la cátedra. De estos dos no quedó el enunciado: la consigna se armó con lo
    que pide cada opción del menú.
  · Desafíos 1 a 4: la consigna, la solución y los resultados que se cargaron en el campus.
Salida: material/algoritmos-y-estructuras-de-datos/tp/ (los PDF y codigo-tp-y-desafios.zip con el código y los datos).
Desde la raíz:  python3 herramientas/quiz/aed_tps.py
"""
import html, io, os, runpy, sys, tempfile, contextlib, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A      # noqa: E402  (para encontrar Chromium)
import ssl_papel as SP  # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
SOL = os.path.join(AQUI, 'aed_soluciones')
DEST = os.path.join(RAIZ, 'material', 'algoritmos-y-estructuras-de-datos', 'tp')
E = lambda s: html.escape(s, quote=False)

CSS = """
@page { size: A4; margin: 15mm 15mm 16mm; }
body { font-family: Carlito, Calibri, 'DejaVu Sans', sans-serif; font-size: 10.8pt; line-height: 1.38; color: #111; margin: 0; }
h1 { font-size: 17pt; margin: 0 0 2pt; } .sub { color: #555; font-size: 10pt; margin-bottom: 10pt; border-bottom: .8pt solid #000; padding-bottom: 5pt; }
h2 { font-size: 12.5pt; margin: 14pt 0 4pt; color: #1e3a8a; break-after: avoid; } h3 { font-size: 11pt; margin: 10pt 0 3pt; break-after: avoid; }
p { margin: 0 0 5pt; } ul, ol { margin: 2pt 0 6pt 16pt; padding: 0; } li { margin: 2pt 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 9pt; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; line-height: 1.3; background: #f8fafc; border: .6pt solid #cbd5e1; padding: 5pt 7pt; white-space: pre-wrap; margin: 3pt 0 8pt; }
pre.sal { background: #f5f5f4; border-color: #a8a29e; }
table { border-collapse: collapse; margin: 4pt 0 8pt; font-size: 9.8pt; } td, th { border: .6pt solid #666; padding: 2pt 7pt; text-align: left; } th { background: #f1f5f9; }
.nota { background: #fef9c3; border-left: 3pt solid #ca8a04; padding: 4pt 8pt; margin: 6pt 0; font-size: 10pt; }
"""


def correr(ruta, entrada=''):
    sys.stdin = io.StringIO(entrada)
    out = io.StringIO()
    viejo = os.getcwd(); os.chdir(os.path.dirname(ruta)); sys.path.insert(0, os.path.dirname(ruta))
    try:
        with contextlib.redirect_stdout(out):
            runpy.run_path(ruta, run_name='__main__')
    finally:
        os.chdir(viejo); sys.path.pop(0); sys.stdin = sys.__stdin__
        for m in ('ticket', 'funciones'):
            sys.modules.pop(m, None)
    return out.getvalue()


def codigo(*rutas):
    return ''.join(f'<h3>{os.path.basename(r)}</h3><pre>{E(open(r, encoding="utf-8").read())}</pre>' for r in rutas)


def pdf(nombre, titulo, sub, cuerpo, chromium, tmp):
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
           f'<h1>{titulo}</h1><div class="sub">{sub}</div>{cuerpo}</body></html>')
    h = os.path.join(tmp, nombre + '.html'); open(h, 'w', encoding='utf-8').write(doc)
    crudo = os.path.join(tmp, nombre + '.pdf')
    import subprocess, pymupdf
    subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--disable-background-networking',
                    '--no-first-run', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
    d = pymupdf.open(crudo)
    d.set_metadata({'title': f'AED · {titulo}', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    destino = os.path.join(DEST, nombre + '.pdf')
    d.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(d), 'hojas')


def tp1(ch, tmp):
    prog = os.path.join(SOL, 'tp1', 'tp1.py')
    ej = [('AB123CD\n2\n2\n0\n120\n', 'Patente argentina, camión, telepeaje, cabina argentina, 120 km'),
          ('ABC1D23\n0\n1\n2\n0\n', 'Patente brasileña, moto, pago manual, cabina brasileña, primera cabina'),
          ('ABC12\n1\n1\n1\n35.5\n', 'Patente de 5 caracteres (otro país), auto, manual, cabina boliviana')]
    corridas = ''.join(f'<p><b>{E(t)}</b></p><pre class="sal">{E(correr(prog, e).split("TICKET")[-1].strip())}</pre>' for e, t in ej)
    c = ('<h2>Consigna</h2>'
         '<p>Sistema simple de control de peajes en un paso fronterizo del Mercosur. Se resuelve solo con lo visto hasta la Ficha 05: '
         'sin ciclos ni funciones propias.</p>'
         '<p>Las patentes Mercosur tienen 7 caracteres (L = letra, N = dígito): Argentina <code>LLNNNLL</code>, Brasil <code>LLLNLNN</code>, '
         'Bolivia <code>LLNNNNN</code>, Paraguay <code>LLLLNNN</code>, Uruguay <code>LLLNNNN</code>. La patente se carga sin espacios, en mayúsculas y '
         'solo con letras y números, pero puede tener más o menos de 7 caracteres, o 7 que no correspondan a ningún país: en esos casos el país es '
         '«Otro» y el ticket se emite igual (todo vehículo paga).</p>'
         '<p>Importe base de cada cabina: 300 pesos, salvo Brasil (400) y Bolivia (200). Se cargan, en este orden:</p>'
         '<ol><li>La patente (cadena).</li><li>El tipo de vehículo: 0 motocicleta, 1 automóvil, 2 camión.</li><li>La forma de pago: 1 manual, 2 telepeaje.</li>'
         '<li>El país de la cabina: 0 Argentina, 1 Bolivia, 2 Brasil, 3 Paraguay, 4 Uruguay.</li>'
         '<li>La distancia en km desde la última cabina (float; 0 si es la primera).</li></ol>'
         '<p>El programa emite el ticket con:</p><ol>'
         '<li>El país de procedencia según el formato de la patente (u «Otro»).</li>'
         '<li>El importe básico: las motos pagan el 50% del importe base de la cabina, los camiones un 60% más y los autos el importe base.</li>'
         '<li>El valor final: con telepeaje se descuenta un 10% al importe básico.</li>'
         '<li>El promedio pagado por kilómetro desde la última cabina (importe final / km, redondeado a dos decimales con <code>round()</code>). '
         'Si la distancia es 0 no se calcula y se informa con un mensaje.</li></ol>'
         '<h2>Solución de la cátedra</h2>'
         '<p>En lugar de comparar las siete posiciones para cada país, deduce el país mirando grupos de caracteres: si las dos primeras son letras y la tercera es dígito, '
         'es Argentina o Bolivia; si la tercera es letra, es Brasil, Paraguay o Uruguay.</p>'
         + codigo(prog) + '<h2>Corridas de ejemplo</h2>' + corridas)
    pdf('tp1-cabinas-de-peaje', 'TP1 · Gestión de cabinas de peaje', 'Trabajo práctico 1 · 2023 · fichas 01 a 05 · consigna y solución', c, ch, tmp)


def tp2(ch, tmp):
    prog = os.path.join(SOL, 'tp2', 'tp2.py')
    sal = correr(prog)
    c = ('<h2>Consigna</h2>'
         '<p>Versión 2.0 del sistema de peajes del TP1: ahora los datos de los vehículos se leen del archivo de texto <code>peajes.txt</code> '
         '(en la carpeta del proyecto), sin cargar nada por teclado, sin menú y sin mostrar nada más que los resultados pedidos.</p>'
         '<p>La primera línea del archivo es un timestamp que termina con el idioma: <code>ES</code> (español) o <code>PT</code> (portugués). '
         'Cada línea que sigue es un vehículo, con campos de ancho fijo:</p>'
         '<table><tr><th>Columnas</th><th>Dato</th></tr><tr><td>0 a 6</td><td>Patente (alineada a la derecha)</td></tr>'
         '<tr><td>7</td><td>Tipo de vehículo (0, 1, 2)</td></tr><tr><td>8</td><td>Forma de pago (1, 2)</td></tr>'
         '<tr><td>9</td><td>País de la cabina (0 a 4)</td></tr><tr><td>10 a 12</td><td>Km desde la última cabina</td></tr></table>'
         '<p>Además de los cinco países del TP1, ahora se reconoce Chile: patentes de 6 caracteres de la forma <code>LLLLNN</code>. '
         'El importe final de cada ticket se calcula como en el TP1. Resultados (con el formato exacto de los <code>print()</code> de la cátedra):</p><ol>'
         '<li>El idioma a usar en los informes, según la primera línea.</li>'
         '<li>La cantidad de patentes de cada país (y de «otro» país).</li>'
         '<li>El importe acumulado de todos los importes finales.</li>'
         '<li>La primera patente del archivo y cuántas veces aparece.</li>'
         '<li>El mayor importe final cobrado y la patente a la que se le cobró (si se repite, la primera).</li>'
         '<li>El porcentaje de patentes de otros países (redondeado a dos decimales).</li>'
         '<li>La distancia promedio recorrida por los vehículos argentinos que pasaron por cabinas brasileñas (0 si no hay ninguno, sin dividir por cero).</li></ol>'
         '<h2>Solución de la cátedra</h2>' + codigo(prog) +
         f'<h2>Lo que muestra con el peajes.txt de la cátedra (500 vehículos)</h2><pre class="sal">{E(sal.strip())}</pre>')
    pdf('tp2-cabinas-de-peaje-2', 'TP2 · Gestión de cabinas de peaje 2.0', 'Trabajo práctico 2 · 2023 · hasta la Ficha 10 · consigna y solución', c, ch, tmp)


def tp3(ch, tmp):
    d = os.path.join(SOL, 'tp3')
    sal = correr(os.path.join(d, 'main.py'), '1\n6\n7\n8\n9\n5\n0231258082\n10\n')
    sal = '\n'.join(l for l in sal.splitlines() if not l[:3].strip().rstrip('.').isdigit() and not l.startswith('='))
    c = ('<h2>Consigna</h2>'
         '<div class="nota">El enunciado de la cátedra no quedó: esta consigna se armó a partir de lo que hace cada opción del programa entregado.</div>'
         '<p>Los tickets de los peajes se guardan en un arreglo de objetos <code>Ticket</code> (código, patente, tipo de vehículo, forma de pago, país de la cabina y km recorridos). '
         'El archivo <code>peajes-tp3.txt</code> tiene un timestamp en la primera línea y después un ticket por línea, de ancho fijo: código (10), patente (7), '
         'tipo (1), forma de pago (1), país de la cabina (1) y km (el resto). Programa con menú de opciones:</p><ol>'
         '<li>Crear el arreglo con los tickets del archivo (si ya tenía datos, avisar y pedir confirmación).</li>'
         '<li>Cargar un ticket por teclado (validando los rangos) y agregarlo.</li>'
         '<li>Mostrar los tickets ordenados por código, de menor a mayor, con el país de la patente.</li>'
         '<li>Buscar un ticket por patente y país de cabina; mostrar el primero o avisar que no está.</li>'
         '<li>Buscar un ticket por código: si existe, cambiar su forma de pago (manual ↔ telepeaje) y mostrarlo.</li>'
         '<li>Contar cuántos vehículos hay de cada país de patente (vector de conteo).</li>'
         '<li>Acumular el importe final cobrado por cada tipo de vehículo (vector de acumulación).</li>'
         '<li>Con lo de la opción 7, mostrar el tipo de vehículo con mayor importe y qué porcentaje representa del total.</li>'
         '<li>Calcular la distancia promedio recorrida y cuántos vehículos la superan.</li></ol>'
         '<h2>Solución</h2>' + codigo(os.path.join(d, 'ticket.py'), os.path.join(d, 'main.py')) +
         f'<h2>Corrida con el archivo de la cátedra (opciones 1, 6, 7, 8, 9 y 5)</h2><pre class="sal">{E(sal.strip())}</pre>')
    pdf('tp3-arreglo-de-tickets', 'TP3 · Arreglo de tickets', 'Trabajo práctico 3 · 2023 · arreglos de objetos · consigna y solución', c, ch, tmp)


def tp4(ch, tmp):
    d = os.path.join(SOL, 'tp4')
    dat = os.path.join(d, 'tickets.dat')
    if os.path.exists(dat): os.remove(dat)
    sal = correr(os.path.join(d, 'main.py'), '1\n5\n861043680\n6\n7\n9\n')
    if os.path.exists(dat): os.remove(dat)
    sal = '\n'.join(l for l in sal.splitlines() if not l[:2].strip().rstrip('.').isdigit() and not l.startswith('='))
    c = ('<h2>Consigna</h2>'
         '<div class="nota">El enunciado de la cátedra no quedó: esta consigna se armó a partir de lo que hace cada opción del programa entregado.</div>'
         '<p>Los mismos tickets, ahora en un archivo binario de registros grabados con <code>pickle</code>. El archivo de la cátedra <code>peajes-tp4.csv</code> '
         '(100.000 tickets) tiene un timestamp, una línea con los nombres de las columnas y después <code>codigo,patente,tipo_vehiculo,forma_pago,pais_cabina,distancia</code>. '
         'Programa con menú de opciones:</p><ol>'
         '<li>Crear el archivo binario desde el csv, siempre desde cero (avisando antes de reemplazarlo).</li>'
         '<li>Cargar un ticket por teclado y agregarlo al final del archivo binario.</li>'
         '<li>Mostrar todos los registros del archivo.</li>'
         '<li>Mostrar los registros de una patente cargada por teclado, y cuántos son.</li>'
         '<li>Buscar un registro por código de ticket.</li>'
         '<li>Contar los tickets por tipo de vehículo y país de cabina (matriz de conteo de 3 × 5); mostrar solo lo distinto de cero.</li>'
         '<li>Totalizar esa matriz por tipo de vehículo (filas) y por país de cabina (columnas).</li>'
         '<li>Calcular la distancia promedio y mostrar, ordenados por distancia (Shellsort), los tickets que la superan.</li></ol>'
         '<h2>Solución</h2>' + codigo(os.path.join(d, 'ticket.py'), os.path.join(d, 'funciones.py'), os.path.join(d, 'main.py')) +
         f'<h2>Corrida con el archivo de la cátedra (opciones 1, 5, 6 y 7)</h2><pre class="sal">{E(sal.strip())}</pre>')
    pdf('tp4-archivo-de-tickets', 'TP4 · Archivo de tickets', 'Trabajo práctico 4 · 2023 · archivos binarios · consigna y solución', c, ch, tmp)


def desafios(ch, tmp):
    d = os.path.join(SOL, 'desafios')
    s1 = correr(os.path.join(d, 'desafio1.py'), '12654\n76354\n89999\n90212\n23\n54\n37\n').replace('Cantidad de segundos: ', '').replace('Horas: Minutos: Segundos: ', '')
    s2 = ''.join(correr(os.path.join(d, 'desafio2.py'), f'{n}\n').split('\n', 1)[1] for n in (13251, 234519, 9386))
    s2 = '\n'.join(l for l in s2.splitlines() if not l.startswith('Órbita'))
    c = ('<h2>Desafío 01 · Conversión de unidades de tiempo</h2>'
         '<p>Cargar cuatro cantidades de segundos y convertir cada una a horas, minutos y segundos (formato <code>h:m:s</code>); si da más de 24 horas, mostrar «Excedido». '
         'Después, la conversión inversa: horas, minutos y segundos a segundos. Se apoya en la congruencia módulo 3600 (Ficha 02).</p>'
         + codigo(os.path.join(d, 'desafio1.py')) +
         f'<p><b>Con los datos del campus</b> (12654, 76354, 89999, 90212 y 23 h 54 min 37 s):</p><pre class="sal">{E(s1.strip())}</pre>'
         '<h2>Desafío 02 · La sucesión 3n + 1 (Collatz)</h2>'
         '<p>Cargar n y aplicar «n / 2 si es par, 3n + 1 si es impar» hasta llegar a 1. Mostrar la órbita, su longitud, el promedio de sus valores (un decimal) y el mayor.</p>'
         + codigo(os.path.join(d, 'desafio2.py')) +
         f'<p><b>Para n = 13251, 234519 y 9386:</b></p><pre class="sal">{E(s2.strip())}</pre>'
         '<p>El campus tomaba como correctos 41466.7 y 1174.4: redondeaba dos veces. Los promedios exactos son 41466,645 y 1174,350, que a un decimal dan 41466.6 y 1174.3.</p>'
         '<h2>Desafío 03 · Conteo de frecuencias y valor modal</h2>'
         '<p>Con un arreglo de 300000 números que genera el módulo <code>soporte.py</code> de la cátedra (rango desconocido): contar cuántos números distintos hay, '
         'con dos arreglos paralelos (o un arreglo de registros de conteo) y búsqueda secuencial —O(n²) en el peor caso—, y obtener el valor modal y su frecuencia '
         '(0 si dos o más empatan en la frecuencia máxima). Después, con un segundo arreglo de rango conocido, lo mismo con un vector de conteo: O(n).</p>'
         + codigo(os.path.join(d, 'desafio3.py')) +
         '<table><tr><th>Resultado (con los datos de la cátedra)</th><th>Valor</th></tr>'
         '<tr><td>Números distintos (rango desconocido)</td><td>548</td></tr><tr><td>Valor modal y frecuencia</td><td>547 · 9798</td></tr>'
         '<tr><td>Números distintos (rango conocido)</td><td>211927</td></tr><tr><td>Valor modal y frecuencia</td><td>6 · 515</td></tr></table>'
         '<h2>Desafío 04 · Distancias entre puntos</h2>'
         '<p>Leer los 5000 puntos de <code>puntos.csv</code> (de la cátedra; <code>x,y</code> por línea, sin encabezado) en un arreglo de objetos <code>Point</code> y, por fuerza bruta '
         '(todas las parejas, O(n²)), encontrar la menor y la mayor distancia, redondeadas al entero más próximo.</p>'
         + codigo(os.path.join(d, 'desafio4.py')) +
         '<table><tr><th>Resultado (con los datos de la cátedra)</th><th>Valor</th></tr><tr><td>Distancia mínima</td><td>1</td></tr><tr><td>Distancia máxima</td><td>27913</td></tr></table>')
    pdf('desafios-de-programacion', 'Desafíos de programación 1 a 4', '2023 · consigna, solución y resultados', c, ch, tmp)


def zip_codigo():
    z = os.path.join(DEST, 'codigo-tp-y-desafios.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as f:
        for carpeta in ('tp1', 'tp2', 'tp3', 'tp4', 'desafios'):
            base = os.path.join(SOL, carpeta)
            for nombre in sorted(os.listdir(base)):
                ruta = os.path.join(base, nombre)
                if os.path.isfile(ruta) and not nombre.endswith(('.pyc', '.dat')):
                    f.write(ruta, f'{carpeta}/{nombre}')
        f.writestr('LEEME.txt', 'AED 2023 · trabajos prácticos y desafíos resueltos.\n'
                   'Cada carpeta es un proyecto: abrila en PyCharm (o corré el .py principal desde esa carpeta) y los archivos de datos ya están al lado.\n'
                   'tp1: tp1.py · tp2: tp2.py + peajes.txt · tp3: main.py + peajes-tp3.txt · tp4: main.py + peajes-tp4.csv\n'
                   'desafios: el 3 necesita soporte.py y el 4 puntos.csv, que daba la cátedra en el aula virtual.\n')
    print(os.path.relpath(z, RAIZ), os.path.getsize(z) // 1024, 'KB')


def main():
    os.makedirs(DEST, exist_ok=True)
    ch = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        tp1(ch, tmp); tp2(ch, tmp); tp3(ch, tmp); tp4(ch, tmp); desafios(ch, tmp)
    zip_codigo()


if __name__ == '__main__':
    main()
