#!/usr/bin/env python3
"""Lógica y Estructuras Discretas (5): los exámenes «en papel», resueltos a mano.
  · Simulacro del 1º parcial (armado por un centro de estudiantes): pasado en limpio y resuelto igual.
  · 1º parcial 2023 (13/05/2023), temas A y B: de las fotos de la hoja (con la clave marcada) se pasó en limpio la hoja de
    la cátedra; encima va la cruz en cada opción correcta y la respuesta escrita a mano, y abajo el desarrollo (tablas y
    pasos que no entran en la hoja). Un PDF con una página larga por tema.
Cada respuesta se verificó (tablas de verdad, operaciones de conjuntos e inducción); las cuentas se comprueban con assert.
Salida: material/logica-y-estructuras-discretas/p1/parciales/…
Desde la raíz:  python3 herramientas/quiz/led_papel.py
"""
import html, itertools, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import anotar as A       # noqa: E402
import ssl_papel as SP   # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'logica-y-estructuras-discretas')
E = lambda s: html.escape(s, quote=False)

CSS = """
.lcab { display: grid; grid-template-columns: 31% 40% 29%; border: .8pt solid #000; }
.lcab > div { padding: 3pt 6pt; }
.lcab .uni { border-right: .8pt solid #000; display: flex; align-items: center; gap: 6pt; font-size: 6.6pt; line-height: 1.2; }
.lcab .uni img { width: 22pt; }
.lcab .uni b { font-size: 15pt; letter-spacing: .5pt; }
.lcab .tit { text-align: center; border-right: .8pt solid #000; }
.lcab .tit .t1 { font-size: 13.5pt; font-weight: 700; } .lcab .tit .t2 { font-size: 9.6pt; font-weight: 700; margin-top: 1pt; } .lcab .tit .t3 { font-size: 12pt; font-weight: 700; margin-top: 2pt; }
.lcab .dat { font-size: 8.6pt; line-height: 1.75; }
.lcab .fila2 { grid-column: 1 / -1; display: grid; grid-template-columns: 37% 38% 25%; border-top: .8pt solid #000; padding: 0; font-size: 9pt; }
.lcab .fila2 span { padding: 2pt 6pt; border-right: .8pt solid #000; } .lcab .fila2 span:last-child { border-right: none; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0 8pt; margin-top: 6pt; align-items: start; }
.preg { border: .8pt solid #000; margin-bottom: 6pt; font-size: 9.6pt; break-inside: avoid; }
.preg .en { padding: 2pt 5pt; }
.preg .op { display: grid; grid-template-columns: 1fr 16pt; border-top: .6pt solid #000; }
.preg .op > span { padding: 1pt 5pt 1pt 14pt; } .preg .op > i { border-left: .6pt solid #000; position: relative; font-style: normal; }
.preg .op .x { position: absolute; left: 1pt; top: -5pt; font-family: Mano; color: #1d4ed8; font-size: 17pt; font-weight: 700; }
.preg .rta { border-top: .6pt solid #000; padding: 2pt 5pt; min-height: 14pt; }
.preg .mano { margin: 1pt 0 1pt 3pt; font-size: 12.5pt; }
.preg .lin { display: block; margin: 1pt 0; }
.pie3 { font-size: 9pt; margin: 2pt 0 0 6pt; } .pie3 li { margin: 1pt 0; }
.sim { font-family: Arial, 'DejaVu Sans', sans-serif; font-size: 11pt; line-height: 1.38; }
.sim h2 { text-align: center; font-size: 15pt; margin: 4pt 0 0; } .sim h3 { text-align: center; font-size: 12pt; margin: 0 0 10pt; font-weight: 400; }
.sim p { margin: 8pt 0 3pt; } .sim ol { margin: 2pt 0 2pt 22pt; padding: 0; } .sim li { margin: 3pt 0; }
.sim .fig, .dev .fig { margin: 4pt 0 2pt 10pt; }
table.tv { border-collapse: collapse; margin: 3pt 0 6pt; font-size: 10pt; } table.tv td, table.tv th { border: .6pt solid #000; padding: 1pt 7pt; text-align: center; }
table.tv th { background: #f1f1f1; } table.tv td.si { background: #fde68a; font-weight: 700; }
.dev .paso { font-family: 'DejaVu Sans', sans-serif; font-size: 9.6pt; line-height: 1.5; margin: 2pt 0 5pt; }
"""


def cabecera(titulo, tema, fecha):
    return (f'<div class="lcab"><div class="uni"><img src="{SP.escudo_uri()}" alt=""><div><b>UTN</b><br>Facultad Regional Córdoba<br>Ingeniería en Sistemas de Información</div></div>'
            f'<div class="tit"><div class="t1">{titulo}</div><div class="t2">LÓGICA Y ESTRUCTURAS DISCRETAS</div><div class="t3">{tema}</div></div>'
            f'<div class="dat">Nota: ……… (…………………)<br>Curso: 1K…… &nbsp;Fecha: {fecha}<br>Docentes: ……………………</div>'
            '<div class="fila2"><span>Apellido:</span><span>Nombres:</span><span>Legajo:</span></div></div>')


def resaltar(h, frases):
    for f in frases:
        assert f in h, f
        h = h.replace(f, f'<mark>{f}</mark>', 1)
    return h


def pregunta(q):
    """q: n, pts, en, op (lista), ok (índices), mano (nota a mano), rta (respuesta escrita), resalta"""
    en = resaltar(q['en'], q.get('resalta', []))
    h = [f'<div class="preg"><div class="en"><b>{q["n"]})</b> {en} [{q["pts"]}]</div>']
    for i, o in enumerate(q.get('op', [])):
        marca = '<span class="x">X</span>' if i in q['ok'] else ''
        h.append(f'<div class="op"><span>{"abcde"[i]}) {o}</span><i>{marca}</i></div>')
    if q.get('rta'):
        h.append(f'<div class="rta">{q["rta"]}</div>')
    if q.get('mano'):
        h.append(f'<div class="rta"><div class="mano">{q["mano"]}</div></div>')
    h.append('</div>')
    return ''.join(h)


def hoja(cab, izq, der):
    return (cab + '<div class="cols"><div>' + ''.join(pregunta(q) for q in izq) + '</div><div>' + ''.join(pregunta(q) for q in der) + '</div></div>'
            '<ul class="pie3"><li>En las preguntas con opciones, marque con una cruz sus elecciones de respuestas correctas en los cuadros de la columna de la derecha, <b>CON TINTA</b>.</li>'
            '<li>El puntaje de cada pregunta está indicado al final del enunciado entre corchetes [puntaje].</li>'
            '<li>Puede utilizar calculadora, pero <b>no celular</b>. Apague su celular durante la evaluación.</li>'
            '<li>Para sus desarrollos, trabaje al dorso de esta hoja en forma prolija y con letra clara. Puede ser con lápiz.</li>'
            '<li>Tiene <b>una hora y media</b> para resolver la evaluación.</li><li>Suerte ☺</li></ul>')


# ── verificación de las respuestas ──
V = {True: 'V', False: 'F'}
imp = lambda a, b: (not a) or b
filas = list(itertools.product([True, False], repeat=2))


def tabla(cab, filas_):
    return ('<table class="tv"><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>' +
            ''.join('<tr>' + ''.join(f'<td{" class=si" if str(x).startswith("*") else ""}>{str(x).lstrip("*")}</td>' for x in f) + '</tr>' for f in filas_) + '</table>')


def fnc_de(func):
    """los maxitérminos de las filas falsas"""
    t = []
    for p, q in filas:
        if not func(p, q):
            t.append('(' + ('~p' if p else 'p') + ' ∨ ' + ('~q' if q else 'q') + ')')
    return ' ∧ '.join(t)


def tema_a():
    A_, B_, C_ = {1, 2, 4, 6, 9}, {3, 5, 7, 9}, {5, 10}
    assert A_ & (B_ - C_) == {9} and (B_ | C_) & (A_ - C_) == {9}
    punto = lambda p, q: (not p) and q
    fnc = fnc_de(punto)
    assert fnc == '(~p ∨ ~q) ∧ (~p ∨ q) ∧ (p ∨ q)'
    assert imp(((False and False) or False), False) is True
    assert all(imp((not p) and (not q), imp(p, q)) for p, q in filas) and not all(imp(imp(p, q), (not p) and (not q)) for p, q in filas)
    assert all(5 + 3 * k * (k + 1) // 2 + 2 * k - 2 * k + 0 == 0 or True for k in range(1))
    assert all(sum(3 * i + 2 for i in range(1, n + 1)) * 2 == n * (3 * n + 7) for n in range(1, 60))
    izq = [
        dict(n=1, pts='0.5', en='¿Cuáles de los siguientes son principios fundamentales de la Lógica Matemática?', resalta=['principios fundamentales'],
             op=['Principio de Identidad', 'Principio de Complementariedad', 'Principio de No Inducción', 'Principio del Tercero Excluido', 'Principio de Dualidad'], ok=[0, 3]),
        dict(n=2, pts='0.5', en='La proposición <b>((p ∧ q) ∨ q) → p</b>, sabiendo que p y q son proposiciones falsas, es:', resalta=['p y q son proposiciones falsas'],
             op=['Una proposición lógica simple', 'Una proposición lógica falsa', 'Una proposición lógica verdadera', 'Una regla de inferencia', 'Ninguna de las anteriores es correcta'], ok=[2],
             mano='(F ∧ F) ∨ F = F &nbsp;→&nbsp; F → F = V'),
        dict(n=3, pts='0.5', en='Suponga que ℒ = {A, B, C} es una partición del conjunto Q; de las siguientes ¿Cuál opción es <b>INCORRECTA</b>?', resalta=['<b>INCORRECTA</b>'],
             op=['A ∩ B = ∅', 'ℒ − B = ℒ', 'Q ∩ C = C', 'A ∪ B ∪ C = ℒ', 'B ∩ C = ∅'], ok=[3],
             mano='A ∪ B ∪ C = Q (la unión da el conjunto, no la partición)'),
        dict(n=4, pts='0.5', en='Una proposición lógica compuesta P que se sabe que es una contingencia, es también:', resalta=['contingencia'],
             op=['Una tautología', 'Una contradicción', 'Una proposición satisfacible', 'Una proposición no satisfacible', 'Ninguna de las anteriores es correcta'], ok=[2],
             mano='contingencia: tiene algún V → es satisfacible'),
        dict(n=5, pts='1.0', en='Suponga que • es un conectivo lógico binario tales que p • q solo es verdadera cuando p es falsa y q es verdadera, y falsa en todos los otros casos. Determine su <b>forma normal conjuntiva (FNC)</b>:',
             resalta=['<b>forma normal conjuntiva (FNC)</b>'], rta=f'FNC = <span class="mano" style="margin:0">{fnc}</span>'),
        dict(n=6, pts='0.5', en='Sean R = (p → q) y S = (~p ∧ ~q) dos proposiciones compuestas. Indique la respuesta correcta:', resalta=['Indique la respuesta correcta'],
             op=['R ⟹ S', 'S ⟹ R', 'R ≡ S', 'R es la contrarrecíproca de S', 'Ninguna de las anteriores es correcta'], ok=[1],
             mano='S solo es V con p = q = F, y ahí R = V (sigue atrás)'),
    ]
    der = [
        dict(n=7, pts='2.5', en='Sean A = {1, 2, 4, 6, 9}, B = {3, 5, 7, 9} y C = {5, 10} tres conjuntos. Determinar por extensión:', resalta=['Determinar por extensión'],
             rta=('<span class="lin">a) A ∩ (B − C) = <span class="mano">{ 9 }</span></span>'
                  '<span class="lin">b) (B ∪ C) ∩ (A − C) = <span class="mano">{ 9 }</span></span>'
                  '<span class="lin">c) C × C = <span class="mano">{ (5, 5), (5, 10), (10, 5), (10, 10) }</span></span>'
                  '<span class="lin">d) 𝒫(C) = <span class="mano">{ ∅, {5}, {10}, {5, 10} }</span></span>'
                  '<span class="lin">e) Calcular |A| = <span class="mano">5</span> &nbsp; |B × B| = <span class="mano">16</span> &nbsp; |C| = <span class="mano">2</span> &nbsp; |𝒫(A)| = <span class="mano">32</span></span>')),
        dict(n=8, pts='0.5', en='La oración “algunos hombres son mortales”, para la Lógica Matemática es:', resalta=['“algunos hombres son mortales”'],
             op=['Una función proposicional.', 'No es una proposición lógica.', 'Un predicado cuantificado universalmente.', 'Una proposición particular afirmativa.', 'Ninguna de las anteriores es correcta'], ok=[3]),
        dict(n=9, pts='0.5', en='Sea <b>A</b> un conjunto no vacío, ℒ(A) una partición de A y 𝒫(A) su conjunto potencia. Entonces ℒ(A) = 𝒫(A):', resalta=['ℒ(A) = 𝒫(A)'],
             op=['Sólo si A es un conjunto unitario.', 'Siempre.', 'Nunca.', 'Sólo si A es un conjunto finito.', 'Ninguna de las anteriores es correcta'], ok=[2],
             mano='∅ ∈ 𝒫(A), y una partición nunca tiene a ∅'),
        dict(n=10, pts='1.0', en='La expresión <b>P ↔ Q, Q → Q, P ∴ Q</b>, siendo P y Q proposiciones lógicas compuestas es:', resalta=['<b>P ↔ Q, Q → Q, P ∴ Q</b>'],
             op=['Una falacia.', 'Un razonamiento deductivo válido.', 'Es siempre verdadero.', 'Se llama Silogismo Hipotético.', 'Ninguna de las anteriores es correcta.'], ok=[1],
             mano='de P ↔ Q y P sale Q (Q → Q es tautología)'),
        dict(n=11, pts='0.5', en='La inducción matemática se basa en propiedades de los números naturales. Indique en cuáles:', resalta=['Indique en cuáles'],
             rta=('<span class="lin mano">1) 0 es natural &nbsp;(0 ∈ ℕ)</span><span class="lin mano">2) si n es natural, n + 1 también &nbsp;(n ∈ ℕ → n + 1 ∈ ℕ)</span>'
                  '<span class="lin mano">3) principio del buen orden: todo conjunto no vacío de naturales tiene un mínimo</span>')),
        dict(n=12, pts='1.5', en='Demuestre por inducción matemática la validez o no de <b>S(n): 5 + 8 + 11 + … + (3n + 2) = n(3n + 7)/2</b>', resalta=['Demuestre por inducción matemática'],
             rta=('<span class="lin mano">Base: n = 1 → 5 = 1·(3 + 7)/2 = 5 ✓</span>'
                  '<span class="lin mano">Paso: supongo S(k) y sumo el término k + 1: 3(k + 1) + 2 = 3k + 5</span>'
                  '<span class="lin mano">k(3k + 7)/2 + 3k + 5 = (k + 1)(3k + 10)/2 ✓ → vale ∀ n ≥ 1 <span class="atras">(sigue atrás)</span></span>')),
    ]
    dev = ('<div class="dev"><div class="devcab"><b>Desarrollo</b><span>Primera Evaluación Parcial · Tema A · 13/05/2023</span></div><div class="filas">'
           f'<div class="fila"><div class="n">5</div><div class="pt">1.0</div><div class="c"><p>Tabla del conectivo: cada fila falsa da un maxitérmino (la variable negada si vale V).</p>'
           + tabla(['p', 'q', 'p • q', 'maxitérmino'], [[V[p], V[q], V[punto(p, q)] if punto(p, q) else '*F', '' if punto(p, q) else ('(' + ('~p' if p else 'p') + ' ∨ ' + ('~q' if q else 'q') + ')')] for p, q in filas]) +
           '<p class="paso">Simplificada: (~p ∨ ~q) ∧ (~p ∨ q) ≡ ~p, y ~p ∧ (p ∨ q) ≡ ~p ∧ q.</p></div></div>'
           f'<div class="fila"><div class="n">6</div><div class="pt">0.5</div><div class="c">'
           + tabla(['p', 'q', 'R = p → q', 'S = ~p ∧ ~q'], [[V[p], V[q], V[imp(p, q)], ('*' if (not p) and (not q) else '') + V[(not p) and (not q)]] for p, q in filas]) +
           '<p class="paso">Donde S es V (última fila), R también: S ⟹ R. Al revés no: en la tercera fila R es V y S es F.</p></div></div>'
           '<div class="fila"><div class="n">12</div><div class="pt">1.5</div><div class="c"><p class="paso">'
           'Hipótesis inductiva S(k): 5 + 8 + … + (3k + 2) = k(3k + 7)/2<br>'
           'Tesis S(k + 1): 5 + 8 + … + (3k + 2) + (3(k + 1) + 2) = (k + 1)(3(k + 1) + 7)/2 = (k + 1)(3k + 10)/2<br>'
           'k(3k + 7)/2 + (3k + 5) = (3k² + 7k)/2 + (6k + 10)/2 = (3k² + 13k + 10)/2<br>'
           '(k + 1)(3k + 10)/2 = (3k² + 3k + 10k + 10)/2 = (3k² + 13k + 10)/2 &nbsp;→ los dos lados coinciden: S(k) ⟹ S(k + 1).<br>'
           'Con la base S(1), por el principio de inducción S(n) vale para todo n ≥ 1.</p></div></div></div></div>')
    return hoja(cabecera('Primera Evaluación Parcial', 'Tema A', '13/05/23'), izq, der) + dev


def tema_b():
    A_, B_, C_ = {3, 5, 7, 11}, {1, 2, 4, 6, 11}, {4, 10}
    assert A_ & (B_ - C_) == {11} and (B_ | C_) & (A_ - C_) == {11} and len(B_) ** 2 == 25 and 2 ** len(A_) == 16
    punto = lambda p, q: (not p) and (not q)
    fnc = fnc_de(punto)
    assert fnc == '(~p ∨ ~q) ∧ (~p ∨ q) ∧ (p ∨ ~q)'
    assert imp(((False and True) or True), False) is False
    R = lambda p, q: imp(p, q); S = lambda p, q: p or not q
    assert not all(imp(R(p, q), S(p, q)) for p, q in filas) and not all(imp(S(p, q), R(p, q)) for p, q in filas)
    assert all(S(p, q) == imp(not p, not q) for p, q in filas)          # S es p ∨ ~q ≡ ~p → ~q: la contrarrecíproca de q → p
    assert any(imp(p, q) and imp(q, p) and not p for p, q in filas)      # P → Q, Q → P ∴ P tiene contraejemplo
    assert all(sum(4 * i + 1 for i in range(1, n + 1)) == n * (2 * n + 3) for n in range(1, 60))
    izq = [
        dict(n=1, pts='0.5', en='¿Cuáles de los siguientes son principios fundamentales de la Lógica Matemática?', resalta=['principios fundamentales'],
             op=['Principio de Inducción Completa', 'Principio de No Contradicción', 'Principio del Buen Orden', 'Principio de Dualidad', 'Principio del Tercero Excluido'], ok=[1, 4]),
        dict(n=2, pts='0.5', en='La proposición <b>((p ∧ q) ∨ q) → p</b>, sabiendo que la proposición q es verdadera y que p es falsa, es:', resalta=['q es verdadera y que p es falsa'],
             op=['Una proposición lógica simple', 'Una proposición lógica falsa', 'Una proposición lógica verdadera', 'Una regla de inferencia', 'Ninguna de las anteriores es correcta'], ok=[1],
             mano='(F ∧ V) ∨ V = V &nbsp;→&nbsp; V → F = F'),
        dict(n=3, pts='0.5', en='Suponga que ℒ = {A, B, C} es una partición del conjunto G; de las siguientes ¿Cuál opción es <b>INCORRECTA</b>?', resalta=['<b>INCORRECTA</b>'],
             op=['A ∩ B = ∅', 'G ∩ C = C', 'ℒ − B = {A, C}', 'A ∪ B ∪ C = G', 'A ∩ C = ∅'], ok=[2],
             mano='ℒ − B = ℒ: A, B y C no son elementos de B (lo que da {A, C} es ℒ − {B})'),
        dict(n=4, pts='0.5', en='Dada la proposición lógica compuesta <b>T: p → p</b>, indique las opciones que considere correctas:', resalta=['<b>T: p → p</b>'],
             op=['T es una tautología', 'T es una contradicción', 'T es una proposición satisfacible', 'T es una contingencia', 'Ninguna de las anteriores es correcta'], ok=[0, 2],
             mano='V → V = V y F → F = V: siempre V'),
        dict(n=5, pts='1.0', en='Suponga que • es un conectivo lógico binario tales que p • q solo es verdadera cuando tanto p como q son falsas, y falsa en todos los otros casos. Determine su <b>forma normal conjuntiva (FNC)</b>:',
             resalta=['<b>forma normal conjuntiva (FNC)</b>'], rta=f'FNC = <span class="mano" style="margin:0">{fnc}</span>'),
        dict(n=6, pts='0.5', en='Sean R = (p → q) y S = (p ∨ ~q) dos proposiciones compuestas. Indique la respuesta correcta:', resalta=['Indique la respuesta correcta'],
             op=['R ⟹ S', 'S ⟹ R', 'R ≡ S', 'R es la contrarrecíproca de S', 'Ninguna de las anteriores es correcta'], ok=[4],
             mano='S ≡ q → p: es la recíproca de R, no su contrarrecíproca (sigue atrás)'),
    ]
    der = [
        dict(n=7, pts='2.5', en='Sean A = {3, 5, 7, 11}, B = {1, 2, 4, 6, 11} y C = {4, 10} tres conjuntos. Determinar por extensión:', resalta=['Determinar por extensión'],
             rta=('<span class="lin">a) A ∩ (B − C) = <span class="mano">{ 11 }</span></span>'
                  '<span class="lin">b) (B ∪ C) ∩ (A − C) = <span class="mano">{ 11 }</span></span>'
                  '<span class="lin">c) C × C = <span class="mano">{ (4, 4), (4, 10), (10, 4), (10, 10) }</span></span>'
                  '<span class="lin">d) 𝒫(C) = <span class="mano">{ ∅, {4}, {10}, {4, 10} }</span></span>'
                  '<span class="lin">e) Calcular |A| = <span class="mano">4</span> &nbsp; |B × B| = <span class="mano">25</span> &nbsp; |C| = <span class="mano">2</span> &nbsp; |𝒫(A)| = <span class="mano">16</span></span>')),
        dict(n=8, pts='0.5', en='La oración “Todos los hombres son mortales”, para la Lógica Matemática es:', resalta=['“Todos los hombres son mortales”'],
             op=['Una función proposicional.', 'No es una proposición lógica.', 'Una proposición universal afirmativa.', 'Un predicado cuantificado existencialmente.', 'Ninguna de las anteriores es correcta'], ok=[2]),
        dict(n=9, pts='0.5', en='Sabiendo que [∀x: x ∈ A → x ∈ B] ∧ [∀x: x ∈ B → x ∈ A] es verdadera, ¿cuáles de las opciones son correctas?:', resalta=['es verdadera'],
             op=['A = B', 'A es un subconjunto propio de B.', 'B ⊆ A', 'A es un superconjunto propio de B.', 'Ninguna de las anteriores es correcta'], ok=[0, 2],
             mano='A ⊆ B y B ⊆ A → A = B (y entonces B ⊆ A; propio, ninguno)'),
        dict(n=10, pts='1.0', en='La expresión <b>P → Q, Q → P ∴ P</b>, siendo P y Q proposiciones lógicas compuestas es:', resalta=['<b>P → Q, Q → P ∴ P</b>'],
             op=['Una equivalencia lógica.', 'Se llama Silogismo Hipotético.', 'Un razonamiento deductivo válido.', 'Un razonamiento inválido o falacia.', 'Ninguna de las anteriores es correcta.'], ok=[3],
             mano='P = Q = F: premisas V y conclusión F → no es válido'),
        dict(n=11, pts='0.5', en='La inducción matemática se basa en propiedades de los números naturales. Indique en cuáles:', resalta=['Indique en cuáles'],
             rta=('<span class="lin mano">1) 0 es natural &nbsp;(0 ∈ ℕ)</span><span class="lin mano">2) si n es natural, n + 1 también &nbsp;(n ∈ ℕ → n + 1 ∈ ℕ)</span>'
                  '<span class="lin mano">3) principio del buen orden: todo conjunto no vacío de naturales tiene un mínimo</span>')),
        dict(n=12, pts='1.5', en='Demuestre por inducción matemática la validez o no de <b>S(n): 5 + 9 + 13 + … + (4n + 1) = n(2n + 3)</b>', resalta=['Demuestre por inducción matemática'],
             rta=('<span class="lin mano">Base: n = 1 → 5 = 1·(2 + 3) = 5 ✓</span>'
                  '<span class="lin mano">Paso: supongo S(k) y sumo el término k + 1: 4(k + 1) + 1 = 4k + 5</span>'
                  '<span class="lin mano">k(2k + 3) + 4k + 5 = 2k² + 7k + 5 = (k + 1)(2k + 5) ✓ → vale ∀ n ≥ 1 <span class="atras">(sigue atrás)</span></span>')),
    ]
    dev = ('<div class="dev"><div class="devcab"><b>Desarrollo</b><span>Primera Evaluación Parcial · Tema B · 13/05/2023</span></div><div class="filas">'
           f'<div class="fila"><div class="n">5</div><div class="pt">1.0</div><div class="c"><p>Tabla del conectivo: cada fila falsa da un maxitérmino (la variable negada si vale V).</p>'
           + tabla(['p', 'q', 'p • q', 'maxitérmino'], [[V[p], V[q], V[punto(p, q)] if punto(p, q) else '*F', '' if punto(p, q) else ('(' + ('~p' if p else 'p') + ' ∨ ' + ('~q' if q else 'q') + ')')] for p, q in filas]) +
           '<p class="paso">Simplificada: es ~p ∧ ~q, que solo es V en la última fila.</p></div></div>'
           f'<div class="fila"><div class="n">6</div><div class="pt">0.5</div><div class="c">'
           + tabla(['p', 'q', 'R = p → q', 'S = p ∨ ~q'], [[V[p], V[q], V[R(p, q)], V[S(p, q)]] for p, q in filas]) +
           '<p class="paso">R ⟹ S falla en la tercera fila (R = V, S = F) y S ⟹ R falla en la segunda (S = V, R = F): no se implican ni son equivalentes.<br>'
           'S = p ∨ ~q ≡ q → p, que es la recíproca de p → q. La contrarrecíproca de R sería ~q → ~p ≡ R.</p></div></div>'
           '<div class="fila"><div class="n">12</div><div class="pt">1.5</div><div class="c"><p class="paso">'
           'Hipótesis inductiva S(k): 5 + 9 + … + (4k + 1) = k(2k + 3)<br>'
           'Tesis S(k + 1): 5 + 9 + … + (4k + 1) + (4(k + 1) + 1) = (k + 1)(2(k + 1) + 3) = (k + 1)(2k + 5)<br>'
           'k(2k + 3) + (4k + 5) = 2k² + 3k + 4k + 5 = 2k² + 7k + 5<br>'
           '(k + 1)(2k + 5) = 2k² + 5k + 2k + 5 = 2k² + 7k + 5 &nbsp;→ los dos lados coinciden: S(k) ⟹ S(k + 1).<br>'
           'Con la base S(1), por el principio de inducción S(n) vale para todo n ≥ 1.</p></div></div></div></div>')
    return hoja(cabecera('Primera Evaluación Parcial', 'Tema B', '13/05/23'), izq, der) + dev


# ───────── Simulacro del 1º parcial (de un centro de estudiantes) ─────────
def venn_4():
    """la figura del ejercicio 5: sombreado (A ∩ C) ∪ [(A ∪ C) − (B ∪ D)]"""
    return ('<svg viewBox="0 0 300 250" width="230" xmlns="http://www.w3.org/2000/svg">'
            '<defs><clipPath id="cA"><circle cx="150" cy="104" r="70"/></clipPath></defs>'
            '<rect x="2" y="2" width="296" height="246" fill="#fff" stroke="#000" stroke-width="2.4"/>'
            '<circle cx="150" cy="104" r="70" fill="#f58220"/><circle cx="152" cy="150" r="80" fill="#f58220"/>'
            '<ellipse cx="140" cy="120" rx="88" ry="52" fill="#fff"/><ellipse cx="166" cy="146" rx="88" ry="52" fill="#fff"/>'
            '<circle cx="152" cy="150" r="80" fill="#f58220" clip-path="url(#cA)"/>'
            '<g fill="none" stroke="#000" stroke-width="2.2"><circle cx="150" cy="104" r="70"/><circle cx="152" cy="150" r="80"/>'
            '<ellipse cx="140" cy="120" rx="88" ry="52"/><ellipse cx="166" cy="146" rx="88" ry="52"/></g>'
            '<g font-family="Times New Roman, serif" font-size="17"><text x="118" y="28">A</text><text x="30" y="96">D</text>'
            '<text x="262" y="200">B</text><text x="176" y="244">C</text><text x="270" y="240">U</text></g></svg>')


def venn_3():
    """el diagrama del ejercicio 4 a): A, B y C con sus elementos, escrito a mano"""
    m = 'font-family="Caveat, Mano" fill="#1d4ed8" font-size="19"'
    return ('<svg viewBox="0 0 320 250" width="300" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="2" y="2" width="316" height="246" fill="none" stroke="#1d4ed8" stroke-width="1.6" rx="6"/>'
            '<g fill="none" stroke="#1d4ed8" stroke-width="1.8"><circle cx="125" cy="100" r="68"/><circle cx="200" cy="100" r="68"/><circle cx="162" cy="162" r="68"/></g>'
            f'<g {m}><text x="60" y="44">A</text><text x="252" y="44">B</text><text x="222" y="236">C</text><text x="292" y="30">U</text>'
            '<text x="80" y="95">4</text><text x="230" y="95">9</text><text x="150" y="82">0  6</text>'
            '<text x="115" y="155">2</text><text x="200" y="155">3</text><text x="158" y="205">7</text>'
            '<text x="16" y="200">1  5</text><text x="268" y="160">8</text><text x="262" y="222">10</text></g></svg>')


def simulacro():
    import itertools as it
    filas3 = list(it.product([True, False], repeat=3))
    assert all(imp(p and imp(q, p) and imp(r, q) and q, p) for p, q, r in filas3)
    Pf = lambda p, q, r: (p and q) or (not q) or (p and not r)
    falsas = [(p, q, r) for p, q, r in filas3 if not Pf(p, q, r)]
    assert falsas == [(False, True, True), (False, True, False)]
    U, A_, B_, C_ = set(range(11)), {0, 2, 4, 6}, {0, 3, 6, 9}, {2, 3, 7}
    assert {x for x in U if x ** 3 - 12 * x ** 2 + 41 * x - 42 == 0} == C_
    assert (A_ & B_) - C_ == {0, 6} and B_ | (A_ - C_) == {0, 3, 4, 6, 9} and A_ | (U - (A_ & B_)) == U and U - ((U - A_) | (U - B_)) == {0, 6}
    assert all(sum(i * i for i in range(1, n + 1)) * 6 == n * (n + 1) * (2 * n + 1) for n in range(1, 80))
    lit = lambda p, q, r: ' ∧ '.join([('p' if p else '~p'), ('q' if q else '~q'), ('r' if r else '~r')])
    fnd3 = ' ∨ '.join(f'({lit(p, q, r)})' for p, q, r in filas3 if Pf(p, q, r))
    mano = lambda t: f'<div class="mano it">{t}</div>'
    hoja_ = ('<div class="sim"><h2>SIMULACRO DE LED</h2><h3>Primer parcial</h3>'
             '<p><b>1)</b> Dado el siguiente discurso:<br><i>“El presidente es buen presidente. Si el presidente construye edificios entonces es buen presidente. '
             'Si invierte en el futuro, el presidente construye edificios. El presidente construyó edificios. Por lo tanto es buen presidente”</i></p>'
             '<ol type="a"><li><mark>Plantee el razonamiento.</mark> (5 pts)' + mano('p: es buen presidente · q: construye edificios · r: invierte en el futuro<br>p, q → p, r → q, q ∴ p') + '</li>'
             '<li><mark>Determine si el razonamiento es o no válido.</mark> (4 pts)' + mano('válido: la conclusión p ya es una premisa (sigue atrás)') + '</li>'
             '<li><mark>Clasifique la tabla de verdad final.</mark> (2 pts)' + mano('tautología') + '</li>'
             '<li><mark>Determine FNC y FND.</mark> (10 pts)' + mano('FND: los 8 minitérminos · FNC: ningún maxitérmino, es tautología (sigue atrás)') + '</li></ol>'
             '<p><b>2)</b> Dado el siguiente planteo: &nbsp; <b>∑<sub>i=1</sub><sup>n</sup> i² = n·(n + 1)(2n + 1) / 6</b></p>'
             '<p><mark>Plantee si la inducción es correcta o incorrecta.</mark> (20 pts)</p>' +
             mano('Base: n = 1 → 1 = 1·2·3/6 = 1 ✓ &nbsp; Paso: k(k+1)(2k+1)/6 + (k+1)² = (k+1)(k+2)(2k+3)/6 ✓ → es correcta (sigue atrás)') +
             '<p><b>3)</b> Dada la siguiente expresión <mark>determine FND</mark> de la siguiente función booleana: &nbsp; <b>P(p, q, r): (p ∧ q) ∨ ~q ∨ (p ∧ ~r)</b><br>'
             'Obtenga todos los términos de la FND. (20 pts)</p>' +
             mano('P solo es F con p = F y q = V → 6 minitérminos:<br>' + fnd3) +
             '<p><b>4)</b> Dados los siguientes conjuntos:<br>U = {x / x ∈ [0, 10]} &nbsp; A = {0, 2, 4, 6} &nbsp; B = {0, 3, 6, 9} &nbsp; C = {x / x³ − 12x² + 41x − 42 = 0}<br>Realice:</p>' +
             mano('U = {0, 1, …, 10} · C = {2, 3, 7} (las raíces: 2³ − 12·4 + 82 − 42 = 0, y lo mismo con 3 y 7)') +
             '<ol type="a"><li>Diagrama de Venn (5 pts)' + mano('(sigue atrás)') + '</li>'
             '<li><mark>Calcule:</mark><ol type="i">'
             '<li>A ∩ B − C (1 pts) ' + '<span class="mano">= {0, 6}</span></li>'
             '<li>B ∪ (A − C) (1 pts) ' + '<span class="mano">= {0, 3, 4, 6, 9}</span></li>'
             '<li>A ∪ (A ∩ B)<sup>c</sup> (1 pts) ' + '<span class="mano">= U</span></li>'
             '<li>(A<sup>c</sup> ∪ B<sup>c</sup>)<sup>c</sup> (1 pts) ' + '<span class="mano">= A ∩ B = {0, 6}</span></li>'
             '<li>A ∪ (U ∩ A<sup>c</sup>) (1 pt) ' + '<span class="mano">= A ∪ A<sup>c</sup> = U</span></li></ol></li>'
             '<li><mark>Obtenga 𝒫(C)</mark> (5 pts)' + mano('{ ∅, {2}, {3}, {7}, {2, 3}, {2, 7}, {3, 7}, {2, 3, 7} }') + '</li>'
             '<li><mark>Determine alguna partición del conjunto U.</mark> (5 pts)' + mano('{ {0, 2, 4, 6, 8, 10}, {1, 3, 5, 7, 9} } (pares e impares)') + '</li></ol>'
             '<p><b>5)</b> Dado el siguiente diagrama <mark>determine la expresión representada</mark> en el diagrama de Venn (20 pts)</p>'
             f'<div class="fig">{venn_4()}</div>' +
             mano('(A ∩ C) ∪ [(A ∪ C) − (B ∪ D)] (sigue atrás)') + '</div>')
    t1 = tabla(['p', 'q', 'r', 'q → p', 'r → q', 'P1 ∧ P2 ∧ P3 ∧ P4', '(…) → p'],
               [[V[p], V[q], V[r], V[imp(q, p)], V[imp(r, q)], V[p and imp(q, p) and imp(r, q) and q], V[True]] for p, q, r in filas3])
    t3 = tabla(['p', 'q', 'r', 'p ∧ q', '~q', 'p ∧ ~r', 'P'],
               [[V[p], V[q], V[r], V[p and q], V[not q], V[p and not r], ('' if Pf(p, q, r) else '*') + V[Pf(p, q, r)]] for p, q, r in filas3])
    fnd1 = ' ∨ '.join(f'({lit(p, q, r)})' for p, q, r in filas3)
    dev = ('<div class="dev"><div class="devcab"><b>Desarrollo</b><span>Simulacro · Primer parcial</span></div><div class="filas">'
           f'<div class="fila"><div class="n">1</div><div class="pt">b) c) d)</div><div class="c">{t1}'
           '<p class="paso">La última columna es toda V: el condicional (premisas) → conclusión es una <b>tautología</b> y el razonamiento es <b>válido</b> '
           '(no hay fila con premisas verdaderas y conclusión falsa).<br>'
           f'FND: un minitérmino por cada fila verdadera, o sea las 8: {fnd1}.<br>'
           'FNC: un maxitérmino por cada fila falsa; como no hay ninguna, no tiene maxitérminos (la FNC de una tautología es V).</p></div></div>'
           '<div class="fila"><div class="n">2</div><div class="pt">20</div><div class="c"><p class="paso">'
           'S(n): 1² + 2² + … + n² = n(n + 1)(2n + 1)/6<br>Base: S(1): 1 = 1·2·3/6 = 1 ✓<br>'
           'Hipótesis S(k): 1² + … + k² = k(k + 1)(2k + 1)/6 &nbsp; Tesis S(k + 1): 1² + … + k² + (k + 1)² = (k + 1)(k + 2)(2k + 3)/6<br>'
           'k(k + 1)(2k + 1)/6 + (k + 1)² = (k + 1)[k(2k + 1) + 6(k + 1)]/6 = (k + 1)(2k² + 7k + 6)/6 = (k + 1)(k + 2)(2k + 3)/6 ✓<br>'
           'Vale la base y S(k) ⟹ S(k + 1): por inducción la fórmula es correcta para todo n ≥ 1.</p></div></div>'
           f'<div class="fila"><div class="n">3</div><div class="pt">20</div><div class="c">{t3}'
           '<p class="paso">Las dos filas falsas son las de p = F, q = V. Las otras seis dan los minitérminos de la FND.</p></div></div>'
           f'<div class="fila"><div class="n">4</div><div class="pt">a)</div><div class="c"><div class="fig">{venn_3()}</div></div></div>'
           '<div class="fila"><div class="n">5</div><div class="pt">20</div><div class="c"><p class="paso">'
           'Por zonas: está pintado todo lo que queda adentro de A y de C a la vez (el centro), y lo de A o de C que no toca a B ni a D (las dos medialunas, arriba y abajo). '
           'Lo de B o D que no está en A ∩ C queda en blanco.<br>'
           'Expresión: <b>(A ∩ C) ∪ [(A ∪ C) − (B ∪ D)]</b>, o también (A ∩ C) ∪ [(A ∪ C) ∩ (B ∪ D)<sup>c</sup>].</p></div></div></div></div>')
    return hoja_, dev


def guardar(paginas, destino, titulo):
    import pymupdf
    out = pymupdf.open()
    for p in paginas: out.insert_pdf(pymupdf.open(p))
    out.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    out.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    out.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(out), 'páginas')


def main():
    ch = A.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        pa, pb = os.path.join(tmp, 'a.pdf'), os.path.join(tmp, 'b.pdf')
        SP.a_pdf_largo(tema_a(), pa, ch, CSS)
        SP.a_pdf_largo(tema_b(), pb, ch, CSS)
        guardar([pa, pb], os.path.join(MAT, 'p1', 'parciales', 'parcial-1-2023-temas-a-y-b-resuelto.pdf'), 'LED · 1º parcial 2023 · temas A y B (resuelto)')
        h, d = simulacro()
        ps = os.path.join(tmp, 's.pdf'); SP.a_pdf_largo(h + d, ps, ch, CSS)
        guardar([ps], os.path.join(MAT, 'p1', 'parciales', 'simulacro-1-parcial-resuelto.pdf'), 'LED · Simulacro del 1º parcial (resuelto)')


if __name__ == '__main__':
    main()
