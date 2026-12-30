// Revisa los ejercicios de práctica de DDS con las mismas funciones que usa la página (sacadas de index.html):
// - la solución de cada ejercicio pasa todas sus pruebas (corrida con practica/node/node.js) y todos sus checks;
// - el código inicial NO las pasa todas (si no, el ejercicio no pide nada).
//   node herramientas/dds/probar_practica.js [practica/dds-p1/ejercicios.json ...]
const fs = require('fs'), path = require('path');
const RAIZ = path.join(__dirname, '..', '..');
const html = fs.readFileSync(path.join(RAIZ, 'index.html'), 'utf8');
const sacar = nombre => {
  const i = html.indexOf(`function ${nombre}(`);
  if (i < 0) throw new Error('No está ' + nombre);
  let j = html.indexOf('{', i), n = 0;
  for (; j < html.length; j++) { if (html[j] === '{') n++; else if (html[j] === '}' && !--n) break; }
  return html.slice(i, j + 1);
};
const fn = new Function(['sinComentarios', 'verificarEjp', 'compararPrueba'].map(sacar).join('\n') + '\nreturn { sinComentarios, verificarEjp, compararPrueba };')();
const M = require(path.join(RAIZ, 'practica', 'node', 'node.js'));

const textos = (ej, cual) => Object.fromEntries((ej.archivos || []).map(a => [a.nombre, a.soloLectura ? a.inicial : a[cual]]));
const editables = (ej, cual) => Object.fromEntries((ej.archivos || []).filter(a => !a.soloLectura).map(a => [a.nombre, a[cual]]));
async function revisar(ej, cual) {
  const res = [];
  if (ej.pruebas) {
    const r = await M.correr(textos(ej, cual), ej.principal || ej.archivos[0].nombre, ej.pruebas.map(p => ({ metodo: p.metodo, url: p.url, body: p.body })));
    if (r.error) res.push({ ok: false, msg: 'Error: ' + r.error.msg + (r.error.linea ? ` (línea ${r.error.linea} de ${r.error.archivo})` : '') });
    ej.pruebas.forEach((p, i) => res.push(fn.compararPrueba(p, r.respuestas[i])));
  }
  if ((ej.checks || []).length) {
    const t = editables(ej, cual);
    res.push(...fn.verificarEjp(k => fn.sinComentarios(k.archivo ? t[k.archivo] ?? '' : Object.values(t).join('\n')), ej.checks));
  }
  return res;
}
(async () => {
  const archivos = process.argv.slice(2).length ? process.argv.slice(2) : ['practica/dds-p1/ejercicios.json', 'practica/dds-p2/ejercicios.json'].filter(f => fs.existsSync(path.join(RAIZ, f)));
  let mal = 0, total = 0;
  for (const f of archivos) {
    const d = JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
    for (const pa of d.partes) for (const ej of pa.ejercicios) {
      if (ej.tipo !== 'codigo') continue;
      total++;
      const sol = await revisar(ej, 'solucion'), ini = await revisar(ej, 'inicial');
      const fallas = sol.filter(x => !x.ok);
      const pide = ini.filter(x => !x.ok).length;
      if (fallas.length || !pide) mal++;
      console.log(`${fallas.length || !pide ? '✗' : '✓'} ${ej.id} ${ej.titulo}: solución ${sol.length - fallas.length}/${sol.length}, inicial falla ${pide}/${ini.length}`);
      fallas.forEach(x => console.log('    solución:', x.msg));
      if (process.env.VER) ini.forEach(x => console.log('    inicial:', x.ok ? 'ok ' : 'MAL', x.msg));
    }
  }
  console.log(mal ? `${mal} de ${total} con problemas` : `Los ${total} ejercicios de código están bien`);
  process.exitCode = mal ? 1 : 0;
})();
