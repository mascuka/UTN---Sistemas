# Arma los PDF de los cuestionarios de Backend con el estilo de la revisión del campus:
# cabecera gris (pregunta, estado, puntaje), la pregunta en el recuadro azul con la tilde verde o la cruz roja,
# y abajo el recuadro beige con la respuesta correcta, el porqué y la corrección si estaba mal.
#
# Los datos están en preguntas.json (una entrada por cuestionario, con sus preguntas ya resueltas).
# Uso: python3 herramientas/cuestionarios-back/generar.py [--fuente CARPETA] [--solo 01,05] [--datos OTRO.json]
#   --fuente: carpeta con open-sans-latin-{400,600,700}-normal.woff2 (de @fontsource/open-sans). Sin eso usa DejaVu Sans.
#   --datos: los cuestionarios de otra materia (por ejemplo herramientas/cuestionarios-dao/preguntas.json). Arriba del JSON
#            van "materia", "destino" (la carpeta de los PDF, desde la raíz) y, si se quiere, "codigoEnLinea": true
#            para que lo que está entre `acentos graves` salga como código. Con "html": true los textos ya vienen
#            en HTML (exponentes, tablas, <img src="quiz/...">) y no se escapan (así salen los de SSL, que arma
#            herramientas/quiz/ssl.py). Cada cuestionario puede traer "intentos": [{n, fecha, nota}] y cada pregunta
#            su "intento": primero va el intento 1 entero y después, de cada intento, solo las preguntas nuevas.
#            Una pregunta puede tener "img" (y "img2"), y en vez de opciones, "filas": [{t, r, ok}] para las de
#            emparejar o completar (t: el texto, r: lo que se respondió, ok: lo correcto).
# Necesita Chromium (el de Playwright) y pymupdf. Escribe en material/backend-de-aplicaciones/cuestionarios/ (o en "destino").
import argparse, html, json, os, re, shutil, subprocess, tempfile
import pymupdf

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DESTINO = os.path.join(RAIZ, 'material', 'backend-de-aplicaciones', 'cuestionarios')
CHROMIUM = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium'), shutil.which('chromium-browser')) if c and os.path.exists(c)), None)
LETRAS = 'abcdefghij'

TILDE = '<svg class="ic ok" viewBox="0 0 16 16"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CRUZ = '<svg class="ic mal" viewBox="0 0 16 16"><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
FALTA = '<span class="falta">' + TILDE + 'faltaba</span>'

CSS = """
@page { size: A4; margin: 14mm 15mm 14mm 15mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 10pt; color: #1d2125; margin: 0; line-height: 1.4; }
h1 { font-size: 19pt; font-weight: 600; margin: 0 0 2pt; color: #1d2125; }
.sup { color: #6a737b; font-size: 9.5pt; margin-bottom: 8pt; }
table.res { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 9.6pt; }
table.res th { text-align: right; width: 30%; padding: 3pt 8pt; font-weight: 600; border-top: 1px solid #dee2e6; vertical-align: top; }
table.res td { padding: 3pt 8pt; border-top: 1px solid #dee2e6; }
table.res tr:last-child th, table.res tr:last-child td { border-bottom: 1px solid #dee2e6; }
.leyenda .ic { width: 11pt; height: 11pt; vertical-align: -2pt; }
h2 { font-size: 12.5pt; font-weight: 600; margin: 14pt 0 6pt; padding-bottom: 3pt; border-bottom: 2px solid #0f6cbf; color: #0f6cbf; break-after: avoid; }
.q { break-inside: avoid; margin-bottom: 10pt; }
.info { background: #dee2e6; border: 1px solid #ced4da; border-radius: 3pt; padding: 5pt 9pt; font-size: 8.4pt; color: #343a40; display: flex; justify-content: space-between; align-items: flex-start; }
.info .num { font-size: 8.4pt; }
.info .num b { font-size: 13pt; font-weight: 700; color: #1d2125; margin-left: 2pt; }
.info .est { margin-top: 1pt; }
.chip { font-size: 7.8pt; border-radius: 8pt; padding: 1pt 7pt; font-weight: 600; white-space: nowrap; }
.chip.tuyo { background: #0f6cbf; color: #fff; }
.chip.otro { background: #fff; color: #495057; border: 1px solid #adb5bd; }
.form { background: #def2f8; border: 1px solid #b8e0ee; border-radius: 3pt; padding: 7pt 11pt; margin-top: 5pt; color: #12404f; }
.en { margin-bottom: 5pt; }
pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.4pt; line-height: 1.4; background: #f4fafc; border: 1px solid #c9e6f0; border-radius: 3pt; padding: 5pt 8pt; margin: 4pt 0 6pt; white-space: pre-wrap; color: #1d2125; }
.sel { margin: 4pt 0 2pt; }
.op { display: flex; align-items: flex-start; gap: 6pt; padding: 1.6pt 0; }
.marca { flex: none; width: 10pt; height: 10pt; margin-top: 2.4pt; border: 1px solid #8f959e; background: #fff; position: relative; }
.marca.radio { border-radius: 50%; }
.marca.caja { border-radius: 2pt; }
.marca.si.radio::after { content: ''; position: absolute; left: 2.2pt; top: 2.2pt; width: 4.4pt; height: 4.4pt; border-radius: 50%; background: #6a737b; }
.marca.si.caja { background: #8f959e; border-color: #8f959e; }
.marca.si.caja::after { content: ''; position: absolute; left: 3.2pt; top: 0.6pt; width: 2.6pt; height: 5.6pt; border: solid #fff; border-width: 0 1.5pt 1.5pt 0; transform: rotate(45deg); }
.letra { flex: none; width: 13pt; }
.txt { flex: 1; }
.ic { width: 12pt; height: 12pt; vertical-align: -2.5pt; margin-left: 3pt; }
.ic.ok { color: #357a32; }
.ic.mal { color: #ca3120; }
.falta { color: #357a32; font-size: 8pt; font-weight: 600; white-space: nowrap; }
.falta .ic { width: 10pt; height: 10pt; vertical-align: -1.5pt; margin-right: 1pt; }
.out { background: #fcefdc; border: 1px solid #fbe3c0; border-radius: 3pt; padding: 6pt 11pt; margin-top: 5pt; color: #7d4a00; font-size: 9.5pt; }
.out p { margin: 0 0 3pt; }
.out p:last-child { margin-bottom: 0; }
.out .rc { color: #7d4a00; }
.out .pq { color: #4a3b26; }
.out .corr { color: #a52714; }
.out .ojo { color: #5b4a00; }
.out b { font-weight: 600; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.8pt; }
img.fig { display: block; max-width: 100%; max-height: 62mm; margin: 4pt 0; border: 1px solid #c9e6f0; background: #fff; }
.txt img { display: block; max-width: 100%; max-height: 40mm; margin: 2pt 0; }
table.t { border-collapse: collapse; margin: 4pt 0; background: #fff; }
table.t th, table.t td { border: 1px solid #9fc3d1; padding: 1.4pt 7pt; text-align: center; font-size: 9pt; font-weight: 400; }
table.t tr:first-child th, table.t tr:first-child td { background: #eef6f9; font-weight: 600; }
.filas { margin-top: 3pt; }
.fila { display: flex; align-items: flex-start; gap: 8pt; padding: 2pt 0; }
.fila .ft { flex: 1.25; }
.fila .rta { flex: 1; border: 1px solid #8f959e; border-radius: 3pt; background: #fff; padding: 1pt 6pt; color: #343a40; }
.fila .ic { flex: none; margin-top: 2pt; }
.out ul { margin: 2pt 0 3pt 14pt; padding: 0; }
"""

# Con figuras y tablas las preguntas son largas: pueden seguir en la hoja siguiente, pero sin cortar
# una opción, una fila, una figura o una tabla (si no, quedan medias hojas en blanco).
CSS_HTML = """
.q { break-inside: auto; }
.info { break-after: avoid; }
.op, .fila, img.fig, table.t, .out, .en { break-inside: avoid; }
"""

def fuentes(carpeta):
    if not carpeta: return ''
    css = ''
    for peso in (400, 600, 700):
        f = os.path.join(carpeta, f'open-sans-latin-{peso}-normal.woff2')
        if os.path.exists(f):
            css += "@font-face { font-family: 'Open Sans'; font-weight: %d; src: url('file://%s') format('woff2'); }\n" % (peso, f)
    return css

def e(t): return html.escape(t, quote=False)

EN_LINEA = False   # "codigoEnLinea" del JSON: `así` sale como código
HTML = False       # "html" del JSON: los textos ya son HTML

def tx(t):
    if HTML: return t.replace('src="quiz/', f'src="file://{RAIZ}/quiz/')
    t = e(t)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', t) if EN_LINEA else t

def coma(x): return f'{x:.2f}'.replace('.', ',')

def opcion(p, i, t):
    marcada, correcta = i in p['marcadas'], i in p['ok']
    tipo = 'caja' if p['varias'] else 'radio'
    icono = ''
    if marcada: icono = TILDE if correcta else CRUZ
    elif correcta and p['estado'] != 'Correcta': icono = ' ' + FALTA
    letra = '' if p['vf'] else f'<span class="letra">{LETRAS[i]}.</span>'
    return f'<div class="op"><span class="marca {tipo}{" si" if marcada else ""}"></span>{letra}<span class="txt">{tx(t)}{icono}</span></div>'

def correcta(p):
    ok = p['ok']
    if p['vf']: return f"La respuesta correcta es «{tx(p['op'][ok[0]])}»."
    # Si la opción es una figura o una tabla, alcanza con la letra
    partes = [LETRAS[i] if re.search(r'<(img|table)', p['op'][i]) else f"{LETRAS[i]}. {tx(p['op'][i].rstrip('.'))}" for i in ok]
    if len(ok) == 1: return 'La respuesta correcta es: <b>' + partes[0] + '</b>'
    return 'Las respuestas correctas son: <b>' + '</b> · <b>'.join(partes) + '</b>'

def filas(p):
    h = ''
    for f in p['filas']:
        bien = f['r'] == f['ok']
        h += (f'<div class="fila"><span class="ft">{tx(f["t"])}</span><span class="rta">{tx(f["r"])}</span>'
              f'{TILDE if bien else CRUZ}</div>')
    return f'<div class="filas">{h}</div>'

def correcta_filas(p):
    mal = [f for f in p['filas'] if f['r'] != f['ok']]
    if not mal: return 'Todo bien respondido.'
    return 'Lo correcto:<ul>' + ''.join(f'<li>{tx(f["t"]) + " → " if f["t"] else ""}<b>{tx(f["ok"])}</b></li>' for f in mal) + '</ul>'

def pregunta(p, n, anio_intento):
    tuyo = p['origen'] == str(anio_intento)
    if p.get('chip'): chip = f'<span class="chip tuyo">{e(p["chip"])}</span>'
    elif p.get('intento'): chip = f'<span class="chip tuyo">Intento {p["intento"]}</span>'
    else: chip = f'<span class="chip tuyo">Tu {"otro " if p.get("otro") else ""}intento {p["origen"]}</span>' if tuyo else f'<span class="chip otro">Cuestionario {p["origen"]}</span>'
    puntua = f'<div>Puntúa {coma(p["puntos"][0])} sobre {coma(p["puntos"][1])}</div>' if p.get('puntos') else ''
    info = (f'<div class="info"><div><div class="num">Pregunta<b>{n}</b></div><div class="est">{p["estado"]}</div>'
            f'{puntua}</div>{chip}</div>')
    cuerpo = f'<div class="en">{tx(p["en"])}</div>'
    for k in ('img', 'img2'):
        if p.get(k): cuerpo += f'<img class="fig" src="file://{RAIZ}/{p[k]}">'
    if p.get('codigo'): cuerpo += '<pre>' + e('\n'.join(p['codigo'])) + '</pre>'
    if p.get('filas'):
        cuerpo += filas(p)
        out = f'<p class="rc">{correcta_filas(p)}</p>' + (f'<p class="pq"><b>Por qué:</b> {tx(p["ex"])}</p>' if p.get('ex') else '')
    else:
        cuerpo += '<div class="sel">' + ('Seleccione una o más de una:' if p['varias'] else 'Seleccione una:') + '</div>'
        cuerpo += ''.join(opcion(p, i, t) for i, t in enumerate(p['op']))
        out = f'<p class="rc">{correcta(p)}</p>' + (f'<p class="pq"><b>Por qué:</b> {tx(p["ex"])}</p>' if p.get('ex') else '')
    if p.get('corr'): out += f'<p class="corr"><b>Corrección:</b> {tx(p["corr"])}</p>'
    if p.get('ojo'): out += f'<p class="ojo"><b>Ojo:</b> {tx(p["ojo"])}</p>'
    return f'<div class="q">{info}<div class="form">{cuerpo}</div><div class="out">{out}</div></div>'

def documento(c, css_fuentes, materia='Backend de Aplicaciones'):
    ps = c['preguntas']
    anio = c['intento']['anio'] if c.get('intento') else None
    # Primero tu intento; después, del otro intento (c['otro'], las preguntas con "otro"), solo las que no estaban
    grupos, filas = [], [('Preguntas', f'{len(ps)}, sin repetir')]
    con_corr = lambda g: sum(1 for p in g if p['estado'] != 'Correcta')
    if c.get('secciones'):      # varios cuestionarios en un mismo PDF (AED): cada uno con su título
        for sec in c['secciones']:
            g = [p for p in ps if p.get('seccion') == sec['n']]
            grupos.append((sec['titulo'], g))
            filas.append((sec['corto'], f"{len(g)} preguntas" + (f" · {sec['nota']}" if sec.get('nota') else '') + f" · {con_corr(g)} con corrección"))
    elif c.get('intentos'):
        for it in c['intentos']:
            g = [p for p in ps if p.get('intento') == it['n']]
            if not g: continue
            corr = con_corr(g)
            if it['n'] == c['intentos'][0]['n']:
                grupos.append((f"Intento {it['n']} · {it['fecha']} · {it['nota']}", g))
                filas_t = f"{len(g)} preguntas · {it['nota']} · {corr} con corrección"
            else:
                grupos.append((f"Intento {it['n']} · {it['fecha']} · {it['nota']}: las que no estaban", g))
                ya = it['preguntas'] - len(g)
                filas_t = f"{it['nota']} · {len(g)} nuevas" + (f" (las otras {ya} ya están arriba)" if ya else '') + f" · {corr} con corrección"
            filas.append((f"Intento {it['n']} · {it['fecha']}", filas_t))
    elif anio:
        mias = [p for p in ps if p['origen'] == str(anio) and not p.get('otro')]
        otras = [p for p in ps if p['origen'] == str(anio) and p.get('otro')]
        grupos.append((f'Tu intento {anio}', mias))
        nota = c['intento'].get('nota') or (f'las {len(mias)} bien' if not con_corr(mias) else f'{len(mias) - con_corr(mias)} bien')
        filas.append((f'Tu intento {anio}', f"{len(mias)} preguntas · {nota} · {con_corr(mias)} con corrección"))
        if otras:
            grupos.append((f'Tu otro intento {anio}: las que no estaban', otras))
            ya = c['otro']['preguntas'] - len(otras)
            n_nuevas = '1 pregunta nueva' if len(otras) == 1 else f'{len(otras)} preguntas nuevas'
            nuevas = f"{n_nuevas} (las otras {ya} ya están arriba)" if ya else f"{len(otras)} preguntas, todas nuevas"
            filas.append((f'Tu otro intento {anio}', f"{c['otro']['nota']} · {nuevas} · {con_corr(otras)} con corrección"))
    for o in ([] if c.get('secciones') else sorted({p['origen'] for p in ps if p['origen'] != str(anio)})):
        g = [p for p in ps if p['origen'] == o]
        grupos.append((f'Preguntas del cuestionario {o}', g))
        filas.append((f'Sumadas de {o}', f'{len(g)} preguntas'))
    filas.append(('Cómo leerlo', f'<span class="leyenda">{TILDE} bien marcada · {CRUZ} mal marcada · <span class="falta">{TILDE}faltaba</span> la que había que marcar</span>'))
    tabla = ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in filas)
    cuerpo, n = '', 0
    for titulo, g in grupos:
        cuerpo += f'<h2>{e(titulo)}</h2>'
        for p in g:
            n += 1
            cuerpo += pregunta(p, n, anio)
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Cuestionario {c["n"]} · {e(c["titulo"])}</title>'
            f'<style>{css_fuentes}{CSS}{CSS_HTML if HTML else ""}</style></head><body>'
            f'<div class="sup">{e(materia)}{" · " + e(c["unidad"]) if c.get("unidad") else ""} · Cuestionario {c["n"]}</div><h1>{e(c["titulo"])}</h1>'
            f'<table class="res">{tabla}</table>{cuerpo}</body></html>')

def imprimir(html_path, pdf_path):
    subprocess.run([CHROMIUM, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--disable-background-networking', '--disable-component-update', '--no-first-run',
                    f'--print-to-pdf={pdf_path}', 'file://' + html_path], check=True, capture_output=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fuente')
    ap.add_argument('--solo')
    ap.add_argument('--html', help='dejar también el HTML en esta carpeta, para revisarlo')
    ap.add_argument('--salida', help='carpeta donde quedan los PDF (si no, la del JSON o la de Backend)')
    ap.add_argument('--datos', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preguntas.json'))
    a = ap.parse_args()
    if not CHROMIUM: raise SystemExit('No encuentro Chromium (poné su ruta en la variable CHROMIUM).')
    global EN_LINEA, HTML
    datos = json.load(open(a.datos))
    EN_LINEA = bool(datos.get('codigoEnLinea'))
    HTML = bool(datos.get('html'))
    materia = datos.get('materia', 'Backend de Aplicaciones')
    a.salida = a.salida or (os.path.join(RAIZ, datos['destino']) if datos.get('destino') else DESTINO)
    os.makedirs(a.salida, exist_ok=True)
    solo = set(a.solo.split(',')) if a.solo else None
    css_f = fuentes(os.path.abspath(a.fuente) if a.fuente else None)
    with tempfile.TemporaryDirectory() as tmp:
        for c in datos['cuestionarios']:
            if solo and c['n'] not in solo: continue
            h = os.path.join(tmp, c['n'] + '.html')
            open(h, 'w').write(documento(c, css_f, materia))
            if a.html: shutil.copy(h, os.path.join(a.html, c['n'] + '.html'))
            crudo = os.path.join(tmp, c['n'] + '.pdf')
            imprimir(h, crudo)
            d = pymupdf.open(crudo)
            d.set_metadata({'title': f"Cuestionario {c['n']} · {c['titulo']}", 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
            d.del_xml_metadata()
            salida = os.path.join(a.salida, c['archivo'])
            d.save(salida, garbage=4, deflate=True)
            print(c['archivo'], len(d), 'páginas,', len(c['preguntas']), 'preguntas')

if __name__ == '__main__':
    main()
