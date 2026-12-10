// Controla los ejercicios de la Práctica de diagramas de secuencia: cada solución pasa su corrector, el diagrama vacío no,
// las líneas de vida de cada mensaje existen en el ejercicio, los fragmentos cierran y los nombres de la solución
// cumplen sus propias expresiones. Uso: node validar.js datos.json
const fs = require('fs');
const C = require('./corrector.js');
const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let mal = 0;
const err = (e, t) => { mal++; console.error(`✗ ${e.id}: ${t}`); };
for (const e of d.ejercicios) {
  const ids = new Set(e.vidas.map(v => v[0]));
  for (const f of e.sol) if (f.t === 'm' && (!ids.has(f.d) || !ids.has(f.h))) err(e, `${f.n}: línea de vida que no está (${f.d} → ${f.h})`);
  for (const f of e.sol) if (f.t === 'm' && !C.nombreOk(f, f)) err(e, `${f.n} no cumple sus propios nombres`);
  if (C.estructura(e.sol).length) err(e, 'los fragmentos no cierran');
  if (!d.casos[e.caso]) err(e, 'caso inexistente');
  if (e.pasos.some(p => p < 1 || p > d.casos[e.caso].pasos.length)) err(e, 'paso fuera del caso de uso');
  const r = C.corregir(e.sol.map(f => (f.t === 'm' ? { t: 'm', d: f.d, h: f.h, n: f.n } : f)), e.sol, e.vidas);
  if (!r.resuelto) err(e, 'la solución no pasa: ' + JSON.stringify(r.notas.slice(0, 3)));
  const sinOpc = e.sol.filter(f => !f.opc).map(f => (f.t === 'm' ? { t: 'm', d: f.d, h: f.h, n: f.n } : f));
  if (!C.corregir(sinOpc, e.sol, e.vidas).resuelto) err(e, 'sin los mensajes opcionales no pasa');
  if (C.corregir([], e.sol, e.vidas).resuelto) err(e, 'el diagrama vacío pasa');
  // Un nombre con otro verbo no pasa (por ejemplo, getX en lugar de esX)
  const m = e.sol.find(f => f.t === 'm' && !f.opc && /^\*?es/.test(f.n));
  if (m) {
    const otro = e.sol.map(f => (f === m ? { t: 'm', d: f.d, h: f.h, n: 'getNada()' } : f.t === 'm' ? { t: 'm', d: f.d, h: f.h, n: f.n } : f));
    if (C.corregir(otro, e.sol, e.vidas).resuelto) err(e, 'acepta cualquier nombre en ' + m.n);
  }
}
for (const b of d.basico) for (const f of b.filas) if (f.t === 'm' && !b.vidas.some(v => v[0] === f.d)) { mal++; console.error('✗ básico ' + b.id); }
if (mal) process.exit(1);
console.log(`OK: ${d.ejercicios.length} ejercicios y ${d.basico.length} partes de lo básico`);
