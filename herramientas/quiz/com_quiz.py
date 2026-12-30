#!/usr/bin/env python3
"""Comunicación de Datos: los quiz de los tres parciales y sus bancos en PDF.

Las preguntas están en com_preguntas.txt (un archivo de texto fácil de corregir) y de ahí salen:
- quiz/com-1er-parcial.json   Unidades 1 y 2: sistemas, física, señales, información, capacidad, muestreo, códigos de línea y modulación.
- quiz/com-2do-parcial.json   Unidad 3: PCM y multiplexación, serie y paralelo, RS-232, IEEE 1284, USB, fibra, cables, radioenlaces e inalámbricos.
- quiz/com-3er-parcial.json   Unidades 4 y 5: perturbaciones, control de errores, certificación, OSI y conmutación, y última milla.
- material/comunicacion-de-datos/pX/teorico/banco-de-preguntas.pdf (con --pdf): el banco de cada parcial.

De dónde sale: las revisiones de los parciales del aula virtual (2020 a 2022), el preguntero de «bolillas» de años
anteriores y los pregunteros que juntaron alumnos (2021 a 2024), con las capturas pasadas a texto. Cada pregunta va una
sola vez y con la respuesta revisada con la teoría o con la cuenta; cuando la clave del campus o la marcada por un alumno
estaba mal, va la correcta. Las que dependen de una figura la llevan (recortada del aula virtual, en quiz/img/com/), en el
enunciado o en las opciones.

Formato de com_preguntas.txt:
  # P1 | Título de la sección | Descripción          empieza una sección del parcial 1, 2 o 3 (si el título se repite, sigue la misma)
  ? Enunciado                                        (se puede usar <b>, <sub>, <br>…)
  + opción correcta / - opción incorrecta            una sola «+» es de opción única; dos o más, de varias
  v: V  o  v: F                                      verdadero o falso (sin opciones)
  = respuesta | otra que también vale                para escribir (números o palabras)
  ph: texto de ayuda del cuadro para escribir
  ex: por qué                                        (obligatorio)
  f: AV1                                             de dónde sale (ver FUENTES)
  img: archivo.png                                   la figura del enunciado (en quiz/img/com/)
  [[archivo.png]]                                    una figura adentro del enunciado o de una opción (las opciones que eran imágenes)
Las líneas que empiezan con «//» son comentarios.

Desde la raíz:
  python3 herramientas/quiz/com_quiz.py           (los tres quiz)
  python3 herramientas/quiz/com_quiz.py --pdf     (además, los tres bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'comunicacion-de-datos')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import varias, vf, escribir, PRAC  # noqa: E402
from bdd_quiz import una  # noqa: E402

FUENTES = {
    'AV1': '1º parcial · aula virtual',
    'AV2': '2º parcial · aula virtual',
    'AV3': '3º parcial · aula virtual',
    'BOL': 'Preguntero de bolillas · años anteriores',
    'PRE1': 'Preguntero de alumnos · 1º parcial',
    'PRE2': 'Preguntero de alumnos · 2º parcial',
    'PRE3': 'Preguntero de alumnos · 3º parcial',
    'SIM': 'Simulacro del 1º parcial',
    'PRAC': PRAC,
}

PARCIALES = {
    '1': ('com-1er-parcial', 'Comunicación de Datos · 1º parcial',
          'Sistemas de comunicación, física y decibeles, señales y Fourier, teoría de la información, velocidades y capacidad, muestreo, códigos de línea y modulación: '
          'las preguntas de los parciales del aula virtual y de los pregunteros, sin repetir y con el porqué.'),
    '2': ('com-2do-parcial', 'Comunicación de Datos · 2º parcial',
          'PCM y multiplexación, transmisión serie y paralelo, RS-232, IEEE 1284, USB, fibra óptica, cables y cableado, radioenlaces, satélites e inalámbricos: '
          'las preguntas de los parciales del aula virtual y de los pregunteros, sin repetir y con el porqué.'),
    '3': ('com-3er-parcial', 'Comunicación de Datos · 3º parcial',
          'Ruido y perturbaciones, control de errores, certificación del cableado, modelo OSI y conmutación, y última milla (dial-up, xDSL, cable módem y fibra): '
          'las preguntas de los parciales del aula virtual y de los pregunteros, sin repetir y con el porqué.'),
}


def leer(ruta=os.path.join(AQUI, 'com_preguntas.txt')):
    """Devuelve {parcial: [(titulo, descripcion, [preguntas])]}."""
    partes = {k: [] for k in PARCIALES}
    sec = None; cur = None

    def cerrar(n):
        nonlocal cur
        if cur is None: return
        fig = lambda t: re.sub(r'\[\[([\w.-]+)\]\]', lambda m: f'<img src="quiz/img/com/{m.group(1)}" alt="">', t)
        for x in [cur.get('img')] + re.findall(r'\[\[([\w.-]+)\]\]', cur['en'] + ' '.join(cur['ops'])):
            if x: assert os.path.exists(os.path.join(RAIZ, 'quiz', 'img', 'com', x)), f'{ruta}:{n} falta la figura {x}'
        en, ops, v, resp, ex, f, ph = fig(cur['en']), [fig(o) for o in cur['ops']], cur['v'], cur['resp'], cur['ex'], cur['f'], cur['ph']
        donde = f'{ruta}:{n} «{en[:50]}»'
        assert ex, 'falta ex: ' + donde
        assert f in FUENTES, 'fuente desconocida: ' + donde
        fu = FUENTES[f]
        if v is not None:
            assert not ops and not resp, donde
            q = vf(en, v, ex, fu)
        elif resp:
            assert not ops, donde
            k = {'ph': ph} if ph else {}
            q = escribir(en, resp, ex, fu, **k)
        else:
            nok = sum(o.startswith('*') for o in ops)
            assert nok >= 1 and len(ops) >= 2, 'sin correcta u opciones: ' + donde
            q = una(en, ops, ex, fu) if nok == 1 else varias(en, ops, ex, fu)
        if cur.get('img'): q['img'] = 'quiz/img/com/' + cur['img']
        sec[2].append(q)
        cur = None

    with open(ruta, encoding='utf-8') as fh:
        for n, l in enumerate(fh, 1):
            l = l.rstrip('\n')
            if not l.strip() or l.startswith('//'): continue
            if l.startswith('# '):
                cerrar(n)
                p, t, d = ([x.strip() for x in l[2:].split('|')] + [''])[:3]
                sec = next((x for x in partes[p[1]] if x[0] == t), None)   # la misma sección puede seguir más abajo
                if sec is None: sec = (t, d, []); partes[p[1]].append(sec)
                continue
            if l.startswith('? '):
                cerrar(n); cur = dict(en=l[2:].strip(), ops=[], v=None, resp=[], ex='', f='', ph=''); continue
            assert cur is not None, f'{ruta}:{n} línea fuera de una pregunta'
            if l.startswith('+ '): cur['ops'].append('*' + l[2:].strip())
            elif l.startswith('- '): cur['ops'].append(l[2:].strip())
            elif l.startswith('v: '): cur['v'] = l[3:].strip().upper() == 'V'
            elif l.startswith('= '): cur['resp'] = [r.strip() for r in l[2:].split('|') if r.strip()]
            elif l.startswith('ph: '): cur['ph'] = l[4:].strip()
            elif l.startswith('ex: '): cur['ex'] = l[4:].strip()
            elif l.startswith('f: '): cur['f'] = l[3:].strip()
            elif l.startswith('img: '): cur['img'] = l[5:].strip()
            elif l.startswith('  ') and cur['ex']: cur['ex'] += ' ' + l.strip()
            elif l.startswith('  '): cur['en'] += ' ' + l.strip()
            else: raise SystemExit(f'{ruta}:{n} no entiendo la línea: {l[:60]}')
        cerrar(n)
    return partes


def armar():
    partes = leer(); out = {}
    for p, (nombre, titulo, desc) in PARCIALES.items():
        out[nombre] = dict(titulo=titulo, descripcion=desc,
                           secciones=[dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in partes[p] if ps])
    return out


def documento(q, cual):
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Comunicación de Datos · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Las preguntas de los parciales del aula virtual y de los pregunteros, con la respuesta revisada y por qué')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de las revisiones de los parciales del aula virtual (2020 a 2022), del preguntero de «bolillas» de años anteriores '
                      'y de los pregunteros que juntaron alumnos, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. '
                      'Cuando la clave del campus o la respuesta marcada en un preguntero estaba mal, va la correcta.')
    doc = re.sub(r'<span class="chip">(\d+) del campus y de parciales</span>', r'<span class="chip">\1 de parciales y pregunteros</span>', doc)
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con el mismo estilo.')
    return doc, n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--pdf', action='store_true'); a = ap.parse_args()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, 'repetida: ' + p['en'][:60]; vistos.add(p['en'])
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, parte, cual in (('com-1er-parcial', 'p1', '1º parcial'), ('com-2do-parcial', 'p2', '2º parcial'), ('com-3er-parcial', 'p3', '3º parcial')):
            if not qs[nombre]['secciones']: continue
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, parte, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Comunicación de Datos · Banco de preguntas · {cual}', f'Comunicación de Datos · Banco de preguntas · {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
