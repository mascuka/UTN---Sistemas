# Sintaxis y Semántica de los Lenguajes: simuladores chicos para comprobar las resoluciones de los parciales
# (herramientas/quiz/ssl_parciales.py) y dibujar los grafos con Graphviz (dot).
#   - AF, AFND y AFND-λ: clausura λ (T*), paso a AFD por subconjuntos, minimización por conjuntos cocientes.
#   - AP: búsqueda en anchura de configuraciones (estado, lo que falta leer, pila con el tope a la derecha, como en clase).
#   - MT y ALA: corrida paso a paso (cinta, cabezal, movimientos y celdas usadas).
#   - Gramáticas: las palabras que genera hasta cierto largo, para comparar una gramática con su versión limpia o normal.
import itertools, re, shutil, subprocess
from collections import deque

LAM = 'λ'
BL = 'b̂'


# ───────────── Autómatas finitos ─────────────
def clausura(delta, estados):
    """T* de un conjunto de estados: los que se alcanzan con transiciones λ (incluye los mismos)."""
    pila, vistos = list(estados), set(estados)
    while pila:
        q = pila.pop()
        for p in delta.get((q, LAM), ()):
            if p not in vistos:
                vistos.add(p); pila.append(p)
    return frozenset(vistos)


def acepta_afnd(af, w):
    """af = dict(Q, S, q0, A, d) con d[(q, a)] = conjunto de estados (a puede ser λ)."""
    act = clausura(af['d'], {af['q0']})
    for c in w:
        sig = set()
        for q in act: sig |= set(af['d'].get((q, c), ()))
        act = clausura(af['d'], sig)
    return bool(act & set(af['A']))


def subconjuntos(af):
    """Paso a AFD: devuelve (lista de estados como frozenset en orden de aparición, transiciones {(X, a): Y})."""
    ini = clausura(af['d'], {af['q0']})
    orden, trans, cola = [ini], {}, deque([ini])
    while cola:
        X = cola.popleft()
        for a in af['S']:
            sig = set()
            for q in X: sig |= set(af['d'].get((q, a), ()))
            if not sig: continue
            Y = clausura(af['d'], sig)
            trans[(X, a)] = Y
            if Y not in orden:
                orden.append(Y); cola.append(Y)
    return orden, trans


def accesibles(afd):
    vistos, pila = {afd['q0']}, [afd['q0']]
    while pila:
        q = pila.pop()
        for a in afd['S']:
            p = afd['d'].get((q, a))
            if p is not None and p not in vistos:
                vistos.add(p); pila.append(p)
    return [q for q in afd['Q'] if q in vistos]


def minimizar(afd):
    """afd con d[(q, a)] = p (puede faltar: va al pozo). Devuelve los conjuntos cocientes Q/E0, Q/E1, … hasta repetir."""
    Q = accesibles(afd)
    clase = {q: (q in afd['A']) for q in Q}
    pasos = []
    while True:
        grupos = {}
        for q in Q: grupos.setdefault(clase[q], []).append(q)
        particion = sorted(grupos.values(), key=lambda g: Q.index(g[0]))
        pasos.append(particion)
        idx = {q: i for i, g in enumerate(particion) for q in g}
        firma = {q: (idx[q],) + tuple(idx.get(afd['d'].get((q, a)), -1) for a in afd['S']) for q in Q}
        if len(set(firma.values())) == len(particion):
            return pasos
        clase = firma


def acepta_afd(afd, w):
    q = afd['q0']
    for c in w:
        q = afd['d'].get((q, c))
        if q is None: return False
    return q in afd['A']


def palabras(S, hasta):
    for n in range(hasta + 1):
        for t in itertools.product(S, repeat=n): yield ''.join(t)


# ───────────── Autómata con pila ─────────────
def acepta_ap(ap, w, limite=20000):
    """ap = dict(q0, A, t=[(q, a, saca, p, pone)]), con a = símbolo o λ, saca = lo que tiene que estar en el tope
    (una o más letras, el tope es la última) y pone = lo que queda en su lugar. La pila arranca con '#'.
    Acepta por estado de aceptación habiendo leído todo (en clase se llega con λ,#/# al estado final).
    Devuelve la lista de configuraciones del camino aceptado, o None."""
    ini = (ap['q0'], w, '#')
    padre, cola = {ini: None}, deque([ini])
    while cola and len(padre) < limite:
        c = cola.popleft()
        q, resto, pila = c
        if not resto and q in ap['A']:
            camino = []
            while c: camino.append(c); c = padre[c]
            return camino[::-1]
        for (qq, a, saca, p, pone) in ap['t']:
            if qq != q or not pila.endswith(saca): continue
            if a == LAM: nr = resto
            elif resto[:1] == a: nr = resto[1:]
            else: continue
            n = (p, nr, pila[:len(pila) - len(saca)] + pone)
            if len(n[2]) > len(w) * 3 + 6: continue
            if n not in padre:
                padre[n] = c; cola.append(n)
    return None


# ───────────── Máquina de Turing y ALA ─────────────
def corre_mt(mt, w, max_pasos=20000):
    """mt = dict(q0, A, t={(q, s): (p, escribe, mov)}), mov ∈ I, D, N, P. La cinta tiene blancos (BL) a los dos lados;
    el cabezal arranca en el primer símbolo. Para cuando no hay transición o el movimiento es P.
    Devuelve (aceptada, cinta sin los blancos de los bordes, movimientos, celdas usadas)."""
    cinta = dict(enumerate(w))
    q, pos, pasos, usadas = mt['q0'], 0, 0, set(range(len(w))) or {0}
    while pasos < max_pasos:
        s = cinta.get(pos, BL)
        usadas.add(pos)
        if (q, s) not in mt['t']: break
        p, e, m = mt['t'][(q, s)]
        cinta[pos] = e; q = p; pasos += 1
        if m == 'P': break
        pos += {'I': -1, 'D': 1, 'N': 0}[m]
    else:
        raise RuntimeError('la MT no para')
    ks = [k for k, v in cinta.items() if v != BL]
    texto = ''.join(cinta.get(k, BL) for k in range(min(ks), max(ks) + 1)) if ks else ''
    return q in mt['A'], texto, pasos, len(usadas)


def corre_ala(ala, w, max_pasos=20000):
    """Como la MT, pero la cinta es ├w┤ y el cabezal arranca en ├ (posición 0)."""
    cinta = ['├'] + list(w) + ['┤']
    q, pos, pasos = ala['q0'], 0, 0
    while pasos < max_pasos:
        s = cinta[pos]
        if (q, s) not in ala['t']: break
        p, e, m = ala['t'][(q, s)]
        cinta[pos] = e; q = p; pasos += 1
        if m == 'P': break
        pos += {'I': -1, 'D': 1, 'N': 0}[m]
        if not 0 <= pos < len(cinta): raise RuntimeError('el ALA se salió de la cinta')
    else:
        raise RuntimeError('el ALA no para')
    return q in ala['A'], ''.join(cinta[1:-1]), pasos


# ───────────── Gramáticas ─────────────
def reglas(texto):
    """'S := aB | b, B := ...' → {'S': ['aB', 'b'], ...}. Los no terminales son mayúsculas sueltas; λ es la vacía."""
    P = {}
    for parte in re.split(r',\s*(?=[A-Z]\s*:=)', texto):
        izq, der = parte.split(':=')
        P[izq.strip()] = [('' if x.strip() == LAM else x.strip().replace(' ', '')) for x in der.split('|')]
    return P


def genera(P, S, hasta, terminales=None):
    """Las palabras de largo ≤ hasta que se derivan de S (derivación por izquierda, con poda por largo)."""
    es_nt = lambda c: c in P
    res, vistos, cola = set(), {S}, deque([S])
    tope = hasta + 6
    while cola:
        f = cola.popleft()
        i = next((k for k, c in enumerate(f) if es_nt(c)), None)
        if i is None:
            if len(f) <= hasta: res.add(f)
            continue
        for d in P[f[i]]:
            n = f[:i] + d + f[i + 1:]
            if sum(1 for c in n if not es_nt(c)) > hasta or len(n) > tope: continue
            if n not in vistos:
                vistos.add(n); cola.append(n)
    return res


# ───────────── Dibujos con Graphviz ─────────────
DOT = shutil.which('dot')


def _esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def grafo(estados, aristas, q0, finales, rank='LR', ancho=None, error=()):
    """aristas: lista de (origen, destino, rótulo). Los rótulos de la misma flecha se apilan. Devuelve el SVG."""
    if not DOT: raise SystemExit('Hace falta Graphviz (el comando dot): apt-get install graphviz')
    juntas = {}
    for o, d, r in aristas: juntas.setdefault((o, d), []).append(r)
    l = [f'digraph G {{ rankdir={rank}; bgcolor="transparent"; nodesep=0.35; ranksep=0.45; margin=0;',
         'node [shape=circle, fontname="DejaVu Sans", fontsize=12, width=0.42, fixedsize=false, color="#1e3a5f", penwidth=1.3];',
         'edge [fontname="DejaVu Sans", fontsize=10, color="#334155", arrowsize=0.7];',
         '__i [shape=point, width=0.01, style=invis];']
    for q in estados:
        forma = 'doublecircle' if q in finales else 'circle'
        extra = ', style=filled, fillcolor="#fee2e2", color="#b91c1c"' if q in error else ''
        l.append(f'"{_esc(q)}" [shape={forma}{extra}];')
    l.append(f'__i -> "{_esc(q0)}" [arrowsize=0.9];')
    for (o, d), rs in juntas.items():
        l.append(f'"{_esc(o)}" -> "{_esc(d)}" [label="{_esc(chr(10).join(rs))}"];')
    l.append('}')
    svg = subprocess.run([DOT, '-Tsvg'], input='\n'.join(l), capture_output=True, text=True, check=True).stdout
    svg = svg[svg.index('<svg'):]
    if ancho:
        svg = re.sub(r'<svg width="[\d.]+pt" height="[\d.]+pt"', lambda m: f'<svg style="max-width:{ancho}"', svg, count=1)
    else:
        svg = re.sub(r'<svg width="([\d.]+)pt" height="([\d.]+)pt"', lambda m: f'<svg style="width:min(100%,{float(m.group(1)) * 1.25:.0f}px)"', svg, count=1)
    return svg


# ───────────── Máquinas escritas en texto ─────────────
# Una línea por estado: «q1: 1/X,D->q2; 0/0,D; b/#,I->q3» (sin «->» se queda en el mismo estado).
# En MT y ALA cada ítem es lee/escribe,movimiento; en AP es lee,saca/pone (λ si no pone nada).
def _items(txt):
    for linea in txt.strip().split('\n'):
        q, resto = linea.split(':', 1)
        for it in resto.split(';'):
            it = it.strip()
            if it: yield q.strip(), it


def mt_de(txt, q0, A, blanco='b'):
    t = {}
    for q, it in _items(txt):
        mm = re.match(r'(\S+)/(\S+),([IDNP])\s*(?:->\s*(\S+))?$', it)
        if not mm: raise ValueError(it)
        s, e, mv, p = mm.groups()
        s = BL if s == blanco else s; e = BL if e == blanco else e
        if (q, s) in t: raise ValueError(f'{q} tiene dos transiciones con {s}')
        t[(q, s)] = (p or q, e, mv)
    return dict(q0=q0, A=set(A), t=t)


def ap_de(txt, q0, A):
    t = []
    for q, it in _items(txt):
        mm = re.match(r'(\S+?),(\S*)/(\S*?)\s*(?:->\s*(\S+))?$', it)
        if not mm: raise ValueError(it)
        a, saca, pone, p = mm.groups()
        t.append((q, a, saca, p or q, '' if pone == LAM else pone))
    return dict(q0=q0, A=set(A), t=t)


def asd_de(P, S, terminales):
    """Analizador sintáctico descendente de la cátedra: p –λ,#/#S→ q; en q, λ,A/α (α reflejada en la pila) y a,a/λ; q –λ,#/#→ r."""
    t = [('p', LAM, '#', 'q', '#' + S)]
    for A, alts in P.items():
        for a in alts: t.append(('q', LAM, A, 'q', a[::-1]))
    for a in terminales: t.append(('q', a, a, 'q', ''))
    t.append(('q', LAM, '#', 'r', '#'))
    return dict(q0='p', A={'r'}, t=t)


def asa_de(P, S, terminales):
    """Analizador sintáctico ascendente: en p, a,z/za (desplaza) y λ,α/A (reduce); p –λ,#S/#→ q."""
    t = [('p', a, '', 'p', a) for a in terminales]
    for A, alts in P.items():
        for a in alts: t.append(('p', LAM, a, 'p', A))
    t.append(('p', LAM, '#' + S, 'q', '#'))
    return dict(q0='p', A={'q'}, t=t)
