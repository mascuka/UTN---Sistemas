/* Corrector de máquinas de estado (DSI). Lo usan la práctica (maquina.js) y validar.js.
 *
 * Lo que arma el alumno es una lista de ítems:
 *   { t: 'e', id, n, x, y }        estado
 *   { t: 'i', id, x, y }           estado inicial (círculo negro)
 *   { t: 'f', id, x, y }           estado final
 *   { t: 'tr', id, d, h, ev }      transición del nodo d al h, con su texto (evento [condición] /método())
 * La solución es la del caso (ejercicios.py): { nodos, trans }, donde cada estado trae alt (otros nombres aceptados)
 * y cada transición normal trae ok (lo que tiene que decir el texto), guarda, opc y por.
 *
 * corregir(items, sol, parte) con parte 'estados' (estados, inicial y finales), 'transiciones' (solo las transiciones
 * entre estados) o 'completa'. Devuelve { resuelto, bien, total, notas: [{ tipo, txt, ref }], marcas: { id: clase } }.
 */
(function (raiz, fabrica) {
  if (typeof module === 'object' && module.exports) module.exports = fabrica();
  else raiz.CorrectorMaquina = fabrica();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const sinAcentos = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '');
  const VACIAS = new Set(['de', 'del', 'la', 'el', 'los', 'las', 'un', 'una', 'en', 'con', 'para', 'por', 'al', 'a', 'o', 'y']);
  const slug = s => sinAcentos(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  /** «PendienteDeAcreditación» → ['pendiente', 'de', 'acreditacion'] */
  const palabras = s => sinAcentos(s).replace(/([a-z0-9])([A-Z])/g, '$1 $2').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
  /** Sin palabras vacías y sin la terminación (masculino, femenino, plural): «Pagadas» y «Pagado» → «pagad» */
  const nucleo = s => palabras(s).filter(w => !VACIAS.has(w)).map(w => w.length > 4 ? w.replace(/(es|os|as|s|o|a|e)$/, '') : w).join('');
  const claves = s => new Set([slug(s), nucleo(s)].filter(Boolean));

  function mismoEstado(nombre, e) {
    const u = claves(nombre);
    if (!u.size) return false;
    return [e.n].concat(e.alt || []).some(x => [...claves(x)].some(k => u.has(k)));
  }
  /** El texto de una transición, en dos formas: con espacios entre palabras y todo junto */
  const formas = t => { const p = palabras(t).join(' '); return [p, p.replace(/ /g, '')]; };
  const dice = (ev, re) => { if (!re) return true; const r = new RegExp(re, 'i'); return formas(ev).some(f => r.test(f)); };
  const conCondicion = ev => /\[[^\]]*[a-z0-9][^\]]*\]/i.test(sinAcentos(ev));
  const corto = ev => String(ev || '').replace(/\s*\n\s*/g, ' ').trim();

  function corregir(items, sol, parte) {
    parte = parte || 'completa';
    const notas = [], marcas = {};
    const nota = (tipo, txt, ref) => notas.push({ tipo, txt, ref: ref == null ? null : ref });
    const est = sol.nodos.filter(n => n.t === 'e');
    const nomSol = id => (est.find(n => n.id === id) || {}).n || id;
    const uEst = items.filter(x => x.t === 'e'), uIni = items.filter(x => x.t === 'i'), uFin = items.filter(x => x.t === 'f');
    const uTr = items.filter(x => x.t === 'tr');
    const porId = {}; items.forEach(x => { porId[x.id] = x; });
    const nomU = id => { const x = porId[id]; return x ? (x.t === 'e' ? x.n || 'sin nombre' : x.t === 'i' ? 'el inicial' : 'el final') : '?'; };
    let bien = 0, total = 0;

    // 1. Los estados: cada uno del alumno se aparea con uno de la solución por el nombre
    const mapa = {}, tomado = {};
    uEst.forEach(u => {
      if (!String(u.n || '').trim()) return;
      const e = est.find(x => !tomado[x.id] && mismoEstado(u.n, x));
      if (e) { mapa[u.id] = e.id; tomado[e.id] = u.id; }
    });
    uIni.forEach(u => { mapa[u.id] = 'I'; });
    uFin.forEach(u => { mapa[u.id] = 'F'; });
    const verEstados = parte !== 'transiciones';
    if (verEstados) {
      total += est.length;
      uEst.forEach(u => {
        if (!String(u.n || '').trim()) { marcas[u.id] = 'mal'; nota('mal', 'Hay un estado sin nombre: doble clic para escribirlo.', u.id); return; }
        if (mapa[u.id]) { marcas[u.id] = 'ok'; bien++; return; }
        marcas[u.id] = 'sobra';
        const rep = est.find(x => mismoEstado(u.n, x));
        nota('sobra', rep ? `«${u.n}» repite el estado «${rep.n}».` : `«${u.n}» no sale de las reglas de esta clase (o se llama distinto). Buscá las palabras en negrita.`, u.id);
      });
      est.filter(e => !tomado[e.id]).forEach(e => nota('falta', `Falta un estado. ${e.por || ''}`.trim(), null));
    }

    // 2. El inicial y los finales
    const tipoSol = id => (sol.nodos.find(n => n.id === id) || {}).t;
    const solIni = sol.trans.find(t => tipoSol(t.d) === 'i');
    const solFin = sol.trans.filter(t => tipoSol(t.h) === 'f').map(t => t.d);
    if (verEstados) {
      total += 1 + solFin.length;
      const deIni = uTr.filter(t => mapa[t.d] === 'I');
      if (!uIni.length) nota('falta', `Falta el estado inicial (el círculo negro), con su flecha al primer estado${tomado[solIni.h] ? `: «${porId[tomado[solIni.h]].n}»` : ''}.`, null);
      else if (!deIni.length) { nota('falta', 'El estado inicial no tiene flecha: arrastrá desde su puntito hasta el primer estado.', uIni[0].id); marcas[uIni[0].id] = 'mal'; }
      else {
        const buena = deIni.find(t => mapa[t.h] === solIni.h);
        deIni.forEach(t => {
          if (t === buena) {
            marcas[t.id] = /new/i.test(slug(t.ev)) ? 'ok' : 'nombre'; bien++;
            if (marcas[t.id] === 'nombre') nota('nombre', `La flecha del inicial lleva el caso de uso que crea el objeto y /new(): algo como «${corto(solIni.ev)}».`, t.id);
          } else { marcas[t.id] = 'mal'; nota('mal', `El primer estado no es «${nomU(t.h)}»: al crearse, el objeto queda en «${tomado[solIni.h] ? porId[tomado[solIni.h]].n : nomSol(solIni.h)}».`, t.id); }
        });
        if (!buena && tomado[solIni.h]) nota('falta', `El inicial va a «${porId[tomado[solIni.h]].n}».`, null);
      }
      if (uIni.length > 1) nota('aviso', 'Alcanza con un solo estado inicial.', uIni[1].id);
      const aFin = uTr.filter(t => mapa[t.h] === 'F');
      solFin.forEach(s => {
        const t = aFin.find(x => mapa[x.d] === s);
        if (t) { marcas[t.id] = 'ok'; bien++; }
        else nota('falta', tomado[s] ? `«${porId[tomado[s]].n}» es final: de ahí no se sale. Va con una flecha a un estado final.` : 'Falta la flecha de un estado final (de los que ya no se sale) al círculo del final.', tomado[s] || null);
      });
      aFin.filter(t => !marcas[t.id]).forEach(t => {
        if (mapa[t.d] && mapa[t.d] !== 'I' && mapa[t.d] !== 'F') { marcas[t.id] = 'sobra'; nota('sobra', `De «${nomU(t.d)}» todavía se sale: no va al final.`, t.id); }
      });
      if (parte === 'estados' && uTr.some(t => mapa[t.d] !== 'I' && mapa[t.h] !== 'F')) nota('aviso', 'Las demás transiciones van en la parte siguiente: acá no se corrigen.', null);
    }

    // 3. Las transiciones entre estados
    if (parte !== 'estados') {
      const solT = sol.trans.filter(t => t.ok);
      const libres = uTr.filter(t => mapa[t.d] && mapa[t.h] && !['I', 'F'].includes(mapa[t.d]) && !['I', 'F'].includes(mapa[t.h]));
      const usada = new Set(), deSol = new Map();
      // primero las que coinciden en los estados y en el texto; después, las que solo coinciden en los estados
      for (const pasada of [1, 2]) {
        solT.forEach(s => {
          if (deSol.has(s)) return;
          const u = libres.find(t => !usada.has(t) && mapa[t.d] === s.d && mapa[t.h] === s.h && (pasada === 2 || dice(t.ev, s.ok)));
          if (u) { usada.add(u); deSol.set(s, u); }
        });
      }
      solT.forEach(s => {
        const u = deSol.get(s), de = tomado[s.d] ? porId[tomado[s.d]].n : nomSol(s.d), a = tomado[s.h] ? porId[tomado[s.h]].n : nomSol(s.h);
        if (!s.opc) total++;
        if (u) {
          if (!s.opc) bien++;
          if (!String(u.ev || '').trim()) { marcas[u.id] = 'nombre'; nota('nombre', `Bien la flecha de «${de}» a «${a}». Falta el texto: algo como «${corto(s.ev)}».`, u.id); return; }
          if (!dice(u.ev, s.ok)) { marcas[u.id] = 'nombre'; nota('nombre', `Bien la flecha de «${de}» a «${a}». El evento: algo como «${corto(s.ev)}».`, u.id); return; }
          marcas[u.id] = 'ok';
          if (s.guarda && !conCondicion(u.ev)) { marcas[u.id] = 'nombre'; nota('nombre', `De «${de}» el mismo caso de uso lleva a dos estados: poné la condición entre corchetes, como «${corto(s.ev)}».`, u.id); }
          return;
        }
        if (!tomado[s.d] || !tomado[s.h]) { if (!s.opc) nota('falta', `Falta una transición que sale de un estado que todavía no está${s.por ? ': ' + s.por : '.'}`, null); return; }
        const reves = libres.find(t => !usada.has(t) && mapa[t.d] === s.h && mapa[t.h] === s.d);
        if (reves && !solT.some(o => o.d === s.h && o.h === s.d)) { usada.add(reves); marcas[reves.id] = 'mal'; nota('mal', `La flecha entre «${de}» y «${a}» va al revés: de «${de}» a «${a}».`, reves.id); return; }
        if (s.opc) { nota('opcional', `La cátedra suele poner una autotransición en «${de}»: «${corto(s.ev)}». No es obligatoria.`, tomado[s.d]); return; }
        nota('falta', `Falta la transición de «${de}» a «${a}»${s.por ? ': ' + s.por : ''} Algo como «${corto(s.ev)}».`, null);
      });
      libres.filter(t => !usada.has(t)).forEach(t => {
        if (t.d === t.h || mapa[t.d] === mapa[t.h]) { marcas[t.id] = 'aviso'; nota('aviso', `La autotransición en «${nomU(t.d)}» no la pide el enunciado. No está mal, pero no suma.`, t.id); return; }
        marcas[t.id] = 'sobra'; nota('sobra', `De «${nomU(t.d)}» no se pasa directo a «${nomU(t.h)}» según las reglas.`, t.id);
      });
    }

    const resuelto = total > 0 && !notas.some(n => ['falta', 'mal', 'sobra'].includes(n.tipo));
    return { resuelto, bien: Math.min(bien, total), total, notas, marcas, mapa };
  }

  /** La solución como si la hubiera armado el alumno (para validar.js y para empezar la parte de transiciones). */
  function comoItems(sol, filtro) {
    const items = sol.nodos.map(n => Object.assign({ t: n.t, id: n.id, n: n.n, x: n.x, y: n.y }));
    sol.trans.forEach((t, k) => { if (!filtro || filtro(t)) items.push({ t: 'tr', id: 's' + k, d: t.d, h: t.h, ev: corto(t.ev) }); });
    return items;
  }

  return { corregir, comoItems, mismoEstado, dice, slug, nucleo };
});
