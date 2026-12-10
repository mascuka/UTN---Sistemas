#!/usr/bin/env python3
"""Arma la Práctica de diagramas de secuencia (DSI) para la web: practica/dsi-secuencia/secuencia.js.

Un solo archivo con los estilos, los datos de ejercicios.py, corrector.js y app.js. La web lo carga cuando se abre la
herramienta (HERRAMIENTAS.secuencia en index.html, ruta #/m23/p1/h/secuencia) y llama a DsiSecuencia.montar(elemento).
Antes de escribirlo corre validar.js con node: cada solución pasa su propio corrector y el diagrama vacío no.

Desde la raíz:  python3 herramientas/dsi-secuencia/armar.py      (después, subí el ?v= de secuencia.js en index.html)
"""
import hashlib, json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)
import ejercicios as E  # noqa: E402

DESTINO = os.path.join(RAIZ, 'practica', 'dsi-secuencia', 'secuencia.js')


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
        print(r.stderr.strip()); sys.exit('No pasa la validación: no se arma.')
    css = open(os.path.join(AQUI, 'estilos.css'), encoding='utf-8').read()
    js = ('/* Generado por herramientas/dsi-secuencia/armar.py: no se edita a mano. */\n'
          '(function () { if (document.getElementById("dsq-estilos")) return; const s = document.createElement("style"); s.id = "dsq-estilos";\n'
          f'  s.textContent = {json.dumps(css, ensure_ascii=False)}; document.head.appendChild(s); }})();\n'
          f'window.DSQ_DATOS = {json.dumps(d, ensure_ascii=False)};\n'
          + open(os.path.join(AQUI, 'corrector.js'), encoding='utf-8').read() + '\n'
          + open(os.path.join(AQUI, 'app.js'), encoding='utf-8').read())
    os.makedirs(os.path.dirname(DESTINO), exist_ok=True)
    with open(DESTINO, 'w', encoding='utf-8') as f: f.write(js)
    v = hashlib.sha1(js.encode()).hexdigest()[:7]
    print(os.path.relpath(DESTINO, RAIZ), f'{len(js) // 1024} KB,', len(d['ejercicios']), 'ejercicios,', len(d['basico']), 'partes de lo básico · versión', v)


if __name__ == '__main__':
    main()
