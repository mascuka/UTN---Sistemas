# Ayudas para armar los ejercicios de práctica de DDS (practica/dds-p1 y practica/dds-p2).
# Un ejercicio de código de backend lleva "pruebas": la página corre los archivos con el Node de práctica
# (practica/node/node.js) y le hace esos pedidos. Los de frontend (fetch, React) se revisan con expresiones regulares.
import json, re

def marcar(codigo):
    """Las líneas que terminan en «⟦n⟧» se marcan con el número n de la lista "consta". Devuelve (código, marcas)."""
    lineas, marcas = [], []
    for i, l in enumerate(codigo.strip("\n").split("\n"), 1):
        m = re.search(r"\s*⟦(\d+)⟧\s*$", l)
        if m:
            n = int(m.group(1))
            l = l[:m.start()]
            if marcas and marcas[-1][0] == n and marcas[-1][2] == i - 1:
                marcas[-1][2] = i
            else:
                marcas.append([n, i, i])
        lineas.append(l)
    return "\n".join(lineas), marcas

def ejemplo(archivo, origen, codigo):
    c, m = marcar(codigo)
    return {"archivo": archivo, "origen": origen, "codigo": c, "marcas": m}

def arch(nombre, inicial, solucion=None, ro=False):
    a = {"nombre": nombre, "inicial": inicial.lstrip("\n")}
    if ro:
        a["soloLectura"] = True
    else:
        a["solucion"] = (solucion if solucion is not None else inicial).lstrip("\n")
    return a

def ro(nombre, texto):
    return arch(nombre, texto, ro=True)

def chk(regex, ok, error, tipo="contiene", archivo=None, **k):
    c = {"tipo": tipo, "regex": regex, "ok": ok, "error": error}
    if archivo:
        c["archivo"] = archivo
    c.update(k)
    return c

def get(url, ok=None, error=None, **espera):
    return prueba("GET", url, None, ok, error, **espera)

def prueba(metodo, url, body=None, ok=None, error=None, **espera):
    p = {"metodo": metodo, "url": url}
    if body is not None:
        p["body"] = body
    p["espera"] = espera
    if ok:
        p["ok"] = ok
    if error:
        p["error"] = error
    return p

def guardar(ruta, grupo, partes):
    for n, pa in enumerate(partes, 1):
        pa["n"] = n
        for e in pa["ejercicios"]:
            e["parte"] = n
    with open(ruta, "w", encoding="utf8") as f:
        json.dump({"grupo": grupo, "partes": partes}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(ruta, sum(len(p["ejercicios"]) for p in partes), "ejercicios")
