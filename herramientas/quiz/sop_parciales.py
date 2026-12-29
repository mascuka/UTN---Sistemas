#!/usr/bin/env python3
"""Sistemas Operativos (15): los exámenes del aula virtual de 2024, «en papel» y resueltos.
  · 1º parcial (08/06/2024) y el cuestionario de laboratorio para el 1º parcial (04/06/2024).
  · 2º parcial (04/10/2024), el simulacro de laboratorio (30/09/2024) y el simulacro 2 adicional (03/10/2024).
  · Simulacro del 3º parcial, parte laboratorio (noviembre de 2024): tres shell scripts y tres preguntas de opción.
  · 3º parcial 2K7 (07/11/2023, teórico y laboratorio, con tres preguntas a desarrollar) y 3º parcial teórico 2K4 (01/11/2021).
Se rehace cada página como se ve en el campus (el recuadro «Pregunta N», las opciones con su círculo o su cuadradito, la
salida de free como en la terminal, las jerarquías de directorios) y encima va la resolución a mano: la letra correcta
encerrada, la cruz en los cuadraditos y una nota corta cuando ayuda. No van los datos del intento ni la corrección del
campus; cuando la clave del campus estaba mal, va la correcta. Cada examen es una sola página del alto que haga falta;
abajo, después de la línea punteada, el código completo de los shell scripts con un ejemplo de lo que muestran, y lo que no
entra en el cuadro de las preguntas a desarrollar.
Los datos están en sop_examenes.py y las soluciones en sop_soluciones/ (se corren con bash al armar el PDF).
Desde la raíz:  python3 herramientas/quiz/sop_parciales.py [clave …]      (claves: p1-2024 p1-lab-2024 p2-2024 p2-sim1 p2-sim2 p3-sim p3-2k7-2023 p3-2k4-2021)
"""
import html, os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A                 # noqa: E402
import ssl_papel as SP             # noqa: E402
from aed_parciales import CSS_AV   # noqa: E402  (también trae .resp y .caja, el cuadro de «Respuesta:»)
import sop_examenes as X           # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'sistemas-operativos')
SOL = os.path.join(AQUI, 'sop_soluciones')
E = lambda s: html.escape(s, quote=False)

CSS = """
.av p { text-align: left; }
.av .enun { white-space: normal; }
.av .sel1 { margin: 6pt 0 2pt; }
.av .opc div { grid-template-columns: 16pt 19pt 1fr; }
.av .opc .circ { white-space: nowrap; margin-left: -2.5pt; }
.av .opc span:last-child { overflow-wrap: anywhere; }
.av .chk { width: 9pt; height: 9pt; border: .8pt solid #6a737b; border-radius: 1.5pt; margin-top: 2.5pt; position: relative; background: #fff; }
.av .chk .x { position: absolute; left: -1pt; top: -9pt; font-family: Mano; color: #1d4ed8; font-size: 19pt; font-weight: 700; line-height: 1; }
.av .cont { background: #e7f3f5; border-radius: 3pt; padding: 8pt 12pt; }
.av .arbol { margin: 4pt 0 6pt; font-size: 9.4pt; line-height: 1.55; }
.av .arbol div { white-space: nowrap; } .av .arbol .d { font-weight: 700; font-style: italic; }
.av .arch { margin: 3pt 0 6pt 22pt; font-style: italic; line-height: 1.6; }
.av pre.term { background: #300a24; color: #f2f2f2; font-family: 'DejaVu Sans Mono', monospace; font-size: 8.3pt; line-height: 1.25; padding: 4pt 8pt;
  margin: 4pt 0 6pt; width: max-content; border-radius: 1pt; }
.av .texto { border: .8pt solid #8f959e; border-radius: 3pt; background: #fff; margin-top: 7pt; }
.av .texto .barra { border-bottom: .8pt solid #dee2e6; padding: 2pt 6pt; font-size: 7.6pt; color: #6a737b; letter-spacing: 3pt; }
.av .texto .mano { margin: 6pt 8pt 10pt; font-size: 14pt; }
.av .hueco { display: inline-block; min-width: 54pt; border: .8pt solid #8f959e; border-radius: 3pt; background: #fff; padding: 0 7pt; margin: 2pt 1pt;
  vertical-align: middle; } .av .hueco .mano { font-size: 14.5pt; line-height: 1.15; }
.av .texto .mano.larga { font-size: 13.5pt; line-height: 1.25; }
.dev ul { margin: 2pt 0 5pt 14pt; padding: 0; } .dev li { margin: 2pt 0; } .dev p { margin: 0 0 4pt; }
.dev table.tb { border-collapse: collapse; margin: 3pt 0 2pt; font-size: 9pt; } .dev table.tb th, .dev table.tb td { border: .6pt solid #999; padding: 2pt 8pt; text-align: center; }
.dev table.tb th { background: #eee; }
.dev h3 { font-size: 10.2pt; margin: 8pt 0 3pt; break-after: avoid; } .dev h3:first-child { margin-top: 0; }
.dev pre.cod { font-family: 'DejaVu Sans Mono', monospace; font-size: 7.9pt; line-height: 1.28; background: #fafafa; border: .6pt solid #ccc; padding: 5pt 7pt;
  white-space: pre-wrap; margin: 2pt 0 6pt; }
.dev pre.salida { background: #1f1e1d; color: #ece9e1; border: none; }
.dev .ent { font-size: 8.6pt; color: #333; margin: 2pt 0; }
.dev pre.salida .tec { color: #fbbf24; font-weight: 700; }
"""

MIGA = '<div class="miga">Página Principal / Mis cursos / {} / {} / <span>{}</span></div>'


def txt(s):
    """enunciado u opción: si ya trae etiquetas (<b>, <u>) va como está; si no, se escapa. Los saltos de renglón se respetan."""
    s = s if re.search(r'</?(b|u|i)>|&\w+;', s) else E(s)
    return s.replace('\n', '<br>')


def pre_html(pre):
    if pre is None: return ''
    tipo, datos = pre
    if tipo == 'arbol':
        marcados = any(n.startswith('**') for _, n, _ in datos)
        filas = ''
        for nivel, nombre, es_dir in datos:
            neg = nombre.startswith('**') if marcados else es_dir
            filas += f'<div style="padding-left:{nivel * 26}pt"{" class=d" if neg else ""}>{E(nombre.lstrip("*"))}</div>'
        return f'<div class="arbol">{filas}</div>'
    if tipo == 'archivo':
        return '<div class="arch">' + '<br>'.join(E(r) for r in datos) + '</div>'
    if tipo == 'term':
        return '<pre class="term">' + E('\n'.join(datos)) + '</pre>'
    raise ValueError(tipo)


def info(n, pts):
    return f'<div class="info">Pregunta <b>{n}</b><div>Sin responder aún</div><div>Puntúa como {pts}</div></div>'


def opciones(q):
    ok = [i for i, o in enumerate(q.ops) if o.startswith('✓')]
    ops = [o.removeprefix('✓') for o in q.ops]
    if q.tipo == 'una':
        h = '<div class="sel1">Seleccione una:</div><div class="opc">'
        for i, o in enumerate(ops):
            let = chr(97 + i) + '.'
            h += (f'<div><span class="radio{" si" if i in ok else ""}"></span><span>{"<span class=circ>" + let + "</span>" if i in ok else let}</span>'
                  f'<span>{txt(o)}</span></div>')
    else:
        h = '<div class="sel1">Seleccione una o más de una:</div><div class="opc">'
        for i, o in enumerate(ops):
            x = '<span class="x">X</span>' if i in ok else ''
            h += f'<div><span class="chk">{x}</span><span>{chr(97 + i)}.</span><span>{txt(o)}</span></div>'
    return h + '</div>'


def pregunta(n, q):
    en = q.en.split('\n')
    # el contenido del archivo, la salida de free o el árbol van después del primer párrafo, como en el campus
    cuerpo = f'<p class="enun">{txt(en[0])}</p>' + pre_html(q.pre) + ''.join(f'<p class="enun">{txt(r)}</p>' for r in en[1:] if r.strip())
    if q.tipo == 'huecos':  # los huecos van completados a mano, en el lugar del texto
        cuerpo = cuerpo.replace('[[', '<span class="hueco"><span class="mano">').replace(']]', '</span></span>')
    elif q.tipo == 'script':
        cuerpo += (f'<div class="texto"><div class="barra">¶ B I ≡ ≡ 🔗 ⌧ 🖼</div>'
                   f'<div class="mano">{E(q.script)} <span class="atras">(sigue atrás)</span></div></div>')
    elif q.tipo == 'abierta':
        cuerpo += (f'<div class="texto"><div class="barra">¶ B I ≡ ≡ 🔗 ⌧ 🖼</div>'
                   f'<div class="mano larga">{E(q.script)} <span class="atras">(sigue atrás)</span></div></div>')
    elif q.tipo == 'escribir':
        cuerpo += f'<div class="resp">Respuesta: <div class="caja"><div class="mano">{E(q.ops[0].removeprefix("✓"))}</div></div></div>'
    else:
        cuerpo += opciones(q)
    if q.nota:
        cuerpo += f'<div class="mano it">{q.nota}</div>'
    return f'<div class="que">{info(n, q.pts)}<div class="cont">{cuerpo}</div></div>'


# ───────────── ejemplos de ejecución de los shell scripts ─────────────
DF_I = """S.ficheros     Nodos-i  NUsados  NLibres NUso% Montado en
tmpfs           502388      912   501476    1% /run
/dev/sda2      1310720   223541  1087179   18% /
tmpfs           502388        1   502387    1% /dev/shm
/dev/sda1            0        0        0     - /boot/efi
/dev/sdb1       655360       27   655333    1% /media/datos
"""
# Lo que necesita root (dar de alta usuarios y grupos) o depende de la máquina (df) se reemplaza por funciones que hacen
# lo mismo sin tocar el sistema donde se arma el PDF.
SIMULA = r'''
useradd() { return 0; }
groupadd() { return 0; }
gpasswd() { echo "Añadiendo al usuario $2 al grupo $3"; }
whoami() { echo alumno; }
df() { cat "$SOP_DF"; }
sleep() { :; }
read() { builtin read "$@"; local s=$? v="${!#}"; test $s -eq 0 && printf '\x01%s\x02\n' "${!v}"; return $s; }
export -f useradd groupadd gpasswd whoami df sleep read
'''
EJEMPLOS = {
    'p2-simulacro-1-archivo.sh': [],
    'p3-simulacro-1-autoevaluacion.sh': ['notas', 'fotos', 'apuntes.pdf'],
    'p3-simulacro-2-alta-de-usuario.sh': ['notas'],
    'p3-simulacro-3-alta-de-grupo.sh': ['notas/tp1.txt', 'notas', 'fotos/playa.jpg', 'nada.txt'],
}


def ejecutar(script, entrada):
    """corre el script con bash en un directorio de prueba y devuelve lo que muestra"""
    args = EJEMPLOS[script]
    with tempfile.TemporaryDirectory() as tmp:
        for ruta, contenido in (('notas/tp1.txt', 'Tema: procesos\nEntrega: viernes\n'), ('notas/tp2.txt', 'Tema: memoria\nEntrega: lunes\n'),
                                ('notas/lista', 'pan\nleche\nyerba\n'), ('fotos/playa.jpg', 'x' * 3000), ('fotos/sierras.jpg', 'x' * 5000),
                                ('apuntes.pdf', '%PDF')):
            os.makedirs(os.path.join(tmp, os.path.dirname(ruta)), exist_ok=True)
            open(os.path.join(tmp, ruta), 'w').write(contenido)
        os.makedirs(os.path.join(tmp, 'notas', 'viejas'))
        os.makedirs(os.path.join(tmp, 'fotos', '2023'))
        open(os.path.join(tmp, 'df.txt'), 'w').write(DF_I)
        env = dict(os.environ, HOME=tmp, SOP_DF=os.path.join(tmp, 'df.txt'), LANG='C.UTF-8')
        cmd = SIMULA + f'bash {os.path.join(SOL, script)} ' + ' '.join(args)
        r = subprocess.run(['bash', '-c', cmd], input=entrada, capture_output=True, text=True, cwd=tmp, env=env, timeout=20)
        assert r.returncode == 0, (script, r.stderr)
        assert not r.stderr, (script, r.stderr)
        salida = r.stdout.replace(tmp, '~')
        if script == 'p2-simulacro-1-archivo.sh':
            nombre = entrada.split('\n')[1]
            salida += f'\n$ cat ~/{nombre}\n' + open(os.path.join(tmp, nombre)).read()
    return (f'./{script} ' + ' '.join(args)).strip(), salida


def desarrollo(titulo, filas):
    h = f'<div class="dev"><div class="devcab"><b>Desarrollo</b><span>{E(titulo)}</span></div><div class="filas">'
    for n, pts, c in filas:
        h += f'<div class="fila"><div class="n">{n}</div><div class="pt">{pts}</div><div class="c">{c}</div></div>'
    return h + '</div></div>'


def examen(x):
    bloques = [pregunta(i, q) for i, q in enumerate(x['datos'], 1)]
    filas = []
    for i, q in enumerate(x['datos'], 1):
        if q.tipo == 'abierta':
            filas.append((i, q.pts, q.ex))
            continue
        if q.tipo != 'script': continue
        codigo = open(os.path.join(SOL, q.script), encoding='utf-8').read()
        orden, salida = ejecutar(q.script, q.entrada)
        salida = re.sub('\x01(.*?)\x02', lambda m: f'<span class="tec">{m.group(1) or "↵"}</span>', E(salida))
        filas.append((i, q.pts, f'<h3>{E(q.script)}</h3><pre class="cod">{E(codigo)}</pre>'
                                f'<h3>Ejemplo</h3>'
                                f'<div class="ent">En amarillo, lo que se escribe por teclado.</div>'
                                f'<pre class="cod salida">$ {E(orden)}\n{salida}</pre>'))
    pagina = (f'<div class="av">{MIGA.format(x.get("curso", "2024-K-SOP-207"), x["miga"], E(x["h1"]))}<h1>{E(x["h1"])}</h1><div class="fecha">{x["fecha"]}</div>' + ''.join(bloques) + '</div>')
    if filas:
        pagina += desarrollo(x['h1'].capitalize() if x['h1'].isupper() else x['h1'], filas)
    return pagina


def guardar(cuerpo, destino, titulo, chromium, tmp):
    import pymupdf
    crudo = os.path.join(tmp, 'crudo.pdf')
    SP.a_pdf_largo(cuerpo, crudo, chromium, CSS_AV + CSS)
    d = pymupdf.open(crudo)
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    d.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(d), 'página(s),', round(d[0].rect.height / 72 * 2.54), 'cm de alto')


def main():
    pedidos = set(sys.argv[1:])
    chromium = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for x in X.EXAMENES:
            if pedidos and x['clave'] not in pedidos: continue
            for q in x['datos']:
                if q.tipo in ('una', 'varias'):
                    assert sum(o.startswith('✓') for o in q.ops) >= 1, q.en[:60]
                    assert q.tipo == 'varias' or sum(o.startswith('✓') for o in q.ops) == 1, q.en[:60]
            guardar(examen(x), os.path.join(MAT, x['parte'], 'parciales', x['archivo']), x['titulo'], chromium, tmp)


if __name__ == '__main__':
    main()
