/* Corrector de diagramas de secuencia (DSI). Lo usan la página (practica-secuencia.html) y validar.js.
 *
 * Un diagrama es una lista plana de filas:
 *   { t: 'm', d, h, n }        mensaje de la línea de vida d a la h (d === h: autollamada); n = "nombre(params)"
 *   { t: 'loop' | 'opt', c }   abre un fragmento con su condición
 *   { t: 'fin' }               cierra el último fragmento abierto
 * La solución usa el mismo formato y cada mensaje trae además:
 *   ok: [expresiones regulares]  nombres aceptados (se comparan sin mayúsculas, acentos, parámetros ni «*»)
 *   opc: true                    no es obligatorio (las autollamadas del gestor que solo ordenan el trabajo)
 *   por: 'texto'                 por qué va ese mensaje
 */
(function (raiz, fabrica) {
  if (typeof module === 'object' && module.exports) module.exports = fabrica();
  else raiz.Corrector = fabrica();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const sinAcentos = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');
  /** «*esEstadoActual( )» → «esestadoactual» */
  function base(n) {
    return sinAcentos(String(n || '').trim().replace(/^\*+/, '').split('(')[0]).toLowerCase().replace(/[^a-z0-9]/g, '');
  }
  const conAsterisco = n => /^\s*\*/.test(n || '');

  function nombreOk(u, e) {
    const b = base(u.n);
    if (!b) return false;
    if (b === base(e.n)) return true;
    return (e.ok || []).some(r => new RegExp('^(?:' + r + ')$', 'i').test(b));
  }

  /** Aplana: a cada mensaje le agrega en qué fragmentos está (lista de tipos) y su índice en la lista original. */
  function mensajes(filas) {
    const pila = [], out = [];
    filas.forEach((f, i) => {
      if (f.t === 'loop' || f.t === 'opt') pila.push(f.t);
      else if (f.t === 'fin') pila.pop();
      else if (f.t === 'm') out.push(Object.assign({}, f, { en: pila.slice(), i }));
    });
    return out;
  }

  /** Avisos de estructura: fragmentos sin cerrar o «fin» de más. */
  function estructura(filas) {
    let abiertos = 0; const av = [];
    filas.forEach((f, i) => {
      if (f.t === 'loop' || f.t === 'opt') abiertos++;
      else if (f.t === 'fin') { if (abiertos === 0) av.push({ i, tipo: 'sobra', txt: 'Hay un «fin» sin fragmento abierto: borralo.' }); else abiertos--; }
    });
    if (abiertos) av.push({ i: null, tipo: 'aviso', txt: `Quedó ${abiertos === 1 ? 'un fragmento abierto' : abiertos + ' fragmentos abiertos'}: cerralo con «Cerrar fragmento» donde termina.` });
    return av;
  }

  /**
   * Corrige. Devuelve:
   *   filas: { [índice en filas del alumno]: 'ok' | 'nombre' | 'mal' | 'sobra' | 'opcional' | 'frag' }
   *   notas: [{ i, tipo: 'ok'|'nombre'|'mal'|'falta'|'sobra'|'frag'|'aviso'|'opcional', txt }]
   *   bien, total, resuelto
   */
  function corregir(alumno, solucion, vidas) {
    const nom = id => { const v = (vidas || []).find(x => x[0] === id); return v ? v[1] : id; };
    const flecha = m => m.d === m.h ? `${nom(m.d)} → sí mismo` : `${nom(m.d)} → ${nom(m.h)}`;
    const U = mensajes(alumno), E = mensajes(solucion);
    const iguales = (u, e) => u.d === e.d && u.h === e.h && nombreOk(u, e);
    // Subsecuencia común más larga, para respetar el orden
    const L = Array.from({ length: U.length + 1 }, () => new Array(E.length + 1).fill(0));
    for (let i = U.length - 1; i >= 0; i--)
      for (let j = E.length - 1; j >= 0; j--)
        L[i][j] = iguales(U[i], E[j]) ? 1 + L[i + 1][j + 1] : Math.max(L[i + 1][j], L[i][j + 1]);
    const parU = new Array(U.length).fill(-1), parE = new Array(E.length).fill(-1);
    for (let i = 0, j = 0; i < U.length && j < E.length;) {
      if (iguales(U[i], E[j]) && L[i][j] === 1 + L[i + 1][j + 1]) { parU[i] = j; parE[j] = i; i++; j++; }
      else if (L[i + 1][j] >= L[i][j + 1]) i++; else j++;
    }
    // Segunda vuelta: mismos objetos con otro nombre, o mismo nombre con otros objetos (en el mismo tramo)
    const tramo = (j) => { // límites en U para el esperado j: entre el emparejado anterior y el siguiente
      let a = -1, b = U.length;
      for (let k = j - 1; k >= 0; k--) if (parE[k] >= 0) { a = parE[k]; break; }
      for (let k = j + 1; k < E.length; k++) if (parE[k] >= 0) { b = parE[k]; break; }
      return [a, b];
    };
    const casi = new Array(E.length).fill(null);
    for (let j = 0; j < E.length; j++) {
      if (parE[j] >= 0) continue;
      const [a, b] = tramo(j);
      for (let i = a + 1; i < b; i++) {
        if (parU[i] !== -1) continue;
        if (U[i].d === E[j].d && U[i].h === E[j].h) { parU[i] = -2; casi[j] = { i, tipo: 'nombre' }; break; }
      }
      if (casi[j]) continue;
      for (let i = a + 1; i < b; i++) {
        if (parU[i] !== -1) continue;
        if (nombreOk(U[i], E[j])) { parU[i] = -2; casi[j] = { i, tipo: 'mal' }; break; }
      }
    }
    const filas = {}, notas = [];
    let bien = 0, total = 0, bloquea = false;
    E.forEach((e, j) => {
      if (!e.opc) total++;
      if (parE[j] >= 0) {
        const u = U[parE[j]];
        let ok = true;
        if (e.en.includes('loop') && !u.en.includes('loop') && !conAsterisco(u.n)) {
          filas[u.i] = 'frag'; ok = false; bloquea = true;
          notas.push({ i: u.i, tipo: 'frag', txt: `«${u.n}» va dentro de un loop (o con * adelante, si es el único mensaje que se repite).` });
        } else if (e.en.includes('opt') && !u.en.includes('opt') && !u.en.includes('loop')) {
          filas[u.i] = 'ok';
          notas.push({ i: u.i, tipo: 'aviso', txt: `«${u.n}» la cátedra lo pone dentro de un opt (solo pasa si se cumple la condición).` });
        } else filas[u.i] = 'ok';
        if (ok && !e.opc) bien++;
      } else if (casi[j]) {
        const u = U[casi[j].i];
        bloquea = bloquea || !e.opc;
        if (casi[j].tipo === 'nombre') {
          filas[u.i] = 'nombre';
          notas.push({ i: u.i, tipo: 'nombre', txt: `${flecha(e)}: bien los objetos. El nombre: algo como «${e.n}».` + (e.por ? ` ${e.por}` : '') });
        } else {
          filas[u.i] = 'mal';
          notas.push({ i: u.i, tipo: 'mal', txt: `«${u.n}» va de ${nom(e.d)} a ${e.d === e.h ? 'sí mismo' : nom(e.h)}.` + (e.por ? ` ${e.por}` : '') });
        }
      } else if (!e.opc) {
        bloquea = true;
        notas.push({ i: null, j, tipo: 'falta', txt: `Falta ${flecha(e)}: «${e.n}».` + (e.por ? ` ${e.por}` : '') });
      }
    });
    U.forEach((u, k) => {
      if (parU[k] !== -1) return;
      const control = (vidas || []).find(v => v[0] === u.d && v[2] === 'control');
      if (u.d === u.h && control) {
        filas[u.i] = 'opcional';
        notas.push({ i: u.i, tipo: 'opcional', txt: `«${u.n}»: una autollamada del gestor de más. No está mal, pero en esta solución no va.` });
      } else {
        filas[u.i] = 'sobra'; bloquea = true;
        notas.push({ i: u.i, tipo: 'sobra', txt: `«${u.n}» (${flecha(u)}) no va en esta parte, o está en otro orden.` });
      }
    });
    for (const a of estructura(alumno)) { notas.push(a); if (a.tipo === 'sobra') bloquea = true; }
    notas.sort((x, y) => (x.i === null ? 1e9 : x.i) - (y.i === null ? 1e9 : y.i));
    return { filas, notas, bien, total, resuelto: !bloquea && bien === total };
  }

  return { corregir, base, nombreOk, mensajes, estructura };
});
