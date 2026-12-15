// Controla los ejercicios de la Práctica de máquinas de estado: cada solución pasa su corrector (en las tres partes),
// la máquina vacía no, sin una transición obligatoria no, con un estado mal nombrado no, y los nombres de la solución
// se aparean consigo mismos. Uso: node validar.js datos.json
const fs = require('fs');
const C = require('./corrector.js');
const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let mal = 0;
const err = (e, t) => { mal++; console.error(`✗ ${e.id}: ${t}`); };
for (const e of d.ejercicios) {
  const c = d.casos[e.caso];
  if (!c) { err(e, 'caso inexistente'); continue; }
  const sol = c.m, ids = new Set(sol.nodos.map(n => n.id));
  for (const t of sol.trans) if (!ids.has(t.d) || !ids.has(t.h)) err(e, `transición con un nodo que no está (${t.d} → ${t.h})`);
  for (const t of sol.trans) if (t.ok && !C.dice(t.ev, t.ok)) err(e, `«${t.ev}» no cumple su propia expresión ${t.ok}`);
  const todo = C.comoItems(sol);
  const r = C.corregir(todo, sol, e.parte);
  if (!r.resuelto || r.bien !== r.total) err(e, 'la solución no pasa: ' + JSON.stringify(r.notas.slice(0, 3)));
  const sinOpc = C.comoItems(sol, t => !t.opc);
  if (!C.corregir(sinOpc, sol, e.parte).resuelto) err(e, 'sin las autotransiciones no pasa');
  if (C.corregir([], sol, e.parte).resuelto) err(e, 'la máquina vacía pasa');
  if (e.parte !== 'estados') {
    const k = sol.trans.findIndex(t => t.ok && !t.opc);
    if (C.corregir(C.comoItems(sol, t => t !== sol.trans[k]), sol, e.parte).resuelto) err(e, 'pasa sin una transición obligatoria');
    // el texto con otro caso de uso y otro método queda en amarillo (no en verde)
    const otro = todo.map(x => (x.t === 'tr' && x.id === 's' + k ? Object.assign({}, x, { ev: 'Hacer algo /nada()' }) : x));
    if (C.corregir(otro, sol, e.parte).marcas['s' + k] !== 'nombre') err(e, 'acepta cualquier texto en ' + sol.trans[k].ev);
  }
  if (e.parte !== 'transiciones') {
    const est = todo.find(x => x.t === 'e');
    const raro = todo.map(x => (x === est ? Object.assign({}, x, { n: 'Cualquiera' }) : x));
    if (C.corregir(raro, sol, e.parte).resuelto) err(e, 'pasa con un estado mal nombrado');
  }
  // cada estado se aparea solo con el suyo
  for (const n of sol.nodos.filter(x => x.t === 'e')) {
    const otros = sol.nodos.filter(x => x.t === 'e' && x !== n && C.mismoEstado(n.n, x));
    if (otros.length) err(e, `«${n.n}» también se confunde con ${otros.map(o => o.n).join(', ')}`);
  }
}
for (const b of d.basico) { const ids = new Set(b.m.nodos.map(n => n.id)); for (const t of b.m.trans) if (!ids.has(t.d) || !ids.has(t.h)) { mal++; console.error('✗ básico ' + b.id); } }
if (mal) process.exit(1);
console.log(`OK: ${d.ejercicios.length} ejercicios y ${d.basico.length} partes de lo básico`);
