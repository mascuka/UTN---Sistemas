#!/usr/bin/env python3
"""Arma la Práctica de diagramas de secuencia (DSI) en un solo HTML que funciona sin internet:
material/diseno-de-sistemas-de-informacion/p1/practico/practica-secuencia.html

Junta plantilla.html + los datos de ejercicios.py + corrector.js + app.js, y antes corre validar.js (con node):
cada solución tiene que pasar su propio corrector y el diagrama vacío no.

Desde la raíz:  python3 herramientas/dsi-secuencia/armar.py
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)
import ejercicios as E  # noqa: E402

DESTINO = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'p1', 'practico', 'practica-secuencia.html')


def datos():
    casos = {k: {kk: vv for kk, vv in v.items() if kk != 'vidas'} for k, v in E.CASOS.items()}
    return dict(casos=casos, ejercicios=E.EJERCICIOS, partes=E.PARTES, basico=E.BASICO, reglas=E.REGLAS)


def main():
    d = datos()
    tmp = os.path.join(AQUI, '.datos.json')
    with open(tmp, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False)
    try:
        r = subprocess.run(['node', os.path.join(AQUI, 'validar.js'), tmp], capture_output=True, text=True)
    finally:
        os.remove(tmp)
    print(r.stdout.strip())
    if r.returncode:
        print(r.stderr.strip()); sys.exit('No pasa la validación: no se arma el HTML.')
    h = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()
    js = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
    h = h.replace('/*DATOS*/', js).replace('/*CORRECTOR*/', open(os.path.join(AQUI, 'corrector.js'), encoding='utf-8').read()) \
         .replace('/*APP*/', open(os.path.join(AQUI, 'app.js'), encoding='utf-8').read())
    with open(DESTINO, 'w', encoding='utf-8') as f: f.write(h)
    print(os.path.relpath(DESTINO, RAIZ), f'{len(h) // 1024} KB,', len(d['ejercicios']), 'ejercicios,', len(d['basico']), 'partes de lo básico')


if __name__ == '__main__':
    main()
