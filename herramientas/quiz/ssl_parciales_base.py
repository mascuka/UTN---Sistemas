# Sintaxis y Semántica de los Lenguajes · piezas para armar los parciales resueltos (ssl_parciales.py):
# marcas de texto, tablas, tablas de transición, grafos (Graphviz) y configuraciones. Todo lo que se dibuja
# sale de las mismas máquinas que se comprueban con ssl_maquinas.py.
import re
from ssl_maquinas import (LAM, BL, clausura, subconjuntos, minimizar, accesibles, grafo, acepta_ap, corre_mt, corre_ala)


def m(s):
    """^{x} → exponente, _{x} → subíndice. El texto ya es HTML (los < sueltos van como &lt;)."""
    s = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', s)
    return re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', s)


def tab(filas, clase='t'):
    cab, *resto = filas
    t = '<tr>' + ''.join(f'<th>{m(str(c))}</th>' for c in cab) + '</tr>'
    t += ''.join('<tr>' + ''.join(f'<td>{m(str(c))}</td>' for c in f) + '</tr>' for f in resto)
    return f'<table class="{clase}">{t}</table>'


def ul(*xs): return '<ul>' + ''.join(f'<li>{m(x)}</li>' for x in xs) + '</ul>'


def ol(*xs): return '<ol>' + ''.join(f'<li>{m(x)}</li>' for x in xs) + '</ol>'


def ok(s): return f'<span class="res">{m(s)}</span>'


def p(*xs): return ''.join(f'<p>{m(x)}</p>' for x in xs)


def nota(s): return f'<div class="tip">{m(s)}</div>'


def fig(svg, pie=''): return f'<div class="fig">{svg}{f"<div class=pie>{m(pie)}</div>" if pie else ""}</div>'


def dos(*cosas): return '<div class="dos">' + ''.join(f'<div>{c}</div>' for c in cosas) + '</div>'


# ───────────── Autómatas finitos ─────────────
def af(filas, q0, A, S):
    """filas = {'s': {'b': 'tu', 'λ': 'u'}, ...} (estados de una letra) o con listas. Devuelve el dict de ssl_maquinas."""
    d = {}
    for q, tr in filas.items():
        for a, ps in tr.items(): d[(q, a)] = set(ps if isinstance(ps, (list, set, tuple)) else list(ps))
    return dict(Q=list(filas), S=S, q0=q0, A=set(A), d=d)


def conj(X, orden): return '{' + ', '.join(sorted(X, key=orden.index)) + '}' if X else '∅'


def tabla_af(a, lam=None, det=False):
    """Tabla de transición (→ inicial, * aceptación). det: celdas con un solo estado, sin llaves."""
    cols = list(a['S']) + ([LAM] if lam or (lam is None and any(k[1] == LAM for k in a['d'])) else [])
    filas = [['f'] + cols]
    for q in a['Q']:
        marca = ('→' if q == a['q0'] else '') + ('*' if q in a['A'] else '')
        fila = [marca + q]
        for c in cols:
            v = a['d'].get((q, c))
            fila.append('–' if not v else (next(iter(v)) if det and len(v) == 1 else conj(v, a['Q'])))
        filas.append(fila)
    return tab(filas)


def grafo_af(a, rank='LR', ancho=None):
    aristas = [(q, x, c) for (q, c), ps in a['d'].items() for x in sorted(ps, key=a['Q'].index)]
    return grafo(a['Q'], aristas, a['q0'], a['A'], rank, ancho)


def nombre(X): return ''.join(sorted(X))


def a_afd(a):
    """AFND(-λ) → AFD por subconjuntos: devuelve el AFD (estados con el nombre de su conjunto) y la tabla de pasos."""
    orden, trans = subconjuntos(a)
    Q = [nombre(X) for X in orden]
    d = {(nombre(X), c): {nombre(Y)} for (X, c), Y in trans.items()}
    A = {nombre(X) for X in orden if X & a['A']}
    afd = dict(Q=Q, S=a['S'], q0=Q[0], A=A, d=d)
    filas = [['Estado del AFD', 'Conjunto'] + [f'con {c}' for c in a['S']]]
    for X in orden:
        n = nombre(X)
        filas.append([('→' if n == Q[0] else '') + ('*' if n in A else '') + n, conj(X, a['Q'])]
                     + [conj(trans[(X, c)], a['Q']) if (X, c) in trans else '–' for c in a['S']])
    return afd, tab(filas)


def tabla_T(a):
    """T (transiciones λ directas) y T* (clausura), como conjuntos de pares."""
    T = [(q, x) for q in a['Q'] for x in sorted(a['d'].get((q, LAM), ()), key=a['Q'].index)]
    Ts = [(q, x) for q in a['Q'] for x in sorted(clausura(a['d'], {q}), key=a['Q'].index)]
    par = lambda l: '{' + ', '.join(f'({x}, {y})' for x, y in l) + '}'
    filas = [['Estado', 'T* (con λ llega a)']] + [[q, conj(clausura(a['d'], {q}), a['Q'])] for q in a['Q']]
    return p(f'<b>T</b> = {par(T)}', f'<b>T*</b> = T ∪ (reflexivos) ∪ (transitivos) = {par(Ts)}') + tab(filas)


def afd_de(filas, q0, A, S):
    """AFD escrito como {'A': 'BD', ...}: la letra i es el destino con el símbolo i ('-' = sin transición)."""
    d = {}
    for q, fila in filas.items():
        for c, x in zip(S, fila):
            if x != '-': d[(q, c)] = {x}
    return dict(Q=list(filas), S=S, q0=q0, A=set(A), d=d)


def minimo(a):
    """Minimización paso a paso (sobre los estados accesibles). Devuelve (html, AFD mínimo)."""
    det = dict(a, d={k: next(iter(v)) for k, v in a['d'].items()})
    acc = accesibles(det)
    sacar = [q for q in a['Q'] if q not in acc]
    pasos = minimizar(det)
    h = p(f'Estados no conexos (inaccesibles desde {a["q0"]}): ' + (', '.join(sacar) + ': se eliminan.' if sacar else 'ninguno.'))
    for i, part in enumerate(pasos):
        h += p(f'Q/E_{{{i}}} = {{' + ', '.join('{' + ', '.join(g) + '}' for g in part) + '}')
    h += p(f'Q/E_{{{len(pasos)}}} = Q/E_{{{len(pasos) - 1}}}: se termina. Cada clase es un estado del mínimo.')
    rep = {q: g for g in pasos[-1] for q in g}
    nom = lambda g: '[' + ''.join(g) + ']'
    Q = [nom(g) for g in pasos[-1]]
    d = {}
    for g in pasos[-1]:
        for c in a['S']:
            x = det['d'].get((g[0], c))
            if x is not None: d[(nom(g), c)] = {nom(rep[x])}
    mini = dict(Q=Q, S=a['S'], q0=nom(rep[a['q0']]), A={nom(g) for g in pasos[-1] if g[0] in a['A']}, d=d)
    return h, mini


def conf_af(pasos): return ' ⊢ '.join(f'({q}, {w or LAM})' for q, w in pasos)


# ───────────── Autómatas con pila ─────────────
def etiqueta_ap(a, saca, pone): return f'{a}, {saca or "z"}/{pone if pone else LAM}' if saca else f'{a}, z/z{pone}'


def grafo_ap(ap, estados, error=(), rank='LR', ancho=None, rotulos=None):
    aristas = [(q, x, (rotulos or etiqueta_ap)(a, s, pn)) for (q, a, s, x, pn) in ap['t']]
    return grafo(estados, aristas, ap['q0'], ap['A'], rank, ancho, error=error)


def tabla_operativa(camino):
    filas = [['Estado', 'Falta leer', 'Pila (tope a la derecha)']] + [[q, w or LAM, pila] for q, w, pila in camino]
    return tab(filas, 't op')


def movs_ap(camino): return ' ⊢ '.join(f'({q}, {w or LAM}, {pila})' for q, w, pila in camino)


def def_ap(ap, estados, S, G):
    t = ', '.join(sorted(ap['A']))
    return p(f'AP = (Σ_{{E}}, Γ, Q, q_{{0}}, A, f, #) con Σ_{{E}} = {{{", ".join(S)}}}, Γ = {{{", ".join(G)}}}, Q = {{{", ".join(estados)}}}, q_{{0}} = {ap["q0"]}, A = {{{t}}}, # el fondo de la pila y f la del grafo.')


# ───────────── MT y ALA ─────────────
def tabla_mt(mt, estados, simbolos):
    filas = [['f'] + simbolos]
    for q in estados:
        fila = [('→' if q == mt['q0'] else '') + ('*' if q in mt['A'] else '') + q]
        for s in simbolos:
            v = mt['t'].get((q, s))
            fila.append(f'({v[0]}, {v[1]}, {v[2]})' if v else '–')
        filas.append(fila)
    return tab(filas, 't mt')


def grafo_mt(mt, estados, rank='LR', ancho=None):
    aristas = [(q, x, f'{s}/{e},{mv}') for (q, s), (x, e, mv) in mt['t'].items()]
    return grafo(estados, aristas, mt['q0'], mt['A'], rank, ancho)


def def_mt(mt, estados, S, G, ala=False):
    A = ', '.join(sorted(mt['A']))
    if ala:
        return p(f'ALA = (Σ_{{E}}, Γ, Q, q_{{0}}, A, f) con Σ_{{E}} = {{{", ".join(S)}}}, Γ = {{{", ".join(G)}}}, Q = {{{", ".join(estados)}}}, q_{{0}} = {mt["q0"]}, A = {{{A}}} y f: Q × Γ → Q × Γ × {{I, D, N, P}} (la de la tabla).')
    return p(f'MT = (Σ_{{E}}, Γ, Q, q_{{0}}, A, f, b̂) con Σ_{{E}} = {{{", ".join(S)}}}, Γ = {{{", ".join(G)}}}, Q = {{{", ".join(estados)}}}, q_{{0}} = {mt["q0"]}, A = {{{A}}}, b̂ el blanco y f: Q × Γ → Q × Γ × {{I, D, N, P}} (la de la tabla).')


def arbol(t, ancho=None):
    """Árbol de derivación: t = ('S', [hijos]) y las hojas son textos. Devuelve el SVG."""
    import subprocess
    from ssl_maquinas import DOT, _esc
    l = ['digraph T { bgcolor="transparent"; margin=0; nodesep=0.18; ranksep=0.22;',
         'node [shape=plaintext, fontname="DejaVu Sans", fontsize=12, height=0.2, width=0.2]; edge [arrowhead=none, color="#475569"];']
    cont = [0]
    def rec(n):
        cont[0] += 1; i = cont[0]
        if isinstance(n, tuple):
            l.append(f'n{i} [label="{_esc(n[0])}", fontcolor="#6d28d9"];')
            for h in n[1]: l.append(f'n{i} -> n{rec(h)};')
        else:
            l.append(f'n{i} [label="{_esc(n)}"];')
        return i
    rec(t); l.append('}')
    svg = subprocess.run([DOT, '-Tsvg'], input='\n'.join(l), capture_output=True, text=True, check=True).stdout
    svg = svg[svg.index('<svg'):]
    return re.sub(r'<svg width="([\d.]+)pt" height="([\d.]+)pt"', lambda mm: f'<svg style="width:{float(mm.group(1)) * 1.2:.0f}px"', svg, count=1)


def def_af(a, nombre='AFD'):
    return p(f'{nombre} = ({{{", ".join(a["S"])}}}, {{{", ".join(a["Q"])}}}, {a["q0"]}, {{{", ".join(q for q in a["Q"] if q in a["A"])}}}, f), con f la de la tabla.')


def quiz(tipo, en, op=None, ex='', fuente='', modelo=None):
    d = dict(tipo=tipo, en=m(en), fuente=fuente)
    if op is not None: d['op'] = [[m(t), v] for t, v in op]
    if modelo is not None: d['modelo'] = m(modelo)
    if ex: d['ex'] = m(ex)
    return d
