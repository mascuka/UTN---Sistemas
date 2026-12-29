#!/usr/bin/env python3
"""Sistemas Operativos: el quiz de cada parcial y sus bancos en PDF (teórico y práctico).

Arma, desde sop_examenes.py (los exámenes del aula virtual de 2024) y sop_datos.py (los bancos de preguntas):
- quiz/sop-1er-parcial.json   Introducción, archivos y discos, procesos · comandos del laboratorio
- quiz/sop-2do-parcial.json   Hilos, concurrencia, planificación e interbloqueo, memoria · procesos, crontab y memoria en Linux
- quiz/sop-3er-parcial.json   Entrada/salida y RAID, seguridad, procesamiento distribuido · usuarios, discos e impresión
- material/sistemas-operativos/{p1,p2,p3}/teorico/banco-de-preguntas.pdf y p3/practico/banco-de-preguntas.pdf (en el 1º y el 2º,
  las de comandos son las de los exámenes, que ya están resueltas en Parciales)

Las preguntas repetidas entre exámenes y bancos van una sola vez (manda la del examen). Las de escribir un script, las de
completar huecos y las de desarrollo no van al quiz: están resueltas en las hojas de Parciales (sop_parciales.py).

Desde la raíz:
  python3 herramientas/quiz/sop_quiz.py           (los tres quiz)
  python3 herramientas/quiz/sop_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, hashlib, html, json, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'sistemas-operativos')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
import sop_examenes as X  # noqa: E402
import sop_datos as D  # noqa: E402

EXAMENES = {
    1: [('1º parcial 2024', X.P1_2024), ('Laboratorio del 1º (2024)', X.P1_LAB_2024)],
    2: [('2º parcial 2024', X.P2_2024), ('Simulacro de laboratorio del 2º (2024)', X.P2_SIM1), ('Simulacro 2 del 2º (2024)', X.P2_SIM2)],
    3: [('Simulacro de laboratorio del 3º (2024)', X.P3_SIM), ('3º parcial 2K7 (2023)', X.P3_2K7_2023), ('3º teórico 2K4 (2021)', X.P3_2K4_2021)],
}
BANCOS = {1: D.P1, 2: D.P2, 3: D.P3}

TEMAS = {
    1: [('U1', 'Introducción y estructura del sistema operativo', 'Evolución, funciones y servicios, modo usuario y núcleo, Windows, SO modernos y distribuidos.'),
        ('U2', 'Archivos, directorios y discos', 'Operaciones, i-nodos, FAT, NTFS y la MFT, bloques, particiones, cuotas y permisos.'),
        ('U3', 'Procesos', 'Estados (5 y 7), suspensión, BCP, creación, cambio de modo y de proceso.'),
        ('cmd', 'Comandos de Linux (laboratorio)', 'Rutas, filtros, find, enlaces, split y permisos: lo que se toma en el laboratorio.')],
    2: [('U3', 'Hilos, concurrencia, planificación e interbloqueo', 'ULT y KLT, SMP, micronúcleo y clústeres, mensajes, planificadores y algoritmos, condiciones y estrategias de interbloqueo.'),
        ('U4', 'Memoria y espacio libre en disco', 'Paginación, segmentación, memoria virtual, fallos de página, TLB, políticas de reemplazo y asignación; mapa de bits y lista de bloques libres.'),
        ('cmd', 'Procesos, prioridades, crontab y memoria en Linux (laboratorio)', 'ps, señales y kill, fg y bg, nice y renice, líneas de órdenes, crontab, free, vmstat y archivo de intercambio.')],
    3: [('U5', 'Entrada/salida, discos y RAID', 'Interrupciones, técnicas de E/S y DMA, buffers, tiempos de disco, planificación del brazo y niveles RAID.'),
        ('U6', 'Seguridad', 'Requisitos y amenazas, intrusos, contraseñas y semilla, auditoría, software malicioso y antivirus.'),
        ('U7', 'Procesamiento distribuido', 'Cliente/servidor, middleware, paso de mensajes y clústeres.'),
        ('cmd', 'Usuarios, discos e impresión en Linux (laboratorio)', 'useradd, usermod, userdel, grupos, chown, /etc/passwd y login.defs, fdisk, mount y fstab, df y du, impresión y who.')],
}
ORIGEN = {1: 'del 1º parcial 2024 y su cuestionario de laboratorio, de los cuestionarios del campus y de un formulario de autoevaluación',
          2: 'del 2º parcial 2024 y sus dos simulacros de laboratorio, y de un simulacro del teórico armado por una alumna',
          3: 'de los parciales 2K4 (2021) y 2K7 (2023), de los simulacros de 2022, 2023 y 2024, del 3º parcial 2024 y del formulario de repaso'}
BANCO = {(1, 'Teórico'): 'del 1º parcial 2024, de los cuestionarios del campus y de un formulario de autoevaluación',
         (2, 'Teórico'): 'del 2º parcial 2024 y de un simulacro del teórico armado por una alumna',
         (3, 'Teórico'): 'de los parciales 2K4 (2021) y 2K7 (2023), del 3º parcial 2024 y del formulario de repaso',
         (3, 'Práctico'): 'del parcial 2K7 (2023), de los simulacros de 2022, 2023 y 2024 y del 3º parcial 2024'}
NOMBRES = {1: ('sop-1er-parcial', '1º parcial'), 2: ('sop-2do-parcial', '2º parcial'), 3: ('sop-3er-parcial', '3º parcial')}
JUNTAR = {2: {'U2': 'U4'}}   # en el 2º, las dos de espacio libre en disco van con memoria
FIJA = re.compile(r'^(todas|ninguna|ninguno)\b', re.I)


def txt(s):
    """el texto de las fuentes: si ya trae etiquetas o entidades va como está; si no, se escapa"""
    s = s if re.search(r'</?(b|u|i|code|sup)>|&\w+;', s) else html.escape(s, quote=False)
    return s.replace('\n', '<br>')


def pre_html(pre):
    if pre is None: return ''
    tipo, datos = pre
    if tipo == 'arbol':
        marcados = any(n.startswith('**') for _, n, _ in datos)
        filas = []
        for nivel, nombre, es_dir in datos:
            neg = nombre.startswith('**') if marcados else es_dir
            n = html.escape(nombre.lstrip('*'))
            filas.append('    ' * nivel + (f'<b>{n}</b>' if neg else n))
        return '<pre>' + '\n'.join(filas) + '</pre>'
    return '<pre>' + html.escape('\n'.join(datos)) + '</pre>'


def enunciado(q):
    en = q.en.split('\n')
    return f'<p>{txt(en[0])}</p>' + pre_html(q.pre) + ''.join(f'<p>{txt(r)}</p>' for r in en[1:] if r.strip())


def _q(tipo, en, ops, ex, f, **k):
    """como aco._q, pero con (texto, correcta): acá hay opciones de crontab que empiezan con «*»"""
    q = dict(tipo=tipo, en=en)
    if ops: q['op'] = [[o, v] for o, v in ops]
    q.update(k)
    q['ex'] = ex
    q['fuente'] = f
    if f == aco.PRAC: q['practica'] = True   # armadas para practicar, no salen de un examen
    return q


def convertir(q, fuente):
    if q.tipo == 'escribir':
        return _q('escribir', enunciado(q), [], txt(q.ex), fuente, resp=[o.removeprefix('✓') for o in q.ops], ph='Escribí el comando')
    ops, vistas = [], set()
    for o in q.ops:  # alguna hoja del campus repite una opción: en el quiz va una vez
        t = txt(o.removeprefix('✓'))
        if t not in vistas:
            vistas.add(t)
            ops.append((t, o.startswith('✓')))
    ex = txt(q.ex)
    if q.tipo == 'varias':
        return _q('varias', enunciado(q), ops, ex, fuente)
    if sorted(t for t, _ in ops) == ['Falso', 'Verdadero']:
        return _q('una', enunciado(q), sorted(ops, key=lambda o: o[0] != 'Verdadero'), ex, fuente, vf=True)
    fijas = [o for o in ops if FIJA.match(re.sub('<[^>]+>', '', o[0]))]
    resto = [o for o in ops if o not in fijas]
    random.Random(hashlib.sha1(q.en.encode()).hexdigest()).shuffle(resto)
    return _q('una', enunciado(q), resto + fijas, ex, fuente)


def claves(q):
    """la misma pregunta con las mismas opciones, o con el mismo enunciado y la misma respuesta (otra hoja con otras opciones)"""
    norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', re.sub('<[^>]+>', '', s.lower().replace('✓', ''))).strip()
    return ((norm(q.en), tuple(sorted(norm(o) for o in q.ops))),
            (norm(q.en), 'ok', tuple(sorted(norm(o) for o in q.ops if o.startswith('✓')))))


def armar(n):
    todas, vistas = [], set()
    for fuente, lista in EXAMENES[n]:
        todas += [(fuente, q) for q in lista]
    todas += BANCOS[n]
    por_tema = {t: [] for t, _, _ in TEMAS[n]}
    for fuente, q in todas:
        sec = JUNTAR.get(n, {}).get(q.sec, q.sec)
        if q.tipo in ('script', 'huecos', 'abierta') or sec not in por_tema: continue
        ks = claves(q)
        if vistas & set(ks): continue
        vistas.update(ks)
        por_tema[sec].append(convertir(q, fuente))
    nombre, cual = NOMBRES[n]
    secciones = [dict(titulo=t, descripcion=d, preguntas=por_tema[s]) for s, t, d in TEMAS[n] if por_tema[s]]
    return nombre, dict(titulo=f'Sistemas Operativos · {cual}',
                        descripcion=f'Las preguntas {ORIGEN[n]}, sin repetir, con la respuesta revisada y el porqué.',
                        secciones=secciones)


CSS_PRE = ('<style>.en pre{font-family:"DejaVu Sans Mono",monospace;font-size:8pt;background:#f8fafc;border:1px solid #cbd5e1;'
           'padding:4pt 7pt;margin:3pt 0 5pt;white-space:pre-wrap}.en p{margin:0 0 3pt}</style></head>')


def documento(q, cual, parte, parcial):
    aco.LETRAS = 'abcdefghijklmn'  # hay hojas del campus con 11 opciones
    doc, n = aco.documento(q, cual)
    doc = doc.replace('</head>', CSS_PRE, 1)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Sistemas Operativos · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      f'{parte}: las preguntas de los parciales, simulacros y bancos, con la respuesta revisada y por qué')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span><span class="chip">(\d+) de práctica</span>',
                 lambda m: '' if m.group(1) == '0' else f'<span class="chip">{m.group(1)} de práctica</span>', doc)
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir. Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.',
                      f'Están las preguntas {BANCO[parcial, parte]}, agrupadas por tema y sin repetir. Al costado de cada una dice de dónde sale.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con las filminas de la cátedra (Stallings) y los comandos se probaron en bash. Cuando la clave de un formulario estaba mal, va directamente la correcta.')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    qs = {}
    for n in (1, 2, 3):
        nombre, q = armar(n)
        for s in q['secciones']:
            for p in s['preguntas']:
                if p['tipo'] == 'escribir':
                    assert p['resp'], p['en'][:80]
                    continue
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:80]
                assert sum(v for _, v in p['op']) == 1 or p['tipo'] == 'varias', p['en'][:80]
                assert sum(v for _, v in p['op']) >= 1, p['en'][:80]
        qs[n] = q
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas:',
              ', '.join(f'{s["titulo"]} {len(s["preguntas"])}' for s in q['secciones']))
    if a.pdf:
        for n, q in qs.items():
            cual = NOMBRES[n][1]
            partes = [('teorico', 'Teórico', lambda s: not s['titulo'].endswith('(laboratorio)'))]
            if n == 3:  # en el 1º y el 2º, las de comandos son las de los exámenes, que ya están resueltas en Parciales
                partes.append(('practico', 'Práctico', lambda s: s['titulo'].endswith('(laboratorio)')))
            for carpeta, parte, filtro in partes:
                sub_ = dict(q, secciones=[s for s in q['secciones'] if filtro(s)])
                doc, k = documento(sub_, cual, parte, n)
                destino = os.path.join(MAT, f'p{n}', carpeta, 'banco-de-preguntas.pdf')
                titulo = f'Sistemas Operativos · Banco de preguntas del {cual} ({parte.lower()})'
                pags = aco.html_a_pdf(doc, destino, titulo, titulo)
                print(os.path.relpath(destino, RAIZ), pags, 'páginas,', k, 'preguntas')


if __name__ == '__main__':
    main()
