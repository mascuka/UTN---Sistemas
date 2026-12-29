#!/usr/bin/env python3
"""Paradigmas de Programación: el quiz de cada parcial y su banco en PDF.

Arma, desde las preguntas de ppr_datos_p1.py y ppr_datos_p2.py:
- quiz/ppr-1er-parcial.json   Cuestionarios 1 a 3: paradigmas y lenguajes, imperativo y estructurado, objetos (Smalltalk).
- quiz/ppr-2do-parcial.json   Cuestionarios 4 a 6: funcional (Haskell), lógico (Prolog) y elementos constitutivos.
- material/paradigmas-de-programacion/{p1,p2}/teorico/banco-de-preguntas.pdf

De dónde sale: las revisiones de los seis cuestionarios teóricos del campus (2020, 2021 y 2024, varios intentos de cada uno),
sin repetir. La clave es la del campus, revisada con los apuntes de la cátedra; las preguntas con código Haskell se
comprobaron con GHC. Las revisiones no se publican.

Desde la raíz:
  python3 herramientas/quiz/ppr_quiz.py           (los dos quiz)
  python3 herramientas/quiz/ppr_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, hashlib, json, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'paradigmas-de-programacion')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
import ppr_datos_p1 as P1  # noqa: E402
import ppr_datos_p2 as P2  # noqa: E402

FIJA = re.compile(r'^(todas|ninguna|las opciones anteriores)\b', re.I)


def una(en, ops, ex, f):
    """Mezcla las opciones siempre igual (la semilla es el enunciado); «Todas…» y «Ninguna…» quedan al final, como en el campus."""
    fijas = [o for o in ops if FIJA.match(o.lstrip('*'))]
    resto = [o for o in ops if o not in fijas]
    random.Random(hashlib.sha1(en.encode()).hexdigest()).shuffle(resto)
    return aco._q('una', en, resto + fijas, ex, f)


def secciones(lista):
    return [dict(titulo=t, descripcion=d, preguntas=[una(en, ops, ex, fuente) for en, ops, ex in ps]) for _u, t, fuente, d, ps in lista]


def armar():
    return {
        'ppr-1er-parcial': dict(titulo='Paradigmas · 1º parcial',
                                descripcion='Paradigmas y lenguajes, programación imperativa y estructurada, y objetos en Smalltalk: las preguntas de los cuestionarios 1 a 3 del campus, con el porqué.',
                                secciones=secciones(P1.SECCIONES)),
        'ppr-2do-parcial': dict(titulo='Paradigmas · 2º parcial',
                                descripcion='Paradigma funcional (Haskell), lógico (Prolog) y elementos constitutivos: las preguntas de los cuestionarios 4 a 6 del campus, con el porqué.',
                                secciones=secciones(P2.SECCIONES)),
    }


def documento(q, cual, cuest):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Paradigmas de Programación · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      f'Las preguntas de los cuestionarios {cuest} del campus, con la respuesta revisada y por qué')
    doc = re.sub(r'<span class="chip">\d+ del campus y de parciales</span><span class="chip">0 de práctica</span>',
                 f'<span class="chip">cuestionarios {cuest}</span>', doc)
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir. Al costado de cada una dice de dónde sale; las marcadas «Práctica» son ejercicios armados con el mismo estilo.',
                      f'Están las preguntas de los cuestionarios teóricos {cuest} del campus (2020, 2021 y 2024, de varios intentos), agrupadas por tema y sin repetir. Al costado de cada una dice de qué cuestionario sale. El cuestionario se toma presencial, en 25 minutos: las opciones repiten frases del apunte de la cátedra.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con los apuntes de la cátedra; las que tienen código Haskell se probaron con GHC.')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                clave = (p['en'], tuple(sorted(o for o, _ in p['op'])))
                assert clave not in vistos, p['en'][:60]
                vistos.add(clave)
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:60]
                assert sum(v for _, v in p['op']) == 1, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, cuest, sub_ in (('ppr-1er-parcial', '1º parcial', '1 a 3', 'p1'), ('ppr-2do-parcial', '2º parcial', '4 a 6', 'p2')):
            doc, n = documento(qs[nombre], cual, cuest)
            destino = os.path.join(MAT, sub_, 'teorico', 'banco-de-preguntas.pdf')
            titulo = f'Paradigmas de Programación · Banco de preguntas del {cual}'
            pags = aco.html_a_pdf(doc, destino, titulo, titulo)
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
