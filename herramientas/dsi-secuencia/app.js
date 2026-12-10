/* Práctica de diagramas de secuencia (DSI). Los datos llegan en window.DATOS (los pone armar.py). */
(function () {
  'use strict';
  const D = window.DATOS, C = window.Corrector;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const CLAVE = 'dsi-secuencia:v1';
  let G = { vista: 'practicar', cur: D.ejercicios[0].id, ej: {} };
  try { const g = JSON.parse(localStorage.getItem(CLAVE) || 'null'); if (g) G = Object.assign(G, g); } catch (e) { /* sin almacenamiento */ }
  if (!D.ejercicios.some(e => e.id === G.cur)) G.cur = D.ejercicios[0].id;
  const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(G)); } catch (e) { /* lleno o bloqueado */ } };
  const estadoEj = id => (G.ej[id] = G.ej[id] || { items: [], ok: false, vio: false, pistas: 0 });
  // Estado de la pantalla (no se guarda)
  let S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false };
  const ej = () => D.ejercicios.find(e => e.id === G.cur);
  const caso = e => D.casos[e.caso];

  // ───────────── Dibujo ─────────────
  function icono(tipo, x, y) {
    const r = 11;
    if (tipo === 'actor') return `<g class="ic-actor"><circle cx="${x}" cy="${y - 9}" r="5"/><line x1="${x}" y1="${y - 4}" x2="${x}" y2="${y + 7}"/><line x1="${x - 7}" y1="${y}" x2="${x + 7}" y2="${y}"/><polyline points="${x - 6},${y + 15} ${x},${y + 7} ${x + 6},${y + 15}"/></g>`;
    let s = `<circle class="ic-${tipo}" cx="${x}" cy="${y}" r="${r}"/>`;
    if (tipo === 'boundary') s += `<path class="ic-trazo" d="M${x - r - 6},${y - 9}v18M${x - r - 6},${y}h6"/>`;
    if (tipo === 'control') s += `<polyline class="ic-trazo" points="${x + 1},${y - r - 4} ${x + 5},${y - r} ${x + 1},${y - r + 4}" fill="none"/>`;
    if (tipo === 'entity') s += `<path class="ic-trazo ic-ent" d="M${x - r},${y + r + 1}h${2 * r}"/>`;
    return s;
  }
  function partirNombre(t) {
    if (t.includes(':') && !t.startsWith(':')) { const [a, b] = t.split(/:(.*)/); return [a + ':', b]; }
    if (t.length > 16) { const caps = [...t.matchAll(/[A-Z]/g)].map(m => m.index).filter(i => i > 1); if (caps.length) { const c = caps.reduce((p, i) => Math.abs(i - t.length / 2) < Math.abs(p - t.length / 2) ? i : p); return [t.slice(0, c), t.slice(c)]; } }
    return [null, t];
  }
  /** filas: [{ t, d, h, n, c, k (clase), i (índice editable o null), num }]; opciones: { activa: {desde, hacia}, numerar } */
  function diagrama(vidas, filas, op = {}) {
    const anchos = vidas.map(v => Math.max(96, Math.max(...partirNombre(v[1]).filter(Boolean).map(t => t.length)) * 6.6 + 22));
    const X = {}; let x = 18;
    vidas.forEach((v, k) => { X[v[0]] = x + anchos[k] / 2; x += anchos[k]; });
    // los mensajes que salen hacia la derecha y son largos agrandan el dibujo
    let W = x + 10;
    for (const f of filas) if (f.t === 'm' && X[f.d] !== undefined && X[f.h] !== undefined) {
      const largo = (f.n || '').length * 5.9 + 40; const x0 = X[f.d];
      if (f.d === f.h) W = Math.max(W, x0 + 30 + largo); else W = Math.max(W, Math.min(X[f.d], X[f.h]) + largo);
    }
    const out = [], pila = []; let y = 80;
    const rects = [];
    for (const f of filas) {
      if (f.t === 'loop' || f.t === 'opt') { pila.push({ f, y0: y - 6, min: Infinity, max: -Infinity }); y += 24; if (f.i != null) rects.push({ i: f.i, y0: y - 30, y1: y - 6 }); continue; }
      if (f.t === 'fin') {
        const p = pila.pop(); if (!p) continue;
        out.push({ frag: p, y1: y + 2 }); y += 12; if (f.i != null) rects.push({ i: f.i, y0: y - 14, y1: y - 2, fin: true }); continue;
      }
      if (f.t !== 'm' || X[f.d] === undefined || X[f.h] === undefined) continue;
      const alto = f.d === f.h ? 34 : 26;
      for (const p of pila) { p.min = Math.min(p.min, X[f.d], X[f.h]); p.max = Math.max(p.max, X[f.d], X[f.h] + (f.d === f.h ? 40 : 0)); }
      out.push({ m: f, y });
      if (f.i != null) rects.push({ i: f.i, y0: y - 15, y1: y + alto - 15 });
      y += alto;
    }
    while (pila.length) { const p = pila.pop(); out.push({ frag: p, y1: y + 2, abierto: true }); y += 12; }
    const H = Math.max(y + 18, 150);
    const s = [`<svg xmlns="http://www.w3.org/2000/svg" class="diag" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`];
    // filas seleccionables y marcadas
    for (const r of rects) {
      const k = (filas.find(f => f.i === r.i) || {}).k || '';
      s.push(`<rect class="fila ${k}${S.sel === r.i ? ' sel' : ''}" data-fila="${r.i}" x="2" y="${r.y0}" width="${W - 4}" height="${r.y1 - r.y0}" rx="5"/>`);
    }
    vidas.forEach(v => {
      const cx = X[v[0]]; const act = op.activa || {};
      const marca = act.desde === v[0] ? ' desde' : act.hacia === v[0] ? ' hacia' : '';
      const [l1, l2] = partirNombre(v[1]);
      s.push(`<g class="vida${marca}" data-vida="${esc(v[0])}"><rect class="vida-hit" x="${cx - 50}" y="0" width="100" height="52" rx="8"/>${icono(v[2], cx, 15)}` +
        (l1 ? `<text class="vida-t" x="${cx}" y="38">${esc(l1)}</text>` : '') + `<text class="vida-t" x="${cx}" y="49">${esc(l2)}</text></g>`);
      s.push(`<line class="linea-vida" x1="${cx}" y1="54" x2="${cx}" y2="${H - 6}"/>`);
    });
    for (const o of out) {
      if (o.frag) {
        const p = o.frag; const izq = isFinite(p.min) ? p.min - 30 : 20, der = isFinite(p.max) ? p.max + 36 : W - 20;
        const k = p.f.k ? ' ' + p.f.k : '';
        s.push(`<rect class="frag${k}" x="${izq}" y="${p.y0}" width="${Math.max(der - izq, 120)}" height="${o.y1 - p.y0}" rx="2"/>`);
        s.push(`<path class="frag-tab" d="M${izq},${p.y0 + 15}h30l6,-6v-9h-36z"/><text class="frag-t" x="${izq + 4}" y="${p.y0 + 11}">${p.f.t}</text>`);
        s.push(`<text class="frag-c" x="${izq + 42}" y="${p.y0 + 11}">[${esc(p.f.c || '…')}]</text>`);
        if (o.abierto) s.push(`<text class="frag-c" x="${izq + 4}" y="${o.y1 - 2}">(sin cerrar)</text>`);
        continue;
      }
      const m = o.m, x1 = X[m.d], x2 = X[m.h], y0 = o.y, k = m.k ? ' ' + m.k : '';
      const num = op.numerar && m.num ? `<text class="num" x="6" y="${y0 + 4}">${m.num}</text>` : '';
      if (m.d === m.h) {
        s.push(`<g class="msg${k}">${num}<polyline points="${x1},${y0} ${x1 + 24},${y0} ${x1 + 24},${y0 + 12} ${x1 + 7},${y0 + 12}" fill="none"/><polygon points="${x1},${y0 + 12} ${x1 + 8},${y0 + 8} ${x1 + 8},${y0 + 16}"/><text x="${x1 + 29}" y="${y0 + 4}">${esc(m.n)}</text></g>`);
      } else {
        const dir = x2 > x1 ? 1 : -1, bx = x2 - dir * 8;
        const largo = Math.abs(x2 - x1) > (m.n || '').length * 5.9 + 10;
        const tx = largo ? (x1 + x2) / 2 : x1 + dir * 6, an = largo ? 'middle' : dir > 0 ? 'start' : 'end';
        s.push(`<g class="msg${k}">${num}<line x1="${x1}" y1="${y0}" x2="${bx}" y2="${y0}"/><polygon points="${x2},${y0} ${bx},${y0 - 4} ${bx},${y0 + 4}"/><text x="${tx}" y="${y0 - 4}" text-anchor="${an}">${esc(m.n)}</text></g>`);
      }
    }
    s.push('</svg>');
    return s.join('');
  }

  // ───────────── Lo básico ─────────────
  function vistaBasico() {
    const reglas = `<section class="card reglas"><h2>Las reglas de siempre</h2><ul>${D.reglas.map(r => `<li>${r}</li>`).join('')}</ul></section>`;
    const cards = D.basico.map(b => `<section class="card basico" id="b-${b.id}"><h2>${esc(b.titulo)}</h2><p class="cuando"><b>Cuándo:</b> ${b.cuando}</p>
      ${b.filas.length || b.id === 'vidas' ? `<div class="mini">${diagrama(b.vidas, b.filas.map(f => Object.assign({}, f, { i: null })))}</div>` : ''}
      <ul>${(b.notas || []).map(n => `<li>${n}</li>`).join('')}</ul>
      ${b.variantes && b.variantes.length ? `<p class="variantes"><b>También se ve:</b> ${b.variantes.join(' · ')}</p>` : ''}
      ${D.ejercicios.some(e => e.parte === b.id) ? `<button class="btn chico" data-practicar="${b.id}">Practicar esto →</button>` : ''}</section>`).join('');
    return `<div class="basico-intro"><p>Lo que se repite en todos los diagramas de secuencia de la cátedra. Tenelo a mano mientras practicás: cada ejercicio te dice qué parte repasar.</p></div><div class="grilla">${reglas}${cards}</div>`;
  }

  // ───────────── Practicar ─────────────
  function listaEjercicios() {
    const casos = [...new Set(D.ejercicios.map(e => e.caso))];
    return casos.map(c => {
      const es = D.ejercicios.filter(e => e.caso === c);
      return `<div class="caso-fila"><span class="caso-nom">${esc(D.casos[c].titulo.split(' · ')[0])}</span>${es.map((e, k) => {
        const st = G.ej[e.id] || {};
        return `<button class="ej-chip${e.id === G.cur ? ' activo' : ''}${st.ok ? ' hecho' : ''}" data-ej="${e.id}" title="${esc(e.titulo)}">${st.ok ? '✓ ' : ''}${e.parte === 'completo' ? 'Completo' : k + 1 + ' · ' + esc(e.titulo)}</button>`;
      }).join('')}</div>`;
    }).join('');
  }
  function pasosTexto(p) {
    if (p.length === 1) return `Paso ${p[0]}`;
    const seguidos = p.every((x, i) => i === 0 || x === p[i - 1] + 1);
    return seguidos ? `Pasos ${p[0]} a ${p[p.length - 1]}` : 'Pasos ' + p.join(', ');
  }
  function panelCaso(e) {
    const c = caso(e), st = estadoEj(e.id);
    const b = D.basico.find(x => x.id === e.parte);
    const marcados = c.pasos.map((t, k) => e.pasos.includes(k + 1) ? `<div class="paso-ext"><span class="n">${k + 1}</span><span>${t}</span></div>` : '').join('');
    const cu = c.pasos.map((t, k) => `<tr class="${e.pasos.includes(k + 1) ? 'marca' : ''}"><td class="n">${k + 1}</td><td>${t}</td></tr>`).join('');
    return `<section class="card consigna"><div class="tit"><span class="chip">${pasosTexto(e.pasos)}</span><h2>${esc(e.titulo)}</h2></div><p>${e.consigna}</p>
        ${b && e.parte !== 'completo' ? `<p class="repasa">Repasá: <a href="#" data-ir-basico="${b.id}">${esc(b.titulo)}</a></p>` : ''}
        ${e.parte !== 'completo' ? `<div class="pasos-ext">${marcados}</div>` : ''}
        <div class="pistas">${e.pistas.slice(0, st.pistas).map((p, k) => `<div class="pista"><b>Pista ${k + 1}.</b> ${p}</div>`).join('')}</div></section>
      <section class="card contexto"><h3>Lo que tenés que saber del caso</h3><ul>${c.contexto.map(x => `<li>${x}</li>`).join('')}</ul></section>
      <details class="card cu" ${window.innerWidth > 900 ? 'open' : ''}><summary><b>Caso de uso</b> · ${esc(c.titulo.split(' · ')[1])} <span class="muted">(${esc(c.origen)} · escenario: ${esc(c.escenario)})</span></summary>
        <table><tbody>${cu}</tbody></table>
        <p class="sub">Flujos alternativos</p><ol class="alt">${c.alt.map(a => `<li>${a}</li>`).join('')}</ol>
        <p class="sub">Observaciones</p><ol class="alt">${c.obs.map(a => `<li>${a}</li>`).join('')}</ol></details>`;
  }
  function filasAlumno(st) { return st.items.map((f, i) => Object.assign({}, f, { i, k: S.res ? S.res.filas[i] || '' : '' })); }
  function filasAntes(e) {
    if (!e.antes) return [];
    const a = D.ejercicios.find(x => x.id === e.antes);
    const hay = new Set(e.vidas.map(v => v[0]));
    return a.sol.filter(f => f.t === 'm' && !f.opc && hay.has(f.d) && hay.has(f.h)).map(f => Object.assign({}, f, { i: null, k: 'antes' }));
  }
  const TIPO = {}; // id de vida → tipo, del ejercicio actual
  function sugerencias() {
    const td = TIPO[S.desde], th = TIPO[S.hacia];
    if (!td || !th) return [];
    if (td === 'actor') return ['opcion…()', 'tomarSeleccion…()', 'tomar…()', 'tomarConfirmacion()'];
    if (td === 'boundary' && S.desde === S.hacia) return ['habilitarVentana()'];
    if (td === 'boundary') return ['opcion…()', 'tomarSeleccion…()', 'tomar…()', 'tomarConfirmacion()'];
    if (td === 'control' && th === 'boundary') return ['mostrar…()', 'solicitarSeleccion…()', 'solicitar…()', 'solicitarConfirmacion()', 'informar…()'];
    if (td === 'control' && S.desde === S.hacia) return ['buscar…()', 'validar…()', 'ordenar…()', 'getFechaHoraActual()', 'finCU()'];
    if (S.desde === S.hacia) return ['buscarCambioEstadoActual()', 'crearCambioEstado()', 'setEstado(…)'];
    return ['get…()', 'es…()', 'buscar…()', '*esEstadoActual()', 'setFechaHoraFin(…)', 'setEstado(…)', 'new(…)'];
  }
  function vistaPracticar() {
    const e = ej(), st = estadoEj(e.id);
    e.vidas.forEach(v => { TIPO[v[0]] = v[2]; });
    const antes = filasAntes(e);
    const filas = antes.length ? antes.concat([{ t: 'sep' }], filasAlumno(st)) : filasAlumno(st);
    const opciones = e.vidas.map(v => `<option value="${esc(v[0])}">${esc(v[1])}</option>`).join('');
    const selFila = S.sel != null ? st.items[S.sel] : null;
    const res = S.res;
    const notas = res ? res.notas.map(n => `<li class="nota ${n.tipo}" ${n.i != null ? `data-fila="${n.i}"` : ''}>${esc(n.txt).replace(/«(.*?)»/g, '<code>$1</code>')}</li>`).join('') : '';
    const resumen = res ? (res.resuelto ? `<div class="res ok">¡Bien! ${res.bien} de ${res.total} mensajes. ${siguiente(e) ? `<button class="btn prim" data-ej="${siguiente(e).id}">Siguiente →</button>` : ''}</div>`
      : `<div class="res mal">${res.bien} de ${res.total} mensajes bien. Mirá las marcas en el diagrama.</div>`) : '';
    let sol = '';
    if (S.sol) {
      let n = 0; const fs = e.sol.map(f => f.t === 'm' ? Object.assign({}, f, { i: null, k: f.opc ? 'opc' : '', num: ++n }) : Object.assign({}, f, { i: null }));
      n = 0;
      const pq = e.sol.filter(f => f.t === 'm').map(f => { n++; return `<li${f.opc ? ' class="opc"' : ''}><b>${n}.</b> <code>${esc(f.n)}</code>${f.opc ? ' <span class="muted">(no obligatoria)</span>' : ''}${f.por ? ' — ' + f.por : ''}</li>`; }).join('');
      sol = `<section class="card solucion"><h3>Solución</h3><p class="muted">Los mensajes en gris claro no son obligatorios. Se aceptan otros nombres parecidos (por ejemplo, <i>habilitarPantalla()</i>).</p><div class="lienzo">${diagrama(e.vidas, fs, { numerar: true })}</div><ol class="porque">${pq}</ol></section>`;
    }
    return `<div class="ejercicios">${listaEjercicios()}</div>
      <div class="cols"><div class="izq">${panelCaso(e)}</div>
      <div class="der"><section class="card armar">
        <p class="ayuda"><b>1</b> Tocá la línea de vida que manda el mensaje, <b>2</b> la que lo recibe (la misma, para una autollamada) y <b>3</b> escribí el nombre.${antes.length ? ' Lo gris es la parte anterior, ya hecha.' : ''}</p>
        <div class="lienzo" id="lienzo">${diagrama(e.vidas, filas.filter(f => f.t !== 'sep'), { activa: { desde: S.desde, hacia: S.hacia } })}</div>
        <div class="barra">
          <label>De <select id="de"><option value="">—</option>${opciones}</select></label>
          <label>A <select id="a"><option value="">—</option>${opciones}</select></label>
          <input id="nombre" placeholder="${S.edit != null && st.items[S.edit] && st.items[S.edit].t !== 'm' ? 'condición del fragmento' : 'nombreDelMensaje()'}" autocomplete="off" spellcheck="false">
          <button class="btn prim" id="agregar">${S.edit != null ? 'Guardar' : 'Agregar'}</button>
        </div>
        <div class="sugs">${sugerencias().map(t => `<button class="sug" data-sug="${esc(t)}">${esc(t)}</button>`).join('')}</div>
        <div class="herr">
          <button class="btn" data-frag="loop" title="Abre un fragmento loop después de la fila marcada">+ loop</button>
          <button class="btn" data-frag="opt">+ opt</button>
          <button class="btn" data-frag="fin">Cerrar fragmento</button>
          <span class="sep"></span>
          <button class="btn" data-acc="subir" ${selFila ? '' : 'disabled'}>↑</button>
          <button class="btn" data-acc="bajar" ${selFila ? '' : 'disabled'}>↓</button>
          <button class="btn" data-acc="editar" ${selFila ? '' : 'disabled'}>Editar</button>
          <button class="btn" data-acc="borrar" ${selFila ? '' : 'disabled'}>Borrar</button>
          <button class="btn" data-acc="quitar" ${S.sel != null ? '' : 'disabled'} title="Los mensajes nuevos van al final">Desmarcar</button>
        </div>
        <div class="acciones">
          <button class="btn" id="pista" ${st.pistas >= e.pistas.length ? 'disabled' : ''}>Pista (${st.pistas}/${e.pistas.length})</button>
          <button class="btn prim" id="corregir">Corregir</button>
          <button class="btn" id="versol">${S.sol ? 'Ocultar solución' : 'Ver solución'}</button>
          <button class="btn" id="reiniciar">Empezar de nuevo</button>
        </div>
        ${resumen}${notas ? `<ul class="notas">${notas}</ul>` : ''}
      </section>${sol}</div></div>`;
  }
  const siguiente = e => { const k = D.ejercicios.indexOf(e); return D.ejercicios[k + 1] || null; };

  // ───────────── Armado ─────────────
  function render(foco) {
    const hechos = D.ejercicios.filter(e => (G.ej[e.id] || {}).ok).length;
    $('#progreso').textContent = `${hechos} de ${D.ejercicios.length} resueltos`;
    $$('[data-vista]').forEach(b => b.classList.toggle('activo', b.dataset.vista === G.vista));
    $('#main').innerHTML = G.vista === 'basico' ? vistaBasico() : vistaPracticar();
    if (G.vista === 'practicar') {
      $('#de').value = S.desde || ''; $('#a').value = S.hacia || '';
      const st = estadoEj(G.cur);
      if (S.edit != null && st.items[S.edit]) { const f = st.items[S.edit]; $('#nombre').value = f.t === 'm' ? f.n : f.c || ''; }
      else if (foco !== false && S._nombre) $('#nombre').value = S._nombre;
      if (foco) $('#nombre').focus();
      const m = $('.cu tr.marca'); if (m && foco === 'caso') m.scrollIntoView({ block: 'center' });
    }
  }
  function nombreLimpio(t) {
    t = t.trim().replace(/…/g, '');
    if (!t) return '';
    if (!/\(.*\)\s*$/.test(t)) t = t.replace(/\(+$/, '') + '()';
    return t;
  }
  function agregar() {
    const st = estadoEj(G.cur), txt = $('#nombre').value;
    if (S.edit != null) {
      const f = st.items[S.edit];
      if (f.t === 'm') { if (!S.desde || !S.hacia) return aviso('Elegí de qué línea de vida a cuál va.'); const n = nombreLimpio(txt); if (!n) return aviso('Escribí el nombre del mensaje.'); Object.assign(f, { d: S.desde, h: S.hacia, n }); }
      else f.c = txt.trim();
      S.edit = null; S.res = null; S._nombre = ''; guardar(); return render(true);
    }
    if (!S.desde || !S.hacia) return aviso('Primero tocá la línea de vida que manda y la que recibe (o elegilas en De y A).');
    const n = nombreLimpio(txt); if (!n) return aviso('Escribí el nombre del mensaje, por ejemplo ' + (sugerencias()[0] || 'getNombre()') + '.');
    const item = { t: 'm', d: S.desde, h: S.hacia, n };
    const pos = S.sel != null ? S.sel + 1 : st.items.length;
    st.items.splice(pos, 0, item);
    S.sel = S.sel != null ? pos : null; S.res = null; S._nombre = '';
    guardar(); render(true);
  }
  function aviso(t) {
    const a = $('#aviso'); a.textContent = t; a.classList.add('ver');
    clearTimeout(aviso.t); aviso.t = setTimeout(() => a.classList.remove('ver'), 2600);
  }
  function irEjercicio(id) { G.cur = id; G.vista = 'practicar'; S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false }; guardar(); render('caso'); window.scrollTo(0, 0); }

  document.addEventListener('click', ev => {
    const t = ev.target.closest('button, [data-vida], [data-fila], a[data-ir-basico], [data-ej]');
    if (!t) return;
    if (t.dataset.vista) { G.vista = t.dataset.vista; guardar(); render(); return; }
    if (t.dataset.ej) { irEjercicio(t.dataset.ej); return; }
    if (t.dataset.practicar) { const e = D.ejercicios.find(x => x.parte === t.dataset.practicar); if (e) irEjercicio(e.id); return; }
    if (t.dataset.irBasico) { ev.preventDefault(); G.vista = 'basico'; render(); const c = $('#b-' + t.dataset.irBasico); if (c) { c.scrollIntoView({ block: 'start' }); c.classList.add('brilla'); setTimeout(() => c.classList.remove('brilla'), 1600); } return; }
    if (t.dataset.vida) {
      S._nombre = $('#nombre') ? $('#nombre').value : '';
      const v = t.dataset.vida;
      if (!S.desde || (S.desde && S.hacia)) { S.desde = v; S.hacia = null; } else S.hacia = v;
      render(!!S.hacia); return;
    }
    if (t.dataset.fila !== undefined) {
      S._nombre = $('#nombre') ? $('#nombre').value : '';
      const i = +t.dataset.fila; S.sel = S.sel === i ? null : i; S.edit = null; render(false); return;
    }
    if (t.dataset.sug) {
      const inp = $('#nombre'), s = t.dataset.sug, k = s.indexOf('…');
      inp.value = s.replace('…', ''); inp.focus(); if (k >= 0) inp.setSelectionRange(k, k); return;
    }
    const st = G.vista === 'practicar' ? estadoEj(G.cur) : null;
    if (t.dataset.frag) {
      const pos = S.sel != null ? S.sel + 1 : st.items.length;
      if (t.dataset.frag === 'fin') st.items.splice(pos, 0, { t: 'fin' });
      else { st.items.splice(pos, 0, { t: t.dataset.frag, c: '' }); S.edit = pos; }
      S.sel = pos; S.res = null; guardar(); render(t.dataset.frag !== 'fin');
      if (t.dataset.frag !== 'fin') aviso('Escribí la condición (por ejemplo «por cada cuota») y Guardar. Los mensajes que agregues después quedan adentro hasta «Cerrar fragmento».');
      return;
    }
    if (t.dataset.acc) {
      const i = S.sel; if (i == null) return;
      if (t.dataset.acc === 'quitar') { S.sel = null; S.edit = null; }
      if (t.dataset.acc === 'borrar') { st.items.splice(i, 1); S.sel = i > 0 ? i - 1 : (st.items.length ? 0 : null); if (!st.items.length) S.sel = null; S.edit = null; }
      if (t.dataset.acc === 'subir' && i > 0) { [st.items[i - 1], st.items[i]] = [st.items[i], st.items[i - 1]]; S.sel = i - 1; }
      if (t.dataset.acc === 'bajar' && i < st.items.length - 1) { [st.items[i + 1], st.items[i]] = [st.items[i], st.items[i + 1]]; S.sel = i + 1; }
      if (t.dataset.acc === 'editar') { S.edit = i; const f = st.items[i]; if (f.t === 'm') { S.desde = f.d; S.hacia = f.h; } }
      S.res = null; guardar(); render(t.dataset.acc === 'editar'); return;
    }
    if (t.id === 'agregar') return agregar();
    if (t.id === 'pista') { st.pistas = Math.min(st.pistas + 1, ej().pistas.length); guardar(); render(false); return; }
    if (t.id === 'corregir') {
      const e = ej(); S.res = C.corregir(st.items, e.sol, e.vidas);
      if (S.res.resuelto) st.ok = true; guardar(); render(false);
      const r = $('.res'); if (r) r.scrollIntoView({ block: 'nearest' }); return;
    }
    if (t.id === 'versol') { S.sol = !S.sol; if (S.sol) st.vio = true; guardar(); render(false); if (S.sol) $('.solucion').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
    if (t.id === 'reiniciar') { if (st.items.length && !confirm('¿Borrar lo que armaste en este ejercicio?')) return; st.items = []; st.ok = false; st.pistas = 0; S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false }; guardar(); render(); return; }
    if (t.id === 'tema') { const r = document.documentElement; r.dataset.theme = (r.dataset.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')) === 'dark' ? 'light' : 'dark'; try { localStorage.setItem('dsi-secuencia:tema', r.dataset.theme); } catch (e) {} return; }
  });
  document.addEventListener('change', ev => {
    if (ev.target.id === 'de') { S.desde = ev.target.value || null; S._nombre = $('#nombre').value; render(false); }
    if (ev.target.id === 'a') { S.hacia = ev.target.value || null; S._nombre = $('#nombre').value; render(true); }
  });
  document.addEventListener('keydown', ev => {
    if (ev.target.id === 'nombre' && ev.key === 'Enter') { ev.preventDefault(); agregar(); }
    if (ev.key === 'Delete' && G.vista === 'practicar' && S.sel != null && !/input|select/i.test(ev.target.tagName)) { $('[data-acc="borrar"]').click(); }
    if (ev.key === 'Escape') { S.desde = S.hacia = null; S.edit = null; render(false); }
  });
  try { const t = localStorage.getItem('dsi-secuencia:tema'); if (t) document.documentElement.dataset.theme = t; } catch (e) {}
  render();
})();
