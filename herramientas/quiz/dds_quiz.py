#!/usr/bin/env python3
"""Desarrollo de Software: los quiz de los dos parciales y sus bancos en PDF.

Las preguntas están en dds_preguntas.txt (un archivo de texto fácil de corregir) y de ahí salen:
- quiz/dds-1er-parcial.json   Back-end: capas, Git, HTML y CSS, Bootstrap, SQLite, JavaScript, Node, APIs, Sequelize,
                              Express, Router, middleware y CORS, testing y seguridad.
- quiz/dds-2do-parcial.json   Front-end: React (componentes, props, estado, hooks y eventos), Axios y React Hook Form.
- material/desarrollo-de-software/pX/teorico/banco-de-preguntas.pdf (con --pdf): el banco de cada parcial.

De dónde sale: las revisiones de los cuestionarios semanales del aula virtual (Cuestionarios 1 a 12, 2023 a 2025) y la
del cuestionario de base de datos, con las capturas pasadas a texto. Cada pregunta va una sola vez, con la respuesta
revisada con los apuntes de la cátedra; cuando la clave estaba mal, va la correcta. Las que dependen de un código que
no está en la revisión no se incluyen.

Formato de dds_preguntas.txt: el mismo de com_preguntas.txt (ver com_quiz.py).

Desde la raíz:
  python3 herramientas/quiz/dds_quiz.py           (los dos quiz)
  python3 herramientas/quiz/dds_quiz.py --pdf     (además, los dos bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'desarrollo-de-software')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import varias, vf, escribir, PRAC  # noqa: E402
from bdd_quiz import una  # noqa: E402

FUENTES = dict({f'C{n}': f'Cuestionario {n} · aula virtual' for n in range(1, 13)}, BD='Cuestionario de base de datos · aula virtual', PRAC=PRAC)

PARCIALES = {
    '1': ('dds-1er-parcial', 'Desarrollo de Software · 1º parcial',
          'Desarrollo en capas, Git, HTML y CSS, Bootstrap, SQLite, JavaScript, Node y asincronía, APIs, Sequelize, Express, '
          'Router, middleware y CORS, testing y seguridad: las preguntas de los cuestionarios del aula virtual, sin repetir y con el porqué.'),
    '2': ('dds-2do-parcial', 'Desarrollo de Software · 2º parcial',
          'React (componentes, props, estado, hooks y eventos), Axios y React Hook Form: '
          'las preguntas de los cuestionarios del aula virtual, sin repetir y con el porqué.'),
}
def leer(ruta=os.path.join(AQUI, 'dds_preguntas.txt')):
    """Devuelve {parcial: [(titulo, descripcion, [preguntas])]}."""
    partes = {k: [] for k in PARCIALES}
    sec = None; cur = None

    def cerrar(n):
        nonlocal cur
        if cur is None: return
        en, ops, v, resp, ex, f, ph = cur['en'], cur['ops'], cur['v'], cur['resp'], cur['ex'], cur['f'], cur['ph']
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
    doc = doc.replace('Arquitectura de Computadoras · ', 'Desarrollo de Software · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Las preguntas de los cuestionarios del aula virtual, con la respuesta revisada y por qué')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están transcriptas las preguntas de los cuestionarios semanales del aula virtual (2023 a 2025) y del cuestionario de base de datos, agrupadas por tema y sin repetir.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con los apuntes de la cátedra. Cuando la clave del cuestionario estaba mal, va la correcta.')
    doc = re.sub(r'<span class="chip">(\d+) del campus y de parciales</span>', r'<span class="chip">\1 de los cuestionarios</span>', doc)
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
        for nombre, parte, cual in (('dds-1er-parcial', 'p1', '1º parcial'), ('dds-2do-parcial', 'p2', '2º parcial')):
            if not qs[nombre]['secciones']: continue
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, parte, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Desarrollo de Software · Banco de preguntas · {cual}', f'Desarrollo de Software · Banco de preguntas · {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
