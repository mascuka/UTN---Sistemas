"""Cuenta las preguntas de cada quiz (quiz/*.json) y las guarda en quiz/cuentas.json.

La portada de cada materia muestra ese número en la tarjeta de la parte («59» al lado del ícono del quiz). Correrlo
después de armar o cambiar un quiz:

    python3 herramientas/quiz/cuentas.py
"""
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA = os.path.join(RAIZ, 'quiz')
SALIDA = os.path.join(CARPETA, 'cuentas.json')

cuentas = {}
for nombre in sorted(os.listdir(CARPETA)):
    if not nombre.endswith('.json') or nombre == 'cuentas.json':
        continue
    with open(os.path.join(CARPETA, nombre), encoding='utf-8') as f:
        datos = json.load(f)
    n = sum(len(s.get('preguntas', [])) for s in datos.get('secciones', []))
    if n:
        cuentas['quiz/' + nombre] = n

with open(SALIDA, 'w', encoding='utf-8') as f:
    json.dump(cuentas, f, ensure_ascii=False, indent=1, sort_keys=True)
    f.write('\n')
print(f'{len(cuentas)} quiz, {sum(cuentas.values())} preguntas → quiz/cuentas.json')
