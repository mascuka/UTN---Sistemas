/* Valida los datos de «Teoría jugando» antes de armar (lo corre armar.py): que cada juego tenga lo que necesita,
   que las respuestas no se repitan, que «Escribilo» acepte su propia respuesta (y sin tildes) y que el mapa no tenga
   cuadros vacíos intercambiables ni encimados. Uso: node validar.js datos.json */
'use strict';
const fs = require('fs'), path = require('path');
const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
global.window = { DST_DATOS: d };
eval(fs.readFileSync(path.join(__dirname, 'dibujos.js'), 'utf8'));
eval(fs.readFileSync(path.join(__dirname, 'filminas.js'), 'utf8'));
eval(fs.readFileSync(path.join(__dirname, 'app.js'), 'utf8'));
const T = window.DsiTeoria, ICO = new Set(T._ico), ICONOS = new Set(T._iconos);
const errores = [];
const mal = (donde, que) => errores.push(`${donde}: ${que}`);
const sinHtml = s => String(s).replace(/<[^>]+>/g, '').replace(/@\{\w+\}/g, '').trim();
const unicos = a => new Set(a).size === a.length;
const COLORES = new Set(['teal', 'violeta', 'azul', 'naranja', 'verde', 'rosa']);
const TIPOS = new Set(['quien', 'escribir', 'unir', 'clasificar', 'ordenar', 'vf', 'caso', 'memoria', 'completar', 'mapa']);
function tokens(donde, s) { for (const m of String(s).matchAll(/@\{(\w+)\}/g)) if (!ICO.has(m[1])) mal(donde, `dibujito desconocido @{${m[1]}}`); }
function todo(donde, x) { if (typeof x === 'string') tokens(donde, x); else if (Array.isArray(x)) x.forEach(y => todo(donde, y)); else if (x && typeof x === 'object') Object.values(x).forEach(y => todo(donde, y)); }

const idsJ = new Set(); let nT = 0, nJ = 0;
if (!unicos(d.temas.map(t => t.id))) mal('temas', 'ids repetidos');
for (const t of d.temas) {
  const w = `tema ${t.id}`;
  if (!COLORES.has(t.color)) mal(w, 'color desconocido');
  if (!ICONOS.has(t.ico)) mal(w, 'ícono desconocido');
  if (t.tarjetas.length < 5) mal(w, 'pocas tarjetas');
  if (!unicos(t.tarjetas.map(x => x.id))) mal(w, 'tarjetas con id repetido');
  t.tarjetas.forEach(x => { if (!x.nombre || !x.que) mal(`${w}/${x.id}`, 'falta nombre o qué es'); if (x.ico && !ICO.has(x.ico)) mal(`${w}/${x.id}`, 'dibujito desconocido'); todo(`${w}/${x.id}`, x); });
  nT += t.tarjetas.length;
  if (t.juegos.length < 4) mal(w, 'pocos juegos');
  for (const j of t.juegos) {
    const v = `juego ${j.id}`; nJ++;
    if (idsJ.has(j.id)) mal(v, 'id repetido'); idsJ.add(j.id);
    if (!TIPOS.has(j.tipo)) { mal(v, 'tipo desconocido'); continue; }
    if (!j.titulo || !j.consigna) mal(v, 'falta título o consigna');
    todo(v, j);
    if (j.tipo === 'quien') {
      if (j.items.length < 4) mal(v, 'menos de 4');
      if (!unicos(j.items.map(x => x.r))) mal(v, 'respuestas repetidas');
      if (new Set([...j.items.map(x => x.r), ...(j.distr || []).map(x => x[0])]).size < 4) mal(v, 'no alcanzan las opciones');
      j.items.forEach(x => { if (x.pistas.length < 2 || x.pistas.length > 3) mal(v, `${x.r}: tiene que tener 2 o 3 pistas`); if (x.pistas.some(p => sinHtml(p).toLowerCase().includes(sinHtml(x.r).toLowerCase()))) mal(v, `${x.r}: una pista dice la respuesta`); });
    }
    if (j.tipo === 'escribir') {
      if (j.items.length < 4) mal(v, 'menos de 4');
      j.items.forEach(x => {
        const sin = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');
        for (const r of [x.r, ...x.alt, x.r.toLowerCase(), sin(x.r), ' ' + x.r.toUpperCase() + '. ']) if (T._comparar(r, x) !== 'ok') mal(v, `«${r}» no se acepta para ${x.r}`);
        if (x.r.length >= 6 && T._comparar(x.r.slice(0, -1), x) === 'mal') mal(v, `un error de tipeo en ${x.r} no se acepta`);
        if (T._comparar('cualquier cosa', x) !== 'mal') mal(v, `se acepta cualquier cosa para ${x.r}`);
        j.items.filter(y => y !== x).forEach(y => { if (T._comparar(y.r, x) !== 'mal') mal(v, `«${y.r}» se acepta para ${x.r}`); });
      });
    }
    if (j.tipo === 'unir') {
      if (j.pares.length < 3 || j.pares.length > 7) mal(v, 'entre 3 y 7 pares');
      if (!unicos(j.pares.map(p => p[0])) || !unicos(j.pares.map(p => p[1]))) mal(v, 'textos repetidos');
    }
    if (j.tipo === 'clasificar') {
      if (j.cajas.length < 2) mal(v, 'menos de 2 cajas');
      if (j.items.length < 5) mal(v, 'pocas fichas');
      if (!unicos(j.items.map(x => x[0]))) mal(v, 'fichas repetidas');
      j.items.forEach(x => { if (!(x[1] >= 0 && x[1] < j.cajas.length)) mal(v, `${x[0]}: caja fuera de rango`); });
      j.cajas.forEach((c, k) => { if (!j.items.some(x => x[1] === k)) mal(v, `la caja ${sinHtml(c)} queda vacía`); });
    }
    if (j.tipo === 'ordenar') {
      if (!j.rondas.length) mal(v, 'sin rondas');
      j.rondas.forEach(r => { if (r.items.length < 3) mal(v, `${r.t}: menos de 3`); if (!unicos(r.items)) mal(v, `${r.t}: repetidos`); });
    }
    if (j.tipo === 'vf') {
      if (j.items.length < 8) mal(v, 'menos de 8');
      if (!j.items.some(x => x[1] === true) || !j.items.some(x => x[1] === false)) mal(v, 'tiene que haber verdaderas y falsas');
      if (!unicos(j.items.map(x => x[0]))) mal(v, 'afirmaciones repetidas');
    }
    if (j.tipo === 'caso') {
      if (j.items.length < 4) mal(v, 'menos de 4');
      j.items.forEach(x => {
        if (x.op.length < 2 || !unicos(x.op)) mal(v, `${x.q}: opciones repetidas o pocas`);
        const rs = Array.isArray(x.r) ? x.r : [x.r];
        if (!rs.length || !unicos(rs) || rs.some(k => !(k >= 0 && k < x.op.length))) mal(v, `${x.q}: respuesta fuera de rango`);
        if (Array.isArray(x.r) && x.r.length === x.op.length) mal(v, `${x.q}: todas son correctas`);
      });
    }
    if (j.tipo === 'memoria') {
      if (j.pares.length < 4 || j.pares.length > 8) mal(v, 'entre 4 y 8 pares');
      if (!unicos(j.pares.flat())) mal(v, 'cartas repetidas');
      j.pares.flat().forEach(s => { if (sinHtml(s).length > 60) mal(v, `carta muy larga: ${s}`); });
    }
    if (j.tipo === 'completar') {
      j.items.forEach(x => {
        const hs = [...x.t.matchAll(/\[\[(.+?)\]\]/g)].map(m => m[1]);
        if (!hs.length) mal(v, `${x.t}: sin huecos`);
        if (!unicos(hs)) mal(v, `${x.t}: huecos repetidos`);
        if (x.extra.some(e => hs.includes(e))) mal(v, `${x.t}: una ficha de más es una respuesta`);
      });
    }
    if (j.tipo === 'mapa') {
      const W = j.ancho || 1000, H = j.alto || 500, nw = j.nodo_w || 150, ids = j.nodos.map(n => n[0]);
      if (!unicos(ids)) mal(v, 'nodos repetidos');
      const ocultos = j.nodos.filter(n => n[4]);
      if (ocultos.length < 2) mal(v, 'menos de 2 cuadros vacíos');
      if (!unicos(ocultos.map(n => n[1]))) mal(v, 'cuadros vacíos con el mismo texto');
      if ((j.extra || []).some(e => ocultos.some(n => n[1] === e))) mal(v, 'una ficha de más es una respuesta');
      j.aristas.forEach(a => { if (!ids.includes(a[0]) || !ids.includes(a[1])) mal(v, `arista ${a} con un nodo que no existe`); if (a.length > 3 && !(a[3] > 0 && a[3] < 1)) mal(v, `arista ${a}: la posición de la etiqueta va entre 0 y 1`); });
      const firma = id => j.aristas.filter(a => a[0] === id || a[1] === id).map(a => a[0] === id ? `>${a[1]}:${a[2]}` : `<${a[0]}:${a[2]}`).sort().join('|');
      ocultos.forEach((n, k) => ocultos.slice(k + 1).forEach(m => { if (firma(n[0]) === firma(m[0])) mal(v, `${n[1]} y ${m[1]} son intercambiables`); }));
      j.nodos.forEach(n => { if (n[2] - nw / 2 < 0 || n[2] + nw / 2 > W || n[3] < 15 || n[3] > H - 15) mal(v, `${n[1]} se sale del lienzo`); });
      j.nodos.forEach((n, k) => j.nodos.slice(k + 1).forEach(m => { if (Math.abs(n[2] - m[2]) < nw + 8 && Math.abs(n[3] - m[3]) < 62) mal(v, `${n[1]} y ${m[1]} se enciman`); }));
      if (!j.nodos.every(n => j.aristas.some(a => a[0] === n[0] || a[1] === n[0]))) mal(v, 'hay un nodo suelto');
    }
  }
}
// dibujos: cada uno es de una tarjeta que existe y se dibuja sin errores
const claves = new Set(d.temas.flatMap(t => t.tarjetas.map(x => t.id + '/' + x.id)));
let nD = 0;
for (const [k, f] of Object.entries(T._dib)) {
  if (!claves.has(k)) { mal('dibujo ' + k, 'no hay una tarjeta con esa clave'); continue; }
  try { const r = f(); if (!/^<svg[\s\S]*<\/svg>$/.test(r.svg) || !(r.h > 0)) mal('dibujo ' + k, 'no devuelve un SVG'); if (/NaN|undefined/.test(r.svg)) mal('dibujo ' + k, 'tiene NaN o undefined'); nD++; }
  catch (e) { mal('dibujo ' + k, e.message); }
}
// filminas: los pasos, lo que aparece en cada uno, lo que se espera y los juegos que abren
const FIL = T._fil, ESPERAS = ['voltear', 'pregunta', 'clasif', 'accion'];
let nF = 0;
FIL.pilares.concat(FIL.final ? [FIL.final] : []).forEach(p => (p.sueltos || []).forEach(t => { if (!d.temas.some(x => x.id === t)) mal('pilar ' + p.id, 'tema suelto inexistente ' + t); }));
for (const [id, dk] of Object.entries(FIL.decks)) {
  if (!FIL.pilares.some(p => p.id === id) && !(FIL.final && FIL.final.id === id)) mal('filminas ' + id, 'no es un pilar');
  dk.slides.forEach((sl, k) => {
    const w = `filmina ${id}/${k + 1}`, n = sl.pasos.length; let h = '';
    try { h = sl.h(); } catch (e) { return mal(w, e.message); }
    nF++;
    if (!n) mal(w, 'sin pasos');
    const ps = [...h.matchAll(/data-p="(\d+)"/g)].map(m => +m[1]);
    if (ps.some(x => x < 1 || x > n)) mal(w, `aparece algo en un paso fuera de 1..${n}`);
    [...h.matchAll(/data-p="(\d+)"[^>]*data-hasta="(\d+)"/g)].forEach(m => { if (+m[2] < +m[1]) mal(w, 'data-hasta antes que data-p'); });
    sl.pasos.forEach((x, i) => {
      if (typeof x !== 'string' && (!x || !x.d)) mal(w, `paso ${i + 1} sin subtítulo`);
      const e = typeof x === 'object' ? x.espera : null; if (!e) return;
      if (!ESPERAS.includes(e)) mal(w, 'espera desconocida: ' + e);
      if (e === 'voltear' && !/fl-carta/.test(h)) mal(w, 'espera voltear sin tarjetas');
      if (e === 'pregunta' && !/fl-preg/.test(h)) mal(w, 'espera pregunta sin pregunta');
      if (e === 'clasif' && !/fl-clasif/.test(h)) mal(w, 'espera clasif sin fichas');
      if (e === 'accion') { const acc = [...h.matchAll(/data-acc="(\w+)"/g)].map(m => m[1]); if (!acc.length || acc.some(a => !(sl.acciones || {})[a])) mal(w, 'espera accion sin su acción'); }
    });
    [...h.matchAll(/data-a="fl-juego" data-id="([\w-]+)"/g)].forEach(m => { if (!idsJ.has(m[1])) mal(w, 'juego inexistente ' + m[1]); });
    [...h.matchAll(/<div class="fl-preg" data-ok="(\d+)">([\s\S]*?)<p class="fl-ex">/g)].forEach(m => { const ops = (m[2].match(/class="fl-op"/g) || []).length; if (+m[1] >= ops) mal(w, 'la respuesta de una pregunta no está entre las opciones'); });
    if (/undefined|NaN/.test(h)) mal(w, 'tiene undefined o NaN');
    const ab = (h.match(/<div\b/g) || []).length, ci = (h.match(/<\/div>/g) || []).length; if (ab !== ci) mal(w, `divs desparejos (${ab} abren, ${ci} cierran)`);
    const sa = (h.match(/<span\b/g) || []).length, sc = (h.match(/<\/span>/g) || []).length; if (sa !== sc) mal(w, `spans desparejos (${sa}/${sc})`);
  });
}
if (errores.length) { console.log(errores.join('\n')); process.exit(1); }
console.log(`OK: ${d.temas.length} temas, ${nT} tarjetas (${nD} con dibujo), ${nJ} juegos, ${nF} filminas.`);
