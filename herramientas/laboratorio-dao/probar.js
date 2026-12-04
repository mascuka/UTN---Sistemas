/* Prueba del laboratorio de DAO con los parciales y simulacros del repo: abre el 01-enunciado.zip de cada uno (en su
   carpeta, al lado de 02-solucion.zip) como lo hace la página (el enunciado, los CSV y los tests; si trae una
   solución adentro, la deja afuera), arma la solución y mira que cumpla las
   comprobaciones del test. Si hay python3 con pytest, además la corre de verdad (los tests y el main).
   También prueba los casos de casos-herramienta/ (una carpeta por ejercicio, con enunciado.txt, el CSV y el test): ahí
   salida-esperada.txt tiene los renglones que el main tiene que imprimir, sacados a mano del CSV, porque esos tests no
   prueban todo lo que pide el enunciado.
   Uso: node herramientas/laboratorio-dao/probar.js [--codigo] [--extra carpeta-con-casos-que-no-van-en-el-repo …] */
const fs = require('fs'), path = require('path'), os = require('os'), { spawnSync } = require('child_process');
const P = require('../laboratorio/proyecto.js'), D = require('./dao.js');
const DIR = path.join(__dirname, '../../material/desarrollo-de-aplicaciones-con-objetos/p1/parcial');
const CASOS = path.join(DIR, 'casos-herramienta');
// lo que tiene que pasar con cada ZIP (los que todavía no resuelve quedan anotados como tales); los casos, todos
// (la empresa de transporte trae el enunciado en PDF y sin tests: no se resuelve sola)
const ESPERADO = Object.fromEntries(['parcial-4k1-t2-equipajes', 'parcial-4k3-t2-envios', 'parcial-4k3-t3-transporte-de-pasajeros', 'recuperatorio-4k3-consumos-de-energia', 'recuperatorio-t2-reparaciones',
  'simulacro-la-fabrica', 'simulacro-hospital', 'simulacro-la-inmobiliaria', 'simulacro-el-supermercado'].map(n => [n, 'todo']));
const conPytest = spawnSync('python3', ['-m', 'pytest', '--version'], { encoding: 'utf8' }).status === 0;
const deco = b => P.decodificar(b);
let mal = 0;

async function deZip(z) {
  const a = await P.leerZip(fs.readFileSync(path.join(DIR, z, '01-enunciado.zip')));
  const sol = r => /soluci|resoluci|resuelt|propuesta|respuesta/i.test(r);
  const rutas = Object.keys(a).filter(r => !sol(r) && !/(^|\/)__MACOSX\//.test(r) && !/(^|\/)\._[^/]*$/.test(r));
  const enun = rutas.filter(r => /\.(md|txt)$/i.test(r) && !/(^|\/)(LEEME|LICENSE)[^/]*$/i.test(r)).sort((x, y) => /enunciado|consigna|readme/i.test(y) - /enunciado|consigna|readme/i.test(x))[0];
  const csvs = {}, tests = {};
  for (const r of rutas) if (/\.csv$/i.test(r)) csvs[r.split('/').pop()] = deco(a[r]);
  for (const r of rutas) if (/(^|\/)test[^/]*\.py$/i.test(r)) tests[r.split('/').pop()] = deco(a[r]);
  return { nombre: z, enunciado: enun ? deco(a[enun]) : null, csvs, tests, esperado: ESPERADO[z] };
}
function deCarpeta(n) {
  const d = path.join(CASOS, n), csvs = {}, tests = {};
  for (const f of fs.readdirSync(d)) {
    if (f.endsWith('.csv')) csvs[f] = fs.readFileSync(path.join(d, f), 'utf8');
    if (/^test.*\.py$/.test(f)) tests[f] = fs.readFileSync(path.join(d, f), 'utf8');
  }
  const sal = path.join(d, 'salida-esperada.txt');
  return { nombre: 'casos-herramienta/' + n, enunciado: fs.readFileSync(path.join(d, 'enunciado.txt'), 'utf8'), csvs, tests, esperado: 'todo',
    lineas: fs.existsSync(sal) ? fs.readFileSync(sal, 'utf8').split('\n').map(l => l.trim()).filter(Boolean) : [] };
}

(async () => {
  const casos = [];
  for (const z of fs.readdirSync(DIR).filter(f => fs.existsSync(path.join(DIR, f, '01-enunciado.zip'))).sort()) casos.push(await deZip(z));
  if (fs.existsSync(CASOS)) for (const n of fs.readdirSync(CASOS).sort()) if (fs.statSync(path.join(CASOS, n)).isDirectory()) casos.push(deCarpeta(n));
  // --extra <carpeta> [<carpeta> …]: casos que no van en el repo (los enunciados inventados para probar la lectura); todas las
  // carpetas que siguen, hasta la próxima opción
  const ie = process.argv.indexOf('--extra');
  if (ie > 0) for (let k = ie + 1; k < process.argv.length && !process.argv[k].startsWith('--'); k++) {
    const ex = path.resolve(process.argv[k]);
    for (const n of fs.readdirSync(ex).sort()) if (fs.statSync(path.join(ex, n)).isDirectory()) casos.push(deCarpeta(path.relative(CASOS, path.join(ex, n))));
  }
  for (const { nombre: z, enunciado, csvs, tests, esperado, lineas } of casos) {
    // un caso sin test (los enunciados inventados para probar que lee cualquiera de la misma onda): solo «sin test»
    const soloSinTest = enunciado && !Object.keys(tests).length && lineas && lineas.length;
    if (!soloSinTest && (!enunciado || !Object.keys(tests).length)) { console.log(`· ${z}: ${!enunciado ? 'sin enunciado en texto (es un PDF)' : 'no trae tests'}${esperado ? ' ✗ y debía andar' : ''}`); if (esperado) mal++; continue; }
    if (soloSinTest) console.log(`· ${z}: no trae test`);
    let r = { comprobacion: { ok: 0, total: 0 }, archivos: {} };
    if (!soloSinTest) try { r = D.resolver({ enunciado, csvs, tests }); } catch (e) { console.log(`✗ ${z}: el motor falló: ${e.message}`); mal++; continue; }
    const c = r.comprobacion, bien = soloSinTest || (c.total > 0 && c.ok === c.total);
    let py = '';
    if (conPytest && !soloSinTest) {
      const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dao-'));
      // los CSV van en la carpeta que dice el enunciado (data/), si dice una
      const dCsv = path.join(dir, r.carpetaCsv || '.');
      fs.mkdirSync(dCsv, { recursive: true });
      for (const [n, t] of Object.entries({ ...r.archivos, ...tests })) fs.writeFileSync(path.join(dir, n), t);
      for (const [n, t] of Object.entries(csvs)) fs.writeFileSync(path.join(dCsv, n), t);
      // como en Windows y Mac (no distinguen mayúsculas): el test de la empresa de transporte busca camion.py y el módulo es Camion.py
      for (const n of Object.keys(r.archivos)) if (n !== n.toLowerCase() && !r.archivos[n.toLowerCase()]) fs.writeFileSync(path.join(dir, n.toLowerCase()), r.archivos[n]);
      const pt = spawnSync('python3', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider'], { cwd: dir, encoding: 'utf8' });
      const mn = spawnSync('python3', [r.archivos['main.py'] ? 'main.py' : Object.keys(r.archivos)[0]], { cwd: dir, encoding: 'utf8' });
      // «Lo que muestra el main» de la página tiene que ser lo mismo que imprime el main de verdad
      const salida = (mn.stdout || '').split('\n').map(l => l.trim());
      // (el listado de cada objeto se compara por su primer renglón)
      const distintos = (r.resultados || []).filter(y => y.lista ? !(salida.includes(`${y.titulo}:`) && salida.includes(y.valor.split(' … ')[0])) : !salida.includes(`${y.titulo}: ${y.valor}`));
      // y en los casos, lo que tiene que dar (sacado a mano)
      const faltan = (lineas || []).filter(l => !salida.includes(l));
      py = ` · pytest: ${(pt.stdout.match(/\d+ (?:passed|failed)[^\n]*?(?= in )/g) || ['?']).pop()}${mn.status ? ' · el main falla' : ''}${r.resultados ? (distintos.length ? ' · lo que muestra la página no es lo del main: ' + distintos.map(y => y.titulo).join(', ') : ' · la página muestra lo mismo que el main') : ''}`
        + (lineas && lineas.length ? (faltan.length ? `\n    ✗ el main no da lo esperado: ${faltan.join(' | ')}` : ' · da lo esperado') : '');
      if (esperado && (pt.status || mn.status || distintos.length || faltan.length)) mal++;
      fs.rmSync(dir, { recursive: true, force: true });
    }
    if (esperado && !bien) mal++;
    let lineaSinTest = '';
    // sin test (el botón «Generar sin test»): con el enunciado y el CSV solos tiene que dar lo mismo (los casos con
    // salida-esperada-sin-test.txt usan esa, porque sin test los métodos se llaman como dice el enunciado)
    if (conPytest && lineas && lineas.length) {
      const st = D.resolver({ enunciado, csvs, tests: {}, sinTest: true }), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dao-st-'));
      fs.mkdirSync(path.join(dir, st.carpetaCsv || '.'), { recursive: true });
      for (const [n, t] of Object.entries(st.archivos)) fs.writeFileSync(path.join(dir, n), t);
      for (const [n, t] of Object.entries(csvs)) fs.writeFileSync(path.join(dir, st.carpetaCsv || '.', n), t);
      const mn = spawnSync('python3', [st.archivos['main.py'] ? 'main.py' : Object.keys(st.archivos)[0] || 'x.py'], { cwd: dir, encoding: 'utf8' });
      const sal = (mn.stdout || '').split('\n').map(l => l.trim()), fsin = path.join(CASOS, z.replace(/^casos-herramienta\//, ''), 'salida-esperada-sin-test.txt');
      const esp = fs.existsSync(fsin) ? fs.readFileSync(fsin, 'utf8').split('\n').map(l => l.trim()).filter(Boolean) : lineas;
      const faltan = esp.filter(l => !sal.includes(l));
      if (mn.status || faltan.length) mal++;
      lineaSinTest = `  ${mn.status || faltan.length ? '✗' : '✓'} sin test: ${mn.status ? 'el main falla: ' + (mn.stderr || '').trim().split('\n').pop() : faltan.length ? 'no da: ' + faltan.join(' | ') : 'da lo esperado'}`;
      fs.rmSync(dir, { recursive: true, force: true });
    }
    if (!soloSinTest) console.log(`${bien ? '✓' : esperado ? '✗' : '·'} ${z}: cumple ${c.ok}/${c.total} comprobaciones del test${py}${!esperado ? ' (todavía no se resuelve solo)' : ''}`);
    if (lineaSinTest) console.log(lineaSinTest);
    if (process.argv.includes('--codigo')) for (const [n, t] of Object.entries(r.archivos)) console.log(`\n----- ${n}\n${t}`);
  }
  console.log(mal ? `\n${mal} problemas` : '\n✓ Los parciales que tiene que resolver, resueltos');
  process.exitCode = mal ? 1 : 0;
})();
