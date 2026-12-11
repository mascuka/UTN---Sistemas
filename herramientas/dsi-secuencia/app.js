/* Práctica de diagramas de secuencia (DSI). Se monta dentro de la web: window.DsiSecuencia.montar(elemento).
   Los datos (window.DSQ_DATOS) y el corrector (window.Corrector) vienen en el mismo archivo, que arma armar.py.
   Vistas: inicio (lo básico y los casos) › caso (sus partes) › ejercicio; y lo básico. */
(function () {
  'use strict';
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const CLAVE = 'dsi-secuencia:v1';

  function montar(root) {
    const D = window.DSQ_DATOS, C = window.Corrector;
    const $ = s => root.querySelector(s), $$ = s => [...root.querySelectorAll(s)];
    let G = { vista: 'inicio', caso: null, cur: null, ej: {} };
    try { const g = JSON.parse(localStorage.getItem(CLAVE) || 'null'); if (g) G = Object.assign(G, g); } catch (e) { /* sin almacenamiento */ }
    // Cada vez que se entra a la herramienta se arranca en el inicio, con todos los casos a la vista. Lo armado se guarda
    // igual, y el botón «Seguir» de cada caso lleva a la parte donde se quedó (G.cur).
    G.vista = 'inicio';
    if (!D.ejercicios.some(e => e.id === G.cur)) G.cur = null;
    const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(G)); } catch (e) { /* lleno o bloqueado */ } };
    const estadoEj = id => (G.ej[id] = G.ej[id] || { items: [], ok: false, vio: false, pistas: 0 });
    let S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false, _nombre: '' };
    let GEO = null;        // geometría del último lienzo editable: posición de cada línea de vida y de cada fila
    let DR = null, sinClick = false, ultClick = { i: null, t: 0 };   // el arrastre en curso; sinClick evita que el click del final del arrastre cuente
    const ej = () => D.ejercicios.find(e => e.id === G.cur);
    const delCaso = c => D.ejercicios.filter(e => e.caso === c);
    root.classList.add('dsq');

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
    function diagrama(vidas, filas, op = {}) {
      const anchos = vidas.map(v => Math.max(96, Math.max(...partirNombre(v[1]).filter(Boolean).map(t => t.length)) * 6.6 + 22));
      const X = {}; let x = 18;
      vidas.forEach((v, k) => { X[v[0]] = x + anchos[k] / 2; x += anchos[k]; });
      let W = x + 10;
      for (const f of filas) if (f.t === 'm' && X[f.d] !== undefined && X[f.h] !== undefined) {
        const largo = (f.n || '').length * 5.9 + 40;
        W = Math.max(W, f.d === f.h ? X[f.d] + 30 + largo : Math.min(X[f.d], X[f.h]) + largo);
      }
      let ux = 30;   // dónde va la nota: debajo del último mensaje
      for (const f of filas) { if (f.t === 'm' && X[f.d] !== undefined) ux = X[f.d] + 6; if (f.t === 'nota') W = Math.max(W, ux + (f.c || '').length * 5.6 + 30); }
      ux = 30;
      const out = [], pila = [], rects = []; let y = 80;
      for (const f of filas) {
        if (f.t === 'loop' || f.t === 'opt') { if (pila.length) pila[pila.length - 1].n++; pila.push({ f, y0: y - 6, min: Infinity, max: -Infinity, n: 0 }); y += 24; if (f.i != null) rects.push({ i: f.i, y0: y - 30, y1: y - 6 }); continue; }
        if (f.t === 'fin') {
          const p = pila.pop(); if (!p) continue;
          if (!p.n && op.activa) { out.push({ hueco: true, y: y + 8 }); y += 24; }   // vacío: lugar para soltar mensajes adentro
          out.push({ frag: p, y1: y + 2, fin: f.i }); y += 12; if (f.i != null) rects.push({ i: f.i, y0: y - 14, y1: y - 2 }); continue;
        }
        if (f.t === 'nota') { out.push({ nota: f, y, x: ux }); y += 30; continue; }
        if (f.t !== 'm' || X[f.d] === undefined || X[f.h] === undefined) continue;
        ux = X[f.d] + 6;
        const alto = f.d === f.h ? 34 : 26;
        if (pila.length) pila[pila.length - 1].n++;
        for (const p of pila) { p.min = Math.min(p.min, X[f.d], X[f.h]); p.max = Math.max(p.max, X[f.d], X[f.h] + (f.d === f.h ? 40 : 0)); }
        if (f.i != null) {
          const a = Math.min(X[f.d], X[f.h]), b = Math.max(X[f.d], X[f.h]) + (f.d === f.h ? 28 : 0), lx = Math.max((f.n || '¿nombre?').length * 5.9, 40), c = f.d === f.h ? a + 29 + lx / 2 : (a + b) / 2;
          rects.push({ i: f.i, y0: y - 15, y1: y + alto - 15, x0: Math.max(2, Math.min(a, c - lx / 2) - 12), x1: Math.max(b, c + lx / 2) + 12 });
        }
        out.push({ m: f, y });
        y += alto;
      }
      while (pila.length) { const p = pila.pop(); out.push({ frag: p, y1: y + 2, abierto: true }); y += 12; }
      const H = Math.max(y + 18, op.min || 150);
      if (op.activa && !op.vista) GEO = { vidas: vidas.map(v => [v[0], X[v[0]]]), filas: rects.slice().sort((a, b) => a.y0 - b.y0), fin: y };
      const s = [`<svg xmlns="http://www.w3.org/2000/svg" class="diag" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">`];
      for (const r of rects) {
        const k = (filas.find(f => f.i === r.i) || {}).k || '';
        const x0 = r.x0 != null ? r.x0 : 2, x1 = r.x1 != null ? Math.min(r.x1, W - 2) : W - 2;
        s.push(`<rect class="fila ${k}${S.sel === r.i && !op.vista ? ' sel' : ''}" data-fila="${r.i}" x="${x0}" y="${r.y0}" width="${x1 - x0}" height="${r.y1 - r.y0}" rx="5"/>`);
      }
      vidas.forEach(v => {
        const cx = X[v[0]], act = op.activa || {};
        const marca = act.desde === v[0] ? ' desde' : act.hacia === v[0] ? ' hacia' : '';
        const [l1, l2] = partirNombre(v[1]);
        s.push(`<g class="vida${marca}"${op.activa ? ` data-vida="${esc(v[0])}"` : ''}><rect class="vida-hit" x="${cx - 50}" y="0" width="100" height="52" rx="8"/>${icono(v[2], cx, 15)}` +
          (l1 ? `<text class="vida-t" x="${cx}" y="38">${esc(l1)}</text>` : '') + `<text class="vida-t" x="${cx}" y="49">${esc(l2)}</text></g>`);
        s.push(`<line class="linea-vida" x1="${cx}" y1="54" x2="${cx}" y2="${H - 6}"/>`);
      });
      for (const o of out) {
        if (o.nota) {
          const w = (o.nota.c || '').length * 5.6 + 18, x0 = o.x, y0 = o.y - 10;
          s.push(`<g class="nota-uml"><polygon points="${x0},${y0} ${x0 + w - 8},${y0} ${x0 + w},${y0 + 8} ${x0 + w},${y0 + 20} ${x0},${y0 + 20}"/><polyline points="${x0 + w - 8},${y0} ${x0 + w - 8},${y0 + 8} ${x0 + w},${y0 + 8}"/><text x="${x0 + 7}" y="${y0 + 14}">${esc(o.nota.c || '')}</text></g>`);
          continue;
        }
        if (o.hueco) { s.push(`<text class="hueco" x="34" y="${o.y}">arrastrá mensajes acá adentro</text>`); continue; }
        if (o.frag) {
          const p = o.frag, izq = isFinite(p.min) ? p.min - 30 : 20, der = isFinite(p.max) ? p.max + 36 : W - 20;
          s.push(`<rect class="frag" x="${izq}" y="${p.y0}" width="${Math.max(der - izq, 120)}" height="${o.y1 - p.y0}" rx="2"/>`);
          const fi = p.f.i != null && op.activa ? ` data-fragi="${p.f.i}" data-fila="${p.f.i}"` : '';
          s.push(`<g class="frag-cab"${fi}><path class="frag-tab" d="M${izq},${p.y0 + 15}h30l6,-6v-9h-36z"/><text class="frag-t" x="${izq + 4}" y="${p.y0 + 11}">${p.f.t}</text>`
            + `<text class="frag-c"${p.f.i != null ? ` data-etq="${p.f.i}"` : ''} x="${izq + 42}" y="${p.y0 + 11}">[${esc(p.f.c || '…')}]</text></g>`);
          if (o.fin != null && op.activa) s.push(`<line class="frag-fin" data-fini="${o.fin}" x1="${izq}" y1="${o.y1}" x2="${izq + Math.max(der - izq, 120)}" y2="${o.y1}"/>`);
          if (o.abierto) s.push(`<text class="frag-c" x="${izq + 4}" y="${o.y1 - 2}">(sin cerrar)</text>`);
          continue;
        }
        const m = o.m, x1 = X[m.d], x2 = X[m.h], y0 = o.y, edit = op.activa && m.i != null;
        const k = (m.k ? ' ' + m.k : '') + (edit && !op.vista && S.sel === m.i ? ' sel' : ''), df = edit ? ` data-fila="${m.i}"` : '', de = edit ? ` data-etq="${m.i}"` : '';
        const nom = m.n ? esc(m.n) : '¿nombre?', cv = m.n ? '' : ' class="vacio"';
        const num = op.numerar && m.num ? `<text class="num" x="6" y="${y0 + 4}">${m.num}</text>` : '';
        if (m.d === m.h) {
          s.push(`<g class="msg${k}"${df}>${num}<polyline points="${x1},${y0} ${x1 + 24},${y0} ${x1 + 24},${y0 + 12} ${x1 + 7},${y0 + 12}" fill="none"/><polygon points="${x1},${y0 + 12} ${x1 + 8},${y0 + 8} ${x1 + 8},${y0 + 16}"/><text${cv}${de} x="${x1 + 29}" y="${y0 + 4}">${nom}</text>`
            + (edit ? `<circle class="asa" data-asa="dh" data-fila="${m.i}" cx="${x1 + 24}" cy="${y0 + 6}" r="5"/>` : '') + '</g>');
        } else {
          const dir = x2 > x1 ? 1 : -1, bx = x2 - dir * 8, largo = Math.abs(x2 - x1) > (m.n || '').length * 5.9 + 10;
          const tx = largo ? (x1 + x2) / 2 : x1 + dir * 6, an = largo ? 'middle' : dir > 0 ? 'start' : 'end';
          s.push(`<g class="msg${k}"${df}>${num}<line x1="${x1}" y1="${y0}" x2="${bx}" y2="${y0}"/><polygon points="${x2},${y0} ${bx},${y0 - 4} ${bx},${y0 + 4}"/><text${cv}${de} x="${tx}" y="${y0 - 4}" text-anchor="${an}">${nom}</text>`
            + (edit ? `<circle class="asa" data-asa="d" data-fila="${m.i}" cx="${x1}" cy="${y0}" r="5"/><circle class="asa" data-asa="h" data-fila="${m.i}" cx="${x2}" cy="${y0}" r="5"/>` : '') + '</g>');
        }
      }
      s.push('</svg>');
      return s.join('');
    }

    // ───────────── El caso de uso, con la plantilla de la cátedra ─────────────
    function tablaCU(c, marcados = []) {
      const u = c.cu, box = (op, v) => op.map(o => `<span class="cb">${o === v ? '☒' : '☐'} ${o}</span>`).join('');
      const pasos = c.pasos.map((t, k) => `<tr class="paso${marcados.includes(k + 1) ? ' marca' : ''}"><td colspan="4">${k + 1}. ${t}</td></tr>`).join('');
      return `<div class="hoja"><div class="hoja-cab"><b>Cátedra Diseño de Sistemas de Información</b><span>${esc(c.origen || '')}</span></div><table class="cu-tabla">
        <tr><td colspan="3"><b>Nombre del Caso de uso:</b> ${esc(u.nombre)}</td><td class="nro"><b>Número:</b> ${esc(u.numero)}</td></tr>
        <tr><td colspan="4"><b>Prioridad:</b> ${box(['Esencial', 'Útil', 'Deseable'], u.prioridad)}</td></tr>
        <tr><td colspan="4"><b>Categoría:</b> ${box(['Esencial', 'Soporte'], u.categoria)}</td></tr>
        <tr><td colspan="4"><b>Complejidad:</b> ${box(['Simple', 'Mediano', 'Complejo', 'Muy Complejo', 'Extremadamente Complejo'], u.complejidad)}</td></tr>
        <tr><td colspan="2"><b>Actor Principal:</b> ${esc(u.principal)}</td><td colspan="2"><b>Actor Secundario:</b> ${esc(u.secundario)}</td></tr>
        <tr><td colspan="4"><b>Tipo de Caso de uso:</b> ${box(['Concreto', 'Abstracto'], u.tipo)}</td></tr>
        <tr><td colspan="4"><b>Objetivo:</b> ${esc(u.objetivo)}</td></tr>
        <tr class="cab"><td colspan="4">Flujo Descripto: ${esc(u.flujo)}</td></tr>
        ${pasos}
        <tr class="cab"><td colspan="4">Flujos Alternativos</td></tr>
        ${c.alt.map((a, k) => `<tr class="alt"><td colspan="4"><b>A${k + 1}.</b> – ${a}</td></tr>`).join('')}
        <tr class="cab"><td colspan="4">Observaciones</td></tr>
        ${c.obs.map((a, k) => `<tr class="alt"><td colspan="4">${k + 1}. ${a}</td></tr>`).join('')}
      </table></div>`;
    }

    // ───────────── Vistas ─────────────
    // la primera miga vuelve al inicio: va como botón visible, para que siempre se vea cómo llegar a los casos
    const migas = partes => `<nav class="migas">${partes.map(([t, go], k) => k === 0 ? `<button class="miga volver" data-ir="${go}">‹ Todos los casos</button>` : go ? `<button class="miga" data-ir="${go}">${esc(t)}</button>` : `<span>${esc(t)}</span>`).join('<span class="sep">›</span>')}</nav>`;
    const hechos = c => delCaso(c).filter(e => (G.ej[e.id] || {}).ok).length;

    function vistaInicio() {
      const casos = Object.keys(D.casos).map(c => {
        const k = D.casos[c], es = delCaso(c), h = hechos(c);
        const ult = es.find(e => e.id === G.cur && !(G.ej[e.id] || {}).ok);   // la parte donde se quedó, si no la terminó
        const sig = ult || es.find(e => !(G.ej[e.id] || {}).ok) || es[0];
        return `<article class="tarjeta caso" data-ir="caso:${c}">
          <div class="t-tit"><span class="etq">${esc(k.origen)}</span><h3>${esc(k.corto)}</h3><p class="cu-nom">CU: ${esc(k.cu.nombre)}</p></div>
          <p>${esc(k.resumen)}</p>
          <div class="avance"><span style="width:${Math.round(100 * h / es.length)}%"></span></div>
          <div class="t-pie"><span class="muted">${h} de ${es.length} partes resueltas</span><button class="btn prim" data-ir="ej:${sig.id}">${h || ult ? 'Seguir' : 'Empezar'} →</button></div>
        </article>`;
      }).join('');
      return `<div class="tarjetas">
          <article class="tarjeta basico-t" data-ir="basico"><div class="t-tit"><span class="etq">Para consultar</span><h3>Lo básico</h3></div>
            <p>Las reglas y las ${D.basico.length} partes que se repiten en todos los diagramas de la cátedra: cómo empieza, buscar y mostrar, estados, crear, confirmar… cada una con su dibujo.</p>
            <div class="t-pie"><span></span><button class="btn" data-ir="basico">Ver lo básico →</button></div></article>
          ${casos}
        </div>`;
    }
    function vistaBasico() {
      const reglas = `<section class="card reglas"><h3>Las reglas de siempre</h3><ul>${D.reglas.map(r => `<li>${r}</li>`).join('')}</ul></section>`;
      const cards = D.basico.map(b => `<section class="card basico" id="dsq-b-${b.id}"><h3>${esc(b.titulo)}</h3><p class="cuando"><b>Cuándo:</b> ${b.cuando}</p>
        ${b.filas.length || b.id === 'vidas' ? `<div class="mini">${diagrama(b.vidas, b.filas.map(f => Object.assign({}, f, { i: null })), { min: 90 })}</div>` : ''}
        <ul>${(b.notas || []).map(n => `<li>${n}</li>`).join('')}</ul>
        ${b.fijo ? `<div class="fijo"><p><b>Siempre igual:</b> ${b.fijo[0]}</p><p><b>Cambia según el caso:</b> ${b.fijo[1]}</p></div>` : ''}
        ${b.variantes && b.variantes.length ? `<p class="variantes"><b>También se ve:</b> ${b.variantes.join(' · ')}</p>` : ''}
        ${D.ejercicios.some(e => e.parte === b.id) ? `<button class="btn chico" data-practicar="${b.id}">Practicar esto →</button>` : ''}</section>`).join('');
      return migas([['Práctica', 'inicio'], ['Lo básico']]) + `<div class="grilla">${reglas}${cards}</div>`;
    }
    function vistaCaso(c) {
      const k = D.casos[c], es = delCaso(c);
      const filas = es.map((e, n) => {
        const st = G.ej[e.id] || {};
        const pasos = e.parte === 'completo' ? 'Pasos 1 a ' + k.pasos.length : pasosTexto(e.pasos);
        return `<button class="parte${st.ok ? ' hecha' : ''}" data-ir="ej:${e.id}"><span class="pn">${st.ok ? '✓' : e.parte === 'completo' ? '★' : n + 1}</span>
          <span class="pt"><b>${esc(e.titulo)}</b><small>${pasos}${(D.basico.find(b => b.id === e.parte) || {}).titulo && e.parte !== 'completo' ? ' · ' + esc(D.basico.find(b => b.id === e.parte).titulo) : ''}</small></span><span class="pi">›</span></button>`;
      }).join('');
      return migas([['Práctica', 'inicio'], [k.corto]]) + `<div class="cols caso-cols">
        <div class="izq"><section class="card"><h3>El caso de uso <span class="muted">· ${esc(k.origen)}</span></h3><p class="muted chico">Escenario que se modela: <b>${esc(k.escenario)}</b>.</p>${tablaCU(k)}</section>
          <section class="card contexto"><h3>Lo que tenés que saber del caso</h3><ul>${k.contexto.map(x => `<li>${x}</li>`).join('')}</ul></section></div>
        <div class="der"><section class="card"><h3>Las partes</h3><p class="muted chico">De a pocos pasos del caso de uso; al final, el caso completo como en el parcial.</p><div class="partes">${filas}</div></section></div></div>`;
    }
    function pasosTexto(p) {
      if (p.length === 1) return `Paso ${p[0]}`;
      return p.every((x, i) => i === 0 || x === p[i - 1] + 1) ? `Pasos ${p[0]} a ${p[p.length - 1]}` : 'Pasos ' + p.join(', ');
    }
    const TIPO = {};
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
    function filasAntes(e) {
      if (!e.antes) return [];
      const a = D.ejercicios.find(x => x.id === e.antes), hay = new Set(e.vidas.map(v => v[0]));
      return a.sol.filter(f => f.t === 'm' && !f.opc && hay.has(f.d) && hay.has(f.h)).map(f => Object.assign({}, f, { i: null, k: 'antes' }));
    }
    const PIEZAS = [['m', 'Mensaje', '<line x1="4" y1="12" x2="36" y2="12"/><polygon class="ll" points="43,12 35,8 35,16"/>'],
      ['auto', 'Autollamada', '<polyline points="8,6 32,6 32,17 15,17"/><polygon class="ll" points="8,17 15,13 15,21"/>'],
      ['loop', 'loop', '<rect x="2" y="3" width="42" height="19"/><path d="M2,11h17l3,-3v-5h-20z"/><text x="4" y="9.5">loop</text>'],
      ['opt', 'opt', '<rect x="2" y="3" width="42" height="19"/><path d="M2,11h14l3,-3v-5h-17z"/><text x="4" y="9.5">opt</text>']];
    const paleta = () => `<div class="paleta"><span class="pal-t">Arrastrá al diagrama<br><span class="muted">o tocá para agregar</span></span>${PIEZAS.map(([id, n, d]) => `<button class="pieza" data-pieza="${id}" title="Arrastralo al lugar del diagrama donde va, o tocalo para agregarlo después de lo seleccionado"><svg viewBox="0 0 46 24">${d}</svg><span>${n}</span></button>`).join('')}</div>`;
    function vistaEjercicio() {
      const e = ej(), st = estadoEj(e.id), k = D.casos[e.caso], es = delCaso(e.caso), n = es.indexOf(e);
      e.vidas.forEach(v => { TIPO[v[0]] = v[2]; });
      const antes = filasAntes(e);
      const filas = antes.concat(st.items.map((f, i) => Object.assign({}, f, { i, k: S.res ? S.res.filas[i] || '' : '' })));
      const opciones = e.vidas.map(v => `<option value="${esc(v[0])}">${esc(v[1])}</option>`).join('');
      const selFila = S.sel != null ? st.items[S.sel] : null;
      const b = D.basico.find(x => x.id === e.parte);
      const res = S.res, ant = es[n - 1], sig = es[n + 1];
      const notas = res ? res.notas.map(x => `<li class="nota ${x.tipo}" ${x.i != null ? `data-fila="${x.i}"` : ''}>${esc(x.txt).replace(/«(.*?)»/g, '<code>$1</code>')}</li>`).join('') : '';
      const resumen = res ? (res.resuelto ? `<div class="res ok">¡Bien! ${res.bien} de ${res.total} mensajes. ${sig ? `<button class="btn prim" data-ir="ej:${sig.id}">Siguiente parte →</button>` : `<button class="btn prim" data-ir="caso:${e.caso}">Volver al caso</button>`}</div>`
        : `<div class="res mal">${res.bien} de ${res.total} mensajes bien. Mirá las marcas en el diagrama.</div>`) : '';
      let sol = '';
      if (S.sol) {
        let c = 0; const fs = e.sol.map(f => f.t === 'm' ? Object.assign({}, f, { i: null, k: f.opc ? 'opc' : '', num: ++c }) : Object.assign({}, f, { i: null }));
        c = 0;
        const pq = e.sol.filter(f => f.t === 'm').map(f => { c++; return `<li${f.opc ? ' class="opc"' : ''}><b>${c}.</b> <code>${esc(f.n)}</code>${f.opc ? ' <span class="muted">(no obligatoria)</span>' : ''}${f.por ? ' — ' + f.por : ''}</li>`; }).join('');
        sol = `<section class="card solucion"><h3>Solución</h3><p class="muted chico">Los mensajes en gris claro no son obligatorios. Se aceptan nombres parecidos (por ejemplo, <i>habilitarPantalla()</i>).</p><div class="lienzo">${diagrama(e.vidas, fs, { numerar: true })}</div><ol class="porque">${pq}</ol></section>`;
      }
      return `${migas([['Práctica', 'inicio'], [k.corto, 'caso:' + e.caso], [e.parte === 'completo' ? 'Caso completo' : `Parte ${n + 1} de ${es.length - 1}`]])}
        <div class="nav-ej"><button class="btn" ${ant ? `data-ir="ej:${ant.id}"` : 'disabled'}>‹ Anterior</button><h2>${esc(e.titulo)}${st.ok ? ' <span class="ok-t">✓ resuelto</span>' : ''}</h2><button class="btn" ${sig ? `data-ir="ej:${sig.id}"` : 'disabled'}>Siguiente ›</button></div>
        <div class="cols"><div class="izq">
          <section class="card consigna"><p><span class="chip">${e.parte === 'completo' ? 'Pasos 1 a ' + k.pasos.length : pasosTexto(e.pasos)}</span> ${e.consigna}</p>
            ${b && e.parte !== 'completo' ? `<p class="repasa">Repasá en lo básico: <button class="linkb" data-ver-basico="${b.id}">${esc(b.titulo)}</button></p>` : ''}
            <div class="pistas">${e.pistas.slice(0, st.pistas).map((p, j) => `<div class="pista"><b>Pista ${j + 1}.</b> ${p}</div>`).join('')}</div></section>
          <section class="card"><h3>Caso de uso <span class="muted">· lo resaltado es lo que modelás</span></h3>${tablaCU(k, e.parte === 'completo' ? [] : e.pasos)}</section>
          <section class="card contexto"><h3>Lo que tenés que saber del caso</h3><ul>${k.contexto.map(x => `<li>${x}</li>`).join('')}</ul></section>
        </div>
        <div class="der"><section class="card armar">
          ${paleta()}
          <p class="ayuda">Soltá la pieza donde va: se acomoda sola a la línea de vida más cercana y entre los mensajes. Escribí el nombre arriba y Enter. Para corregirla, arrastrala o arrastrá sus puntas a otra línea de vida; doble clic para renombrar. También podés tocar la línea de vida que manda y la que recibe.${antes.length ? ' Lo gris es la parte anterior.' : ''}</p>
          <div class="lienzo">${diagrama(e.vidas, filas, { activa: { desde: S.desde, hacia: S.hacia }, min: 260 })}${S.edit != null && st.items[S.edit] ? `<input class="en-diag" data-campo="nombre" placeholder="${st.items[S.edit].t === 'm' ? 'nombreDelMensaje()' : 'condición: por cada cuota…'}" autocomplete="off" spellcheck="false">` : ''}</div>
          <div class="barra">
            <label>De <select data-campo="de"><option value="">—</option>${opciones}</select></label>
            <label>A <select data-campo="a"><option value="">—</option>${opciones}</select></label>
            ${S.edit != null && st.items[S.edit] ? '<span class="en-diag-t">Escribí el nombre en el diagrama, arriba de la flecha.</span>' : '<input data-campo="nombre" placeholder="nombreDelMensaje()" autocomplete="off" spellcheck="false">'}
            <button class="btn prim" data-acc="agregar">${S.edit != null ? 'Guardar' : 'Agregar'}</button>
          </div>
          <div class="sugs">${sugerencias().map(t => `<button class="sug" data-sug="${esc(t)}">${esc(t)}</button>`).join('')}</div>
          <div class="herr">
            <span class="sep"></span>
            <button class="btn" data-acc="subir" ${selFila ? '' : 'disabled'} title="Subir">↑</button><button class="btn" data-acc="bajar" ${selFila ? '' : 'disabled'} title="Bajar">↓</button>
            <button class="btn" data-acc="editar" ${selFila ? '' : 'disabled'}>Editar</button><button class="btn" data-acc="borrar" ${selFila ? '' : 'disabled'} title="Borra lo que está marcado (también con Supr)">Borrar lo marcado</button><button class="btn" data-acc="reiniciar" ${st.items.length ? '' : 'disabled'}>Borrar todo</button>
          </div>
          <div class="acciones">
            <button class="btn" data-acc="pista" ${st.pistas >= e.pistas.length ? 'disabled' : ''}>Pista (${st.pistas}/${e.pistas.length})</button>
            <button class="btn prim" data-acc="corregir">Corregir</button>
            <button class="btn" data-acc="versol">${S.sol ? 'Ocultar solución' : 'Ver solución'}</button>
          </div>
          ${resumen}${notas ? `<ul class="notas">${notas}</ul>` : ''}
        </section>${sol}</div></div>`;
    }

    // ───────────── Armado y eventos ─────────────
    function render(foco) {
      root.innerHTML = `<div class="dsq-cuerpo">${G.vista === 'basico' ? vistaBasico() : G.vista === 'caso' ? vistaCaso(G.caso) : G.vista === 'ej' ? vistaEjercicio() : vistaInicio()}</div><div class="aviso"></div>`;
      if (G.vista === 'ej') {
        $('[data-campo="de"]').value = S.desde || ''; $('[data-campo="a"]').value = S.hacia || '';
        const st = estadoEj(G.cur), inp = $('[data-campo="nombre"]');
        if (S._nombre) inp.value = S._nombre;
        else if (S.edit != null && st.items[S.edit]) { const f = st.items[S.edit]; inp.value = f.t === 'm' ? f.n : f.c || ''; }
        if (S.edit != null) colocarEditor();
        if (foco || S.edit != null) inp.focus({ preventScroll: true });
      }
    }
    function colocarEditor() {
      const L = $('.armar .lienzo'), t = L && L.querySelector(`[data-etq="${S.edit}"]`), inp = $('.en-diag');
      if (!t || !inp) return;
      const r = t.getBoundingClientRect(), R = L.getBoundingClientRect();
      inp.style.left = Math.max(4, Math.min(r.left - R.left + L.scrollLeft - 6, L.scrollWidth - 250)) + 'px';
      inp.style.top = Math.max(2, r.top - R.top + L.scrollTop - 9) + 'px';
    }
    const ir = destino => {
      const [v, id] = destino.split(':');
      S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false, _nombre: '' };
      if (v === 'ej') { G.vista = 'ej'; G.cur = id; G.caso = ej().caso; }
      else if (v === 'caso') { G.vista = 'caso'; G.caso = id; }
      else G.vista = v;
      guardar(); render();
      const top = root.getBoundingClientRect().top + window.scrollY - 70;
      if (window.scrollY > top) window.scrollTo(0, top);
    };
    function nombreLimpio(t) {
      t = t.trim().replace(/…/g, '');
      if (!t) return '';
      if (!/\(.*\)\s*$/.test(t)) t = t.replace(/\(+$/, '') + '()';
      return t;
    }
    function aviso(t) { const a = $('.aviso'); a.textContent = t; a.classList.add('ver'); clearTimeout(aviso.t); aviso.t = setTimeout(() => a.classList.remove('ver'), 2800); }
    function agregar() {
      const st = estadoEj(G.cur), txt = $('[data-campo="nombre"]').value;
      if (S.edit != null) {
        const f = st.items[S.edit];
        if (f.t === 'm') { if (!S.desde || !S.hacia) return aviso('Elegí de qué línea de vida a cuál va.'); const n = nombreLimpio(txt); if (!n) return aviso('Escribí el nombre del mensaje.'); Object.assign(f, { d: S.desde, h: S.hacia, n }); }
        else f.c = txt.trim();
        S.edit = null; S.nuevo = null; S.res = null; S._nombre = ''; guardar(); return render(false);
      }
      if (!S.desde || !S.hacia) return aviso('Primero tocá la línea de vida que manda y la que recibe (o elegilas en De y A).');
      const n = nombreLimpio(txt); if (!n) return aviso('Escribí el nombre del mensaje, por ejemplo ' + (sugerencias()[0] || 'getNombre()') + '.');
      const pos = S.sel != null ? S.sel + 1 : st.items.length;
      st.items.splice(pos, 0, { t: 'm', d: S.desde, h: S.hacia, n });
      S.sel = S.sel != null ? pos : null; S.res = null; S._nombre = '';
      guardar(); render(true);
    }
    function agregarPieza(tipo, pos, vida) {
      const st = estadoEj(G.cur), vs = ej().vidas, idx = id => vs.findIndex(v => v[0] === id);
      if (pos == null) pos = S.sel != null ? S.sel + 1 : st.items.length;
      if (tipo === 'loop' || tipo === 'opt') {
        st.items.splice(pos, 0, { t: tipo, c: '' }, { t: 'fin' });   // el fragmento ya viene cerrado: después se le sueltan los mensajes adentro
      } else {
        const d = vida || S.desde || vs[0][0];
        const h = tipo === 'auto' ? d : !vida && S.hacia && S.hacia !== d ? S.hacia : (vs[idx(d) + 1] || vs[idx(d) - 1])[0];
        st.items.splice(pos, 0, { t: 'm', d, h, n: '' }); S.desde = d; S.hacia = h;
      }
      S.edit = S.sel = S.nuevo = pos; S.res = null; S._nombre = '';
      guardar(); render(true);
    }
    const finDe = (it, i) => { let n = 0; for (let k = i; k < it.length; k++) { if (it[k].t === 'loop' || it[k].t === 'opt') n++; else if (it[k].t === 'fin' && --n === 0) return k; } return i; };
    const inicioDe = (it, j) => { let n = 0; for (let k = j; k >= 0; k--) { if (it[k].t === 'fin') n++; else if ((it[k].t === 'loop' || it[k].t === 'opt') && --n === 0) return k; } return -1; };
    const enSVG = (cx, cy) => { const g = $('.armar .lienzo svg'), m = g && g.getScreenCTM(); return m ? new DOMPoint(cx, cy).matrixTransform(m.inverse()) : null; };
    const sobreLienzo = (cx, cy) => { const l = $('.armar .lienzo'); if (!l) return false; const r = l.getBoundingClientRect(); return cx >= r.left && cx <= r.right && cy >= r.top && cy <= r.bottom; };
    const vidaCerca = x => GEO.vidas.reduce((a, v) => Math.abs(v[1] - x) < Math.abs(a[1] - x) ? v : a)[0];
    const posEn = y => { for (const f of GEO.filas) if ((f.y0 + f.y1) / 2 > y) return f.i; return estadoEj(G.cur).items.length; };
    const yDePos = i => { const f = GEO.filas.find(r => r.i === i); return f ? f.y0 - 1 : (GEO.filas.length ? GEO.filas[GEO.filas.length - 1].y1 + 2 : 66); };
    // Cómo queda el diagrama si se suelta acá: copia de los ítems con el cambio aplicado y cuáles son los movidos
    function planDeArrastre(p, it) {
      const vi = id => GEO.vidas.findIndex(w => w[0] === id), items = it.map(f => Object.assign({}, f));
      let pos = posEn(p.y);
      if (DR.tipo === 'pieza') {
        if (DR.pieza === 'loop' || DR.pieza === 'opt') { items.splice(pos, 0, { t: DR.pieza, c: '' }, { t: 'fin' }); return { items, fant: [pos, pos + 1], clave: 'p' + pos }; }
        const d = vidaCerca(p.x), k = vi(d), h = DR.pieza === 'auto' ? d : (GEO.vidas[k + 1] || GEO.vidas[k - 1])[0];
        items.splice(pos, 0, { t: 'm', d, h, n: '' }); return { items, fant: [pos], clave: `p${pos}|${d}|${h}`, vidas: [d, h] };
      }
      const i = DR.i;
      if (DR.tipo === 'asa') { const f = items[i], v = vidaCerca(p.x); if (DR.lado === 'dh') f.d = f.h = v; else f[DR.lado] = v; return { items, fant: [i], clave: `a${f.d}|${f.h}`, vidas: [f.d, f.h] }; }
      if (DR.tipo === 'fila') {
        const f = items[i], corre = vi(vidaCerca(p.x)) - vi(vidaCerca(DR.sx)), nd = GEO.vidas[vi(f.d) + corre], nh = GEO.vidas[vi(f.h) + corre];
        if (corre && nd && nh) { f.d = nd[0]; f.h = nh[0]; }
        items.splice(i, 1); if (pos > i) pos--; items.splice(pos, 0, f);
        return { items, fant: [pos], clave: `f${pos}|${f.d}|${f.h}`, vidas: [f.d, f.h] };
      }
      if (DR.tipo === 'bloque') {
        const j = finDe(items, i);
        if (pos > i && pos <= j) return { items, fant: [i], clave: 'b' + i };
        const b = items.splice(i, j - i + 1); if (pos > j) pos -= b.length; items.splice(pos, 0, ...b);
        return { items, fant: [pos], clave: 'b' + pos };
      }
      const ini = inicioDe(items, i); items.splice(i, 1); if (pos > i) pos--; pos = Math.max(pos, ini + 1); items.splice(pos, 0, { t: 'fin' });
      return { items, fant: [ini, pos], clave: 'n' + pos };
    }
    // Mientras se arrastra, el diagrama se dibuja como va a quedar (lo movido, resaltado); sin cambiar GEO
    function mostrarArrastre(cx, cy) {
      const L = $('.armar .lienzo'), g = L && L.querySelector('svg'); if (!g || !GEO) return;
      const e = ej(), it = estadoEj(G.cur).items, p = enSVG(cx, cy);
      const plan = p && sobreLienzo(cx, cy) ? planDeArrastre(p, it) : null, clave = plan ? plan.clave : '-';
      if (clave === DR.clave) return;
      DR.clave = clave;
      const base = plan ? plan.items : it;
      const filas = filasAntes(e).concat(base.map((f, i) => Object.assign({}, f, { i, k: plan && plan.fant.includes(i) ? 'fantasma' : '' })));
      g.outerHTML = diagrama(e.vidas, filas, { activa: { desde: null, hacia: null }, min: 260, vista: true });
      if (plan && plan.vidas) plan.vidas.forEach(v => { const x = L.querySelector(`svg .vida[data-vida="${v}"]`); if (x) x.classList.add('cerca'); });
    }
    function soltar(cx, cy) {
      const st = estadoEj(G.cur), p = enSVG(cx, cy);
      if (!p || !GEO || !sobreLienzo(cx, cy)) return render(false);
      const plan = planDeArrastre(p, st.items), pos = plan.fant[0];
      st.items.splice(0, st.items.length, ...plan.items);
      if (DR.tipo === 'pieza') {
        const f = st.items[pos]; if (f.t === 'm') { S.desde = f.d; S.hacia = f.h; }
        S.edit = S.sel = S.nuevo = pos; S.res = null; S._nombre = ''; guardar(); return render(true);
      }
      S.sel = DR.tipo === 'fin' ? null : pos; S.edit = null; S.res = null; guardar(); render(false);
    }
    root.addEventListener('pointerdown', ev => {
      if (G.vista !== 'ej' || ev.button > 0 || ev.target.closest('.en-diag')) return;
      const pz = ev.target.closest('[data-pieza]'), L = ev.target.closest('.armar .lienzo');
      let d = null;
      if (pz) d = { tipo: 'pieza', pieza: pz.dataset.pieza };
      else if (L) {
        const it = estadoEj(G.cur).items, asa = ev.target.closest('[data-asa]'), fin = ev.target.closest('[data-fini]'), cab = ev.target.closest('[data-fragi]'), fil = ev.target.closest('[data-fila]');
        if (asa) d = { tipo: 'asa', i: +asa.dataset.fila, lado: asa.dataset.asa, y: asa.getAttribute('cy') };
        else if (fin) d = { tipo: 'fin', i: +fin.dataset.fini };
        else if (cab) d = { tipo: 'bloque', i: +cab.dataset.fragi };
        else if (fil && it[+fil.dataset.fila]) { const i = +fil.dataset.fila, t = it[i].t; d = { tipo: t === 'm' ? 'fila' : t === 'fin' ? 'fin' : 'bloque', i }; }
      }
      if (!d) return;
      if (d.tipo !== 'pieza') { const q = enSVG(ev.clientX, ev.clientY); if (!q) return; d.sx = q.x; }
      DR = Object.assign(d, { x0: ev.clientX, y0: ev.clientY, movio: false, id: ev.pointerId });
    });
    root.addEventListener('pointermove', ev => {
      if (!DR || ev.pointerId !== DR.id) return;
      if (!DR.movio) {
        if (Math.hypot(ev.clientX - DR.x0, ev.clientY - DR.y0) < 6) return;
        DR.movio = true; try { root.setPointerCapture(DR.id); } catch (e) { /* sin captura */ }
        if (DR.tipo === 'pieza') { const g = document.createElement('div'); g.className = 'dsq dsq-fantasma'; g.innerHTML = $(`[data-pieza="${DR.pieza}"]`).outerHTML; document.body.appendChild(g); DR.fant = g; }
        root.classList.add('arrastrando');
      }
      ev.preventDefault();
      if (DR.fant) { DR.fant.style.left = ev.clientX + 'px'; DR.fant.style.top = ev.clientY + 'px'; }
      mostrarArrastre(ev.clientX, ev.clientY);
    });
    const terminar = (ev, ok) => {
      if (!DR || ev.pointerId !== DR.id) return;
      const d = DR; DR = null;
      if (d.fant) d.fant.remove(); root.classList.remove('arrastrando');
      if (!d.movio) return;
      sinClick = true; setTimeout(() => { sinClick = false; }, 0);
      DR = d; if (ok) soltar(ev.clientX, ev.clientY); else render(false); DR = null;
    };
    root.addEventListener('pointerup', ev => terminar(ev, true));
    root.addEventListener('pointercancel', ev => terminar(ev, false));
    const nombreActual = () => { const i = $('[data-campo="nombre"]'); return i ? i.value : ''; };

    root.addEventListener('click', ev => {
      const t = ev.target.closest('button, [data-vida], [data-fila], [data-ir]');
      if (!t || !root.contains(t) || sinClick) return;
      if (t.disabled) return;
      if (t.dataset.pieza) { agregarPieza(t.dataset.pieza, null, null); return; }
      if (t.dataset.ir) { ev.stopPropagation(); ir(t.dataset.ir); return; }
      if (t.dataset.practicar) { const e = D.ejercicios.find(x => x.parte === t.dataset.practicar); if (e) ir('ej:' + e.id); return; }
      if (t.dataset.verBasico) { G.vista = 'basico'; guardar(); render(); const c = $('#dsq-b-' + t.dataset.verBasico); if (c) { c.scrollIntoView({ block: 'start' }); c.classList.add('brilla'); setTimeout(() => c.classList.remove('brilla'), 1600); } return; }
      if (t.dataset.vida) {
        S._nombre = nombreActual();
        const v = t.dataset.vida;
        if (!S.desde || S.hacia) { S.desde = v; S.hacia = null; } else S.hacia = v;
        render(!!S.hacia); return;
      }
      if (t.dataset.fila !== undefined) {
        const i = +t.dataset.fila, ahora = Date.now(), dos = ultClick.i === i && ahora - ultClick.t < 450;
        ultClick = { i, t: ahora };
        const it = G.vista === 'ej' && t.closest('.armar') ? estadoEj(G.cur).items[i] : null;
        if (dos && it && it.t !== 'fin') {   // doble clic (el dibujo se rehace entre los dos clics): renombrar
          S.edit = S.sel = i; S._nombre = ''; if (it.t === 'm') { S.desde = it.d; S.hacia = it.h; } render(true); return;
        }
        S._nombre = nombreActual(); S.sel = S.sel === i && !dos ? null : i; S.edit = null; render(false); return;
      }
      if (t.dataset.sug) { const inp = $('[data-campo="nombre"]'), s = t.dataset.sug, k = s.indexOf('…'); inp.value = s.replace('…', ''); inp.focus(); if (k >= 0) inp.setSelectionRange(k, k); return; }
      if (G.vista !== 'ej') return;
      const st = estadoEj(G.cur), e = ej();
      const acc = t.dataset.acc; if (!acc) return;
      const i = S.sel;
      if (acc === 'agregar') return agregar();
      if (acc === 'borrar' && i != null) {
        const t0 = st.items[i].t;
        if (t0 === 'loop' || t0 === 'opt') { const j = finDe(st.items, i); if (j > i) st.items.splice(j, 1); }   // se va el cierre; lo de adentro queda
        if (t0 === 'fin') { const k = inicioDe(st.items, i); if (k >= 0) { st.items.splice(i, 1); st.items.splice(k, 1); S.sel = null; S.edit = null; S.res = null; guardar(); render(false); return; } }
        st.items.splice(i, 1); S.sel = st.items.length ? Math.max(0, i - 1) : null; S.edit = null;
      }
      if (acc === 'subir' && i > 0) { [st.items[i - 1], st.items[i]] = [st.items[i], st.items[i - 1]]; S.sel = i - 1; }
      if (acc === 'bajar' && i != null && i < st.items.length - 1) { [st.items[i + 1], st.items[i]] = [st.items[i], st.items[i + 1]]; S.sel = i + 1; }
      if (acc === 'editar' && i != null) { if (st.items[i].t === 'fin') return aviso('El cierre del fragmento no tiene nombre: arrastralo para agrandar o achicar el fragmento.'); S.edit = i; S._nombre = ''; const f = st.items[i]; if (f.t === 'm') { S.desde = f.d; S.hacia = f.h; } }
      if (acc === 'pista') { st.pistas = Math.min(st.pistas + 1, e.pistas.length); guardar(); render(false); return; }
      if (acc === 'corregir') { S.res = C.corregir(st.items, e.sol, e.vidas); if (S.res.resuelto) st.ok = true; guardar(); render(false); const r = $('.res'); if (r) r.scrollIntoView({ block: 'nearest' }); return; }
      if (acc === 'versol') { S.sol = !S.sol; if (S.sol) st.vio = true; guardar(); render(false); if (S.sol) $('.solucion').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
      if (acc === 'reiniciar') { if (st.items.length && !confirm('¿Borrar todo lo que armaste en esta parte?')) return; st.items = []; st.ok = false; st.pistas = 0; S = { desde: null, hacia: null, sel: null, edit: null, res: null, sol: false, _nombre: '' }; guardar(); render(); return; }
      if (['borrar', 'subir', 'bajar', 'editar'].includes(acc)) { S.res = null; guardar(); render(acc === 'editar'); }
    });
    root.addEventListener('change', ev => {
      const c = ev.target.dataset.campo;
      if (c === 'de') { S.desde = ev.target.value || null; S._nombre = nombreActual(); render(false); }
      if (c === 'a') { S.hacia = ev.target.value || null; S._nombre = nombreActual(); render(true); }
    });
    root.addEventListener('keydown', ev => {
      if (ev.target.dataset.campo === 'nombre' && ev.key === 'Enter') { ev.preventDefault(); agregar(); }
      if (ev.key === 'Escape') {
        const it = G.vista === 'ej' ? estadoEj(G.cur).items : [];
        if (S.edit != null && S.nuevo === S.edit && it[S.edit] && it[S.edit].t === 'm' && !it[S.edit].n) { it.splice(S.edit, 1); S.sel = null; guardar(); }
        S.desde = S.hacia = null; S.edit = null; S.nuevo = null; S._nombre = ''; render(false);
      }
      if ((ev.key === 'Delete' || ev.key === 'Backspace') && G.vista === 'ej' && S.sel != null && S.edit == null && !/INPUT|SELECT|TEXTAREA/.test(ev.target.tagName)) { ev.preventDefault(); const b = $('[data-acc="borrar"]'); if (b) b.click(); }
    });
    root.tabIndex = -1;
    render();
  }

  window.DsiSecuencia = { montar };
})();
