#!/usr/bin/env python3
"""Algoritmos y Estructuras de Datos (6): con los cuestionarios del campus de 2023 (aed_campus.json, la transcripción)
y las claves y explicaciones de aed_ex.py, arma
  1) herramientas/cuestionarios-aed/preguntas.json, con el que herramientas/cuestionarios-back/generar.py arma los PDF
     de los cuestionarios resueltos (uno por parcial, con el estilo de la revisión del campus), y
  2) los quiz de cada parcial: quiz/aed-1er-parcial.json … quiz/aed-parcial-5.json (una sección por cuestionario).
Las figuras de la cátedra están en quiz/img/aed/ (los retratos de las preguntas de historia no se usan).
Uso, desde la raíz:  python3 herramientas/quiz/aed_quiz.py
  y después:          python3 herramientas/cuestionarios-back/generar.py --fuente CARPETA_OPEN_SANS --datos herramientas/cuestionarios-aed/preguntas.json
"""
import json, os, random, re, sys, zlib

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import aed_ex as X  # noqa: E402

TEMAS = {
    '00': 'Reglas del juego', '01': 'Fundamentos', '02': 'Estructuras secuenciales', '03': 'Tipos estructurados básicos',
    '04': 'Estructuras condicionales', '05': 'Condicionales: variantes', '06': 'Ciclo while', '07': 'Ciclo for',
    '08': 'Ciclos: variantes', '09': 'Secuencias de caracteres', '10': 'Subproblemas y funciones', '11': 'Funciones en detalle',
    '12': 'Programación modular', '13': 'Módulos y paquetes', '14': 'Recursividad', '15': 'Arreglos unidimensionales',
    '16': 'Ordenamiento y búsqueda', '17': 'Arreglos: casos de estudio I', '18': 'Arreglos: casos de estudio II',
    '19': 'Registros y objetos', '20': 'Arreglos de objetos', '21': 'Arreglos bidimensionales', '22': 'Ordenamiento',
    '23': 'Archivos', '24': 'Archivos de texto', '25': 'Archivos: aplicaciones', '26': 'Archivos: gestión ABM',
    '27': 'Análisis de algoritmos', '28': 'Pilas y colas', '29': 'Árboles binarios de búsqueda', '30': 'Grafos',
    '31': 'Divide y vencerás', '32': 'Ávidos, programación dinámica y backtracking',
    'p5': 'Parcial 5 (24/11/2023)', 'p521': 'Parcial 5 (19/11/2021)', 'f21': 'Final teórico (09/12/2021)', 'f20': 'Final teórico (03/12/2020)',
}
PARCIALES = [  # (archivo, nombre, cuestionarios)
    ('1er-parcial', '1º Parcial', range(1, 10)), ('2do-parcial', '2º Parcial', range(10, 15)),
    ('3er-parcial', '3º Parcial', range(15, 23)), ('4to-parcial', '4º Parcial', range(23, 28)),
    ('parcial-5', 'Parcial 5', range(28, 33)),
]
EXTRA = {'parcial-5': ['p5', 'p521', 'f21', 'f20']}   # además de los cuestionarios: el Parcial 5 de 2023 y, de 2021 y del final teórico 2020 y 2021, las que no estaban
CHIPS = {'p5': 'Parcial 5', 'p521': 'Parcial 5 · 2021', 'f21': 'Final 2021', 'f20': 'Final 2020'}
DESTINO_PDF = 'material/algoritmos-y-estructuras-de-datos/cuestionarios'


def preguntas():
    """cada pregunta del campus, ya resuelta: {c, n, tipo, en, op, marcadas, ok, estado, puntos, ex, img, filas}"""
    datos = json.load(open(os.path.join(AQUI, 'aed_campus.json'), encoding='utf-8'))
    out = {}
    for cu in datos['cuestionarios']:
        c = cu['n']
        for q in cu['preguntas']:
            k = f"{c}.{q['n']}"
            p = dict(q, c=c, clave=k)
            if k in X.OPCIONES:
                ops, ok, corte = X.OPCIONES[k]
                p['en'] = p['en'][:p['en'].index(corte)].rstrip()
                p['en'] = re.sub(r'<p>$', '', p['en']).rstrip()
                p.update(tipo='una', op=ops, marcadas=ok, ok=ok)
            elif k in X.FILAS:
                f = X.FILAS[k]
                if 'corte' in f:
                    p['en'] = p['en'][:p['en'].index(f['corte'])].rstrip()
                else:
                    p['en'] = f['en']
                r = X.R.get(k, [None] * len(f['filas']))
                p['tipo'] = 'filas'
                p['filas'] = [dict(t=t, ok=okv, r=r[i] or okv) for i, (t, okv) in enumerate(f['filas'])]
            elif p['tipo'] == 'num':
                p['filas'] = [dict(t='Respuesta:', r=p['respondido'], ok=p['clave'])]
            else:
                if p['estado'] == 'Correcta':
                    p['ok'] = p['marcadas']
                elif k in X.OK:
                    p['ok'] = X.OK[k]
                else:
                    raise SystemExit(f'{k}: estuvo mal en el intento y no tiene la clave en aed_ex.OK')
            for campo, valor in X.ARREGLOS.get(k, {}).items():
                if campo == 'en_reemplazo':
                    assert valor[0] in p['en'], (k, valor[0])
                    p['en'] = p['en'].replace(*valor)
                else:
                    p['op'][int(campo[2:])] = valor
            if k in X.FIGURAS:
                p['img'] = 'quiz/img/aed/' + X.FIGURAS[k]
            p['ex'] = X.EX.get(k)
            if not p['ex']:
                raise SystemExit(f'{k}: falta el «por qué» en aed_ex.EX')
            out[k] = p
    return datos, out


def para_pdf(p):
    q = dict(origen='2023', seccion=p['c'], chip=f"Cuestionario {p['c']}" if p['c'].isdigit() else CHIPS[p['c']], en=p['en'], estado=p['estado'] or 'Correcta',
             puntos=p['puntos'], ex=p['ex'])
    if p.get('img'): q['img'] = p['img']
    if p['tipo'] in ('filas', 'num'):
        q['filas'] = p['filas']
    else:
        q.update(op=p['op'], marcadas=p['marcadas'], ok=p['ok'], varias=p['tipo'] == 'varias', vf=p['tipo'] == 'vf')
    if X.OJO.get(p['clave']): q['ojo'] = X.OJO[p['clave']]
    return q


def mezclar(op, clave):
    """el quiz muestra las opciones en el orden dado: se mezclan siempre igual para cada pregunta (menos V/F)"""
    op = list(op)
    random.Random(zlib.crc32(clave.encode())).shuffle(op)
    return op


def para_quiz(p):
    fuente = f"Cuestionario {p['c']} (2023)" if p['c'].isdigit() else TEMAS[p['c']]
    img = f'<img src="{p["img"]}" alt="" style="display:block;max-width:100%;max-height:260px;background:#fff;border-radius:6px;margin:6px 0">' if p.get('img') else ''
    if p['tipo'] == 'num':
        return [dict(tipo='escribir', en=p['en'] + img, resp=[p['clave']], ph='El valor…', ex=p['ex'], fuente=fuente)]
    if p['tipo'] == 'filas':
        derechas = []
        for f in p['filas']:
            if f['ok'] not in derechas: derechas.append(f['ok'])
        out = []
        for i, f in enumerate(p['filas']):
            op = [[d, d == f['ok']] for d in derechas]
            out.append(dict(tipo='una', en=f"{p['en']}<div style=\"margin-top:6px\"><b>{f['t']}</b></div>",
                            op=mezclar(op, f"{p['clave']}.{i}"), ex=p['ex'], fuente=fuente))
        return out
    op = [[o, i in p['ok']] for i, o in enumerate(p['op'])]
    if p['tipo'] != 'vf': op = mezclar(op, p['clave'])
    q = dict(tipo=p['tipo'], en=p['en'] + img, op=op, ex=p['ex'], fuente=fuente)
    if X.OJO.get(p['clave']): q['mal'] = X.OJO[p['clave']]
    return [q]


def main():
    datos, P = preguntas()
    cab = {c['n']: c for c in datos['cuestionarios']}
    # 1) los PDF: el 00 aparte y uno por parcial
    docs = []
    grupos = [('00', 'cuestionario-00-reglas-del-juego.pdf', 'Cuestionario 00 · Reglas del juego', None, ['00'])]
    for arch, nombre, rango in PARCIALES:
        cs = [f'{i:02d}' for i in rango] + EXTRA.get(arch, [])
        grupos.append((f'{rango[0]:02d} a {rango[-1]:02d}', f'cuestionarios-{arch}.pdf', f'Cuestionarios del {nombre}' if nombre[0].isdigit() else f'Cuestionarios del {nombre}',
                       nombre, cs))
    for n, archivo, titulo, unidad, cs in grupos:
        secs = [dict(n=c, titulo=(f"Cuestionario {c} · {TEMAS[c]} · {cab[c]['fecha']} · {cab[c]['nota']}" if c.isdigit() else
                                  f"{TEMAS[c]}" + (f" · {cab[c]['nota']}" if cab[c]['nota'] else ' · las que no estaban en los cuestionarios')),
                     corto=f"Cuestionario {c} · {TEMAS[c]}" if c.isdigit() else TEMAS[c], nota=cab[c]['nota']) for c in cs]
        ps = [para_pdf(p) for k, p in P.items() if p['c'] in cs]
        docs.append(dict(n=n, archivo=archivo, titulo=titulo, unidad=unidad, intento=None, secciones=secs, preguntas=ps))
    os.makedirs(os.path.join(RAIZ, 'herramientas', 'cuestionarios-aed'), exist_ok=True)
    with open(os.path.join(RAIZ, 'herramientas', 'cuestionarios-aed', 'preguntas.json'), 'w', encoding='utf-8') as fh:
        json.dump(dict(materia='Algoritmos y Estructuras de Datos', destino=DESTINO_PDF, html=True, cuestionarios=docs), fh, ensure_ascii=False, indent=1)
    print('cuestionarios-aed/preguntas.json:', len(docs), 'PDF,', sum(len(d['preguntas']) for d in docs), 'preguntas')
    # 2) los quiz (sin el 00: es de reglas de la cursada)
    for arch, nombre, rango in PARCIALES:
        secciones = []
        for c in [f'{i:02d}' for i in rango] + EXTRA.get(arch, []):
            qs = [q for k, p in P.items() if p['c'] == c for q in para_quiz(p)]
            secciones.append(dict(titulo=f'Ficha {c} · {TEMAS[c]}' if c.isdigit() else TEMAS[c], preguntas=qs))
        quiz = dict(titulo=f'AED · {nombre}', descripcion=f'Las preguntas de los cuestionarios del campus de las fichas {rango[0]:02d} a {rango[-1]:02d} (2023), con la respuesta correcta y el porqué.',
                    secciones=secciones)
        ruta = os.path.join(RAIZ, 'quiz', f'aed-{arch}.json')
        with open(ruta, 'w', encoding='utf-8') as fh:
            json.dump(quiz, fh, ensure_ascii=False, indent=1)
            fh.write('\n')
        print(os.path.basename(ruta), sum(len(s['preguntas']) for s in secciones), 'preguntas ·', ', '.join(f"{s['titulo'][:8]} {len(s['preguntas'])}" for s in secciones))
    # 3) el del final: todo junto, una sección por parcial (el final teórico sale de las mismas preguntas)
    secciones = []
    for arch, nombre, rango in PARCIALES:
        qs = [q for c in [f'{i:02d}' for i in rango] + EXTRA.get(arch, []) for k, p in P.items() if p['c'] == c for q in para_quiz(p)]
        secciones.append(dict(titulo=f'{nombre} · fichas {rango[0]:02d} a {rango[-1]:02d}', preguntas=qs))
    quiz = dict(titulo='AED · Final', descripcion='Todas las preguntas de los cuestionarios del campus, de los parciales 5 y de los finales teóricos, por parcial.',
                secciones=secciones)
    ruta = os.path.join(RAIZ, 'quiz', 'aed-final.json')
    with open(ruta, 'w', encoding='utf-8') as fh:
        json.dump(quiz, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print(os.path.basename(ruta), sum(len(s['preguntas']) for s in secciones), 'preguntas ·', ', '.join(f"{s['titulo'][:10]} {len(s['preguntas'])}" for s in secciones))


if __name__ == '__main__':
    main()
