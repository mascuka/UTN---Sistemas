# Sintaxis y Semántica de los Lenguajes (13): arma el material de material/sintaxis-y-semantica-de-los-lenguajes/
# a partir de los ZIP que pasó el dueño (descomprimidos en ORIGEN/ssl_1p, ORIGEN/ssl_2p y ORIGEN/ssl_otro).
#  - Copia o junta los PDF elegidos (por ejemplo, cada guía con sus soluciones) y les borra los metadatos.
#  - Tapa los nombres de las docentes en las guías (por la huella de cada renglón) y los del grupo en la tapa del TPI.
#  - Arma el cuadro comparativo de las máquinas (cuadro-de-maquinas.pdf) con Chromium.
# Uso, desde la raíz:  python3 herramientas/quiz/ssl_material.py --origen CARPETA [--fuente CARPETA_OPEN_SANS]
# Después: python3 herramientas/miniaturas.py
import argparse, glob, hashlib, os, shutil, subprocess, tempfile
import pymupdf

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(RAIZ, 'material', 'sintaxis-y-semantica-de-los-lenguajes')
CHROMIUM = next((c for c in (os.environ.get('CHROMIUM'), '/opt/pw-browsers/chromium', shutil.which('chromium')) if c and os.path.exists(c)), None)

P1 = 'ssl_1p/1°Parcial-(*)/'
U1, U2, U3, U4 = (P1 + d + '/' for d in ('U1 - Compiladores e Intérpretes', 'U2 - Gramáticas y Lenguajes Formales',
                                         'U3 - Máquinas Secuenciales y Autómatas Finitos Deterministas', 'U4 - Autómatas Finitos No Deterministas'))
P2 = 'ssl_2p/2°Parcial-(*)/'
U5, U6, U7 = (P2 + d + '/' for d in ('U5 - Autómatas con Pila', 'U6 - Autómata Linealmente Acotado y Máquina de Turing', 'U7 - Semántica de Lenguajes'))

# destino: [(origen, páginas o None)]
ARCHIVOS = {
    'p1/teorico/resumen-1er-parcial.pdf': [(P1 + 'SSL-Parcial1 - Resumen Extendido.pdf', None)],
    'p1/teorico/u1-filminas-resumen.pdf': [(U1 + 'TEORICO-U1-SSL- FILMINA RESUMEN.pdf', None)],
    'p1/teorico/u2-filminas-resumen.pdf': [(U2 + 'TEORICO-U2-Parte 3-SSL-FILMINA RESUMEN.pdf', None)],
    'p1/teorico/u3-filminas-resumen.pdf': [(U3 + 'TEORICO-U3-Parte 3-SSL-RESUMEN FILMINA.pdf', None)],
    'p1/teorico/u4-filminas-afnd.pdf': [(U4 + 'TEORICO-U4-SSL-AFND - Filminas.pdf', None)],
    'p1/practico/u2-cadenas-y-lenguajes.pdf': [(U2 + 'PRACTICO-U2-01-Ejercicios-SSL-Cadenas y lenguajes.pdf', None), (U2 + 'PRACTICO-U2-02-Soluciones-SSL-Cadenas y lenguajes.pdf', None)],
    'p1/practico/u2-derivaciones-y-tipos.pdf': [(U2 + 'PRACTICO-U2-03-Ejercicios-SSL-Derivaciones y tipos de gramáticas.pdf', None), (U2 + 'PRACTICO-U2-04-Soluciones-SSL-Derivaciones y tipos de gramáticas.pdf', None)],
    'p1/practico/u2-gramatica-limpia.pdf': [(U2 + 'PRACTICO-U2-05-Ejercicios-SSL-Gramática limpia.pdf', None), (U2 + 'PRACTICO-U2-06-Soluciones-SSL-Gramática limpia.pdf', None)],
    'p1/practico/u2-formas-normales.pdf': [(U2 + 'PRACTICO-U2-07-Ejercicios-SSL-Formas normales.pdf', None), (U2 + 'PRACTICO-U2-08-Soluciones-SSL-Formas normales.pdf', None),
                                           (U2 + 'PRACTICO-U2-09-FNGreibach.pdf', None)],
    'p1/practico/u3-afd.pdf': [(U3 + 'PRACTICO-U3-01 - SSL-AFD-Autómatas Finitos Deterministas.pdf', None)],
    'p1/practico/u3-minimizacion.pdf': [(U3 + 'PRACTICO-U3-02 - SSL-AF-Minimizacion de Autómatas Finitos.pdf', None)],
    'p1/practico/u4-afnd.pdf': [(U4 + 'PRACTICO-U4-01 - SSL-AUTÓMATAS FINITOS NO DETERMINISTAS CON Y SIN LAMBDA Archivo.pdf', None)],
    'p1/practico/u4-thompson.pdf': [(U4 + 'SSL_U5_Thompson.pdf', None)],
    'p1/parciales/simulacro-1er-parcial-2024.pdf': [(P1 + 'Simulacro Parcial 1 - Intensivo .docx.pdf', [0, 1])],
    'p2/teorico/resumen-2do-parcial.pdf': [(P2 + 'SSL-P2 - AP, ALA, MT.pdf', None), (P2 + 'SSL-P2 - Complejidad.pdf', None), (P2 + 'SSL-P2 - Sintaxis y Semántica de Lenguajes.pdf', None)],
    'p2/teorico/u5-filminas.pdf': [(U5 + 'TEORICO-U5-02 - SSL-AUTÓMATAS CON PILA - FILMINAS.pdf', None)],
    'p2/teorico/u6-filminas-ala-mt.pdf': [(U6 + 'TEORICO-U6-02 - SSL-Autómata Linealmente Acotado y Máquina de Turing - Filminas.pdf', None)],
    'p2/teorico/u6-filminas-complejidad.pdf': [(U6 + 'TEORICO-U6-03 - SSL-Autómata Linealmente Acotado y Máquina de Turing - Filminas.pdf', None)],
    'p2/teorico/u7-filminas.pdf': [(U7 + 'TEORICO-U7-01 - SSL-Semántica de Lenguajes - Filminas.pdf', None)],
    'p2/practico/u5-automatas-con-pila.pdf': [(U5 + 'PRACTICO-U5-01 - SSL-AUTÓMATAS CON PILA.pdf', None)],
    'p2/practico/u5-analizadores-sintacticos.pdf': [(U5 + 'PRACTICO-U5-02 - SSL-AUTÓMATAS CON PILA.pdf', None)],
    'p2/practico/u6-ala.pdf': [(U6 + 'PRACTICO-U6-01 - SSL-Autómata Linealmente Acotado y Máquina de Turing.pdf', None)],
    'p2/practico/u6-maquina-de-turing.pdf': [(U6 + 'PRACTICO-U6-02 - SSL-MÁQUINA DE TURING-PRÁCTICO.pdf', None)],
    'p2/practico/u6-complejidad.pdf': [(U6 + 'PRACTICO-U6-03 - SSL-Complejidad_MT.pdf', None), (U6 + 'PRACTICO-U6-04 - SSL-ComplejidadEjerciciosResueltos.pdf', None)],
    'tp/tpi-2024-afnd-jflap-resuelto.pdf': [('ssl_otro/JFLAP/TPI - (*)/SSL TPI 2024 - Grupo4 - v2.pdf', None)],
    'final/resumen-de-toda-la-materia.pdf': [('ssl_otro/SSL - Resumen.pdf', None)],
}

# Renglones que se tapan (los nombres de las docentes en las guías y el del autor del resumen). Para no dejar los
# nombres escritos en el repo, se guarda solo la huella de cada renglón: sha256 del texto en minúsculas y con los
# espacios juntos (los primeros 20 caracteres). Si aparece otro, se agrega su huella.
HUELLAS = {'af6f10dfbece2e1dcb58', 'c564f47828f9fd24cfec', '82cf327a5a06fd7ebe49', 'dcc6bfdf6f21cf5ab2cc', '6e071de07877fef5e3a1',
           'b89ebdf02fc1cb1a6e81', '40c9eb8470f298cd2805', '76fee05e66a977864fdf', '9e800f6c3818e46e4d66'}

def huella(t):
    return hashlib.sha256(' '.join(t.split()).lower().encode()).hexdigest()[:20]

def tapar(d):
    for pg in d:
        hay = False
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for sp in l['spans']:
                    if sp['text'].strip() and huella(sp['text']) in HUELLAS:
                        pg.add_redact_annot(pymupdf.Rect(sp['bbox']), fill=(1, 1, 1)); hay = True
        if hay: pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)

def tapa_tpi(d):
    # Tapa del TPI: se borran el curso, los profesores y la lista de integrantes (con legajos)
    # (todo lo que hay entre «CURSO» y «CICLO LECTIVO»)
    pg = d[0]
    desde = min(r.y0 for r in pg.search_for('CURSO'))
    hasta = min(r.y0 for r in pg.search_for('CICLO LECTIVO'))
    pg.add_redact_annot(pymupdf.Rect(0, desde - 2, pg.rect.x1, hasta - 4), fill=(1, 1, 1))
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)

def limpiar(d, titulo):
    d.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    d.del_xml_metadata()
    for pg in d:
        try: pg.clean_contents()
        except Exception: pass
def ruta(origen, f):
    """algunas carpetas del ZIP llevan la nota en el nombre: acá van con «*» en su lugar y se buscan así"""
    m = glob.glob(os.path.join(glob.escape(origen), *[p if '*' in p else glob.escape(p) for p in f.split('/')]))
    assert len(m) == 1, f
    return m[0]


def armar(origen):
    for dest, partes in ARCHIVOS.items():
        out = pymupdf.open()
        for f, pags in partes:
            src = pymupdf.open(ruta(origen, f))
            if pags is None: out.insert_pdf(src)
            else:
                for p in pags: out.insert_pdf(src, from_page=p, to_page=p)
        tapar(out)
        if dest.startswith('tp/'): tapa_tpi(out)
        limpiar(out, os.path.splitext(os.path.basename(dest))[0].replace('-', ' ').capitalize())
        ruta = os.path.join(DEST, dest)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        out.save(ruta, garbage=4, deflate=True)
        print(f'{dest}: {len(out)} págs., {os.path.getsize(ruta) // 1024} KB')

FILAS = [
    ('Mealy (ME)', '—', '—', 'ME = (Σ<sub>E</sub>, Σ<sub>S</sub>, Q, f, g)', 'f : Q × Σ<sub>E</sub> → Q<br>g : Q × Σ<sub>E</sub> → Σ<sub>S</sub>', 'Traduce: la salida depende del estado y de la entrada. No tiene estado inicial ni de aceptación.'),
    ('Moore (MO)', '—', '—', 'MO = (Σ<sub>E</sub>, Σ<sub>S</sub>, Q, f, g)', 'f : Q × Σ<sub>E</sub> → Q<br>g : Q → Σ<sub>S</sub>', 'Traduce: la salida depende solo del estado.'),
    ('AFD', 'Tipo 3 · regulares', 'A := aB | a<br>(o A := Ba | a), S := λ', 'AFD = (Σ<sub>E</sub>, Q, q<sub>0</sub>, A, f)', 'f : Q × Σ<sub>E</sub> → Q', 'K<sub>0</sub> = (q<sub>0</sub>, α) · K<sub>f</sub> = (q, λ)<br>L = {α / (q<sub>0</sub>, α) ├* (q<sub>A</sub>, λ), q<sub>A</sub> ∈ A}'),
    ('AFND', 'Tipo 3 · regulares', 'ídem', 'AFND = (Σ<sub>E</sub>, Q, q<sub>0</sub>, A, f)', 'f : Q × Σ<sub>E</sub> → P(Q)', 'Igual que el AFD, con conjuntos de estados: K<sub>t</sub> = ({q}, β). Siempre tiene un AFD equivalente.'),
    ('AFND-λ', 'Tipo 3 · regulares', 'ídem', 'AFND-λ = (Σ<sub>E</sub>, Q, q<sub>0</sub>, A, f)', 'f : Q × (Σ<sub>E</sub> ∪ {λ}) → P(Q)', 'Se mueve sin leer. Para pasarlo a AFD: T (transiciones λ) y T* (su cierre).'),
    ('AFDB', 'Tipo 3 · regulares', 'ídem', 'AFDB = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, A, f)<br>Γ = Σ<sub>E</sub> ∪ {├, ┤}', 'f : Q × Γ → Q × {I, D, N}', 'K<sub>0</sub> = (q<sub>0</sub>, ├α┤, 0). Acepta en q<sub>A</sub> con el cabezal en |α| + 1. No escribe y puede quedar en un ciclo.'),
    ('APD', 'Tipo 2 · independientes del contexto', 'A := α', 'APD = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, #, A, f)', 'f : Q × (Σ<sub>E</sub> ∪ {λ}) × Γ → Q × Γ*', 'K<sub>0</sub> = (q<sub>0</sub>, α, #) · K<sub>t</sub> = (q, β, δ). Acepta por estado final, por pila vacía o por los dos.'),
    ('APND', 'Tipo 2 · independientes del contexto', 'A := α', 'APND = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, #, A, f)', 'f : Q × (Σ<sub>E</sub> ∪ {λ}) × Γ → P(Q × Γ*)', 'Más poder que el APD (palíndromos). Los analizadores sintácticos (ASD y ASA) son APND.'),
    ('ALA', 'Tipo 1 · dependientes del contexto', 'αAβ := αγβ, γ ≠ λ<br>(S := λ)', 'ALA = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, A, f)', 'f : Q × Γ → Q × Γ × {I, D, N}', 'K<sub>0</sub> = (q<sub>0</sub>, ├α┤, 1) · K<sub>t</sub> = (q, ├β┤, k). Escribe en su cinta acotada; acepta en q<sub>A</sub> con el cabezal en n + 1.'),
    ('MT', 'Tipo 0 · estructurados por frases', 'α := β, α ≠ λ', 'MT = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, A, f, ƀ)', 'f : Q × Γ → Q × Γ × {I, D, N}', 'K<sub>0</sub> = (q<sub>0</sub>, α, 1) · K<sub>t</sub> = (q, β, k). Cinta ilimitada; acepta si se detiene en un estado de aceptación.'),
    ('MTND', 'Tipo 0 · estructurados por frases', 'α := β, α ≠ λ', 'MTND = (Σ<sub>E</sub>, Γ, Q, q<sub>0</sub>, A, f, ƀ)', 'f : Q × Γ → P(Q × Γ × {I, D, N})', 'Reconoce lo mismo que la MT determinista.'),
]

def cuadro(fuente):
    css_f = ''
    if fuente:
        for peso in (400, 600, 700):
            css_f += "@font-face { font-family: 'Open Sans'; font-weight: %d; src: url('file://%s/open-sans-latin-%d-normal.woff2'); }\n" % (peso, os.path.abspath(fuente), peso)
    filas = ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in FILAS)
    html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css_f}
@page {{ size: A4 landscape; margin: 11mm 12mm; }}
body {{ font-family: 'Open Sans', 'DejaVu Sans', sans-serif; font-size: 8.6pt; color: #1d2125; margin: 0; }}
h1 {{ font-size: 15pt; margin: 0 0 1pt; font-weight: 600; }} .sup {{ color: #6a737b; font-size: 8.5pt; margin-bottom: 6pt; }}
table {{ width: 100%; border-collapse: collapse; }} th, td {{ border: 1px solid #b9c7cf; padding: 3.4pt 6pt; vertical-align: top; text-align: left; line-height: 1.35; }}
thead th {{ background: #0f6cbf; color: #fff; font-weight: 600; }} tbody th {{ background: #eef6f9; white-space: nowrap; font-weight: 700; }}
tbody tr:nth-child(2n) td {{ background: #fafcfd; }} .pie {{ margin-top: 6pt; color: #4a5560; font-size: 8pt; }}
</style></head><body><div class="sup">Sintaxis y Semántica de los Lenguajes · para tener a mano</div><h1>Cuadro de las máquinas abstractas</h1>
<table><thead><tr><th>Máquina</th><th>Chomsky</th><th>Producciones</th><th>Definición formal</th><th>Función de transición</th><th>Configuraciones y aceptación</th></tr></thead><tbody>{filas}</tbody></table>
<p class="pie">Jerarquía: regulares ⊂ independientes del contexto ⊂ dependientes del contexto ⊂ estructurados por frases (AF ⊂ AP ⊂ ALA ⊂ MT). Σ<sub>E</sub>: alfabeto de entrada · Γ: alfabeto de cinta o de pila · # : fondo de pila · ƀ : blanco · I, D, N: izquierda, derecha, no se mueve · ├* : uno o más movimientos.</p>
</body></html>"""
    with tempfile.TemporaryDirectory() as tmp:
        h, crudo = os.path.join(tmp, 'c.html'), os.path.join(tmp, 'c.pdf')
        open(h, 'w').write(html)
        subprocess.run([CHROMIUM, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={crudo}', 'file://' + h], check=True, capture_output=True)
        d = pymupdf.open(crudo)
        limpiar(d, 'Cuadro de las máquinas abstractas')
        ruta = os.path.join(DEST, 'p1', 'teorico', 'cuadro-de-maquinas.pdf')
        d.save(ruta, garbage=4, deflate=True)
        print('p1/teorico/cuadro-de-maquinas.pdf:', len(d), 'pág.')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--origen', required=True)
    ap.add_argument('--fuente')
    a = ap.parse_args()
    armar(a.origen)
    cuadro(a.fuente)
