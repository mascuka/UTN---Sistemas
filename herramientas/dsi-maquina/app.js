/* Práctica de máquinas de estado (DSI). Se monta dentro de la web: window.DsiMaquina.montar(elemento).
   Los datos (window.DSM_DATOS) y el corrector (window.CorrectorMaquina) vienen en el mismo archivo, que arma armar.py.
   Vistas: inicio (la tira de lo básico y la lista de casos) › caso (sus partes como pasos) › ejercicio (consigna arriba, enunciado en
   pestañas, lienzo y corrección con resumen); y lo básico. El encabezado de la página se ve solo en el inicio.
   El lienzo: estados, inicial y final se arrastran desde la paleta; las transiciones se tiran desde el puntito del
   borde de un nodo hasta otro; doble clic para escribir el nombre o el evento; los textos de las flechas se arrastran. */
(function () {
  'use strict';
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const CLAVE = 'dsi-maquina:v1';
  const ALTO = 34;

  function montar(root) {
    const D = window.DSM_DATOS, C = window.CorrectorMaquina;
    const $ = s => root.querySelector(s);
    let G = { vista: 'inicio', caso: null, cur: null, ej: {} };
    try { const g = JSON.parse(localStorage.getItem(CLAVE) || 'null'); if (g) G = Object.assign(G, g); } catch (e) { /* sin almacenamiento */ }
    G.vista = 'inicio';   // siempre arranca con todos los casos a la vista; «Seguir» lleva a donde se quedó
    if (!D.ejercicios.some(e => e.id === G.cur)) G.cur = null;
    const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(G)); } catch (e) { /* lleno o bloqueado */ } };
    const ej = () => D.ejercicios.find(e => e.id === G.cur);
    const delCaso = c => D.ejercicios.filter(e => e.caso === c);
    const caso = e => D.casos[e.caso];
    function estadoEj(id) {
      let st = G.ej[id];
      if (!st) {
        st = G.ej[id] = { items: [], ok: false, vio: false, pistas: 0, n: 0 };
        const e = D.ejercicios.find(x => x.id === id);
        // En «Las transiciones» los estados ya están (y el inicial y los finales con sus flechas): fijos, se pueden mover
        if (e && e.parte === 'transiciones') {
          const m = caso(e).m, tipo = i => (m.nodos.find(n => n.id === i) || {}).t;
          st.items = C.comoItems(m, t => tipo(t.d) === 'i' || tipo(t.h) === 'f').map(x => Object.assign(x, { fijo: true }));
          st.items.forEach(x => { if (x.t === 'tr') { const s = m.trans.find(t => t.d === x.d && t.h === x.h); if (s && s.lx != null) { x.lx = s.lx; x.ly = s.ly; } } });
        }
      }
      return st;
    }
    let S = { sel: null, edit: null, nuevo: null, res: null, sol: false };
    let DR = null, sinClick = false, ultClick = { id: null, t: 0 };
    root.classList.add('dsm');

    // ───────────── Dibujo ─────────────
    const tam = n => n.t === 'e' ? { w: Math.max(96, String(n.n || '¿nombre?').length * 7.5 + 26), h: ALTO } : { w: n.t === 'f' ? 22 : 16, h: n.t === 'f' ? 22 : 16 };
    function borde(n, hacia) {
      const dx = hacia[0] - n.x, dy = hacia[1] - n.y;
      if (n.t !== 'e') { const d = Math.hypot(dx, dy) || 1, r = n.t === 'f' ? 10.5 : 7.5; return [n.x + dx / d * r, n.y + dy / d * r]; }
      const { w, h } = tam(n);
      if (!dx && !dy) return [n.x, n.y];
      const f = Math.min(dx ? (w / 2) / Math.abs(dx) : 1e9, dy ? (h / 2) / Math.abs(dy) : 1e9);
      return [n.x + dx * f, n.y + dy * f];
    }
    /** El texto de la transición en renglones: los cortes que trae, o antes de «[» y de «/», y a lo sumo ~34 letras por renglón */
    function renglones(ev) {
      const t = String(ev || '');
      if (!t) return [];
      if (t.includes('\n')) return t.split('\n');
      const partes = t.replace(/\s+\[/g, '\n[').replace(/\s+\//g, '\n/').split('\n'), out = [];
      partes.forEach(p => {
        let l = '';
        p.split(' ').forEach(w => { if ((l + ' ' + w).trim().length > 34 && l) { out.push(l); l = w; } else l = (l + ' ' + w).trim(); });
        if (l) out.push(l);
      });
      return out;
    }
    const punta = (x1, y1, x2, y2, k) => {
      const a = Math.atan2(y2 - y1, x2 - x1), l = 9, s = 0.45;
      return `<polyline class="pta${k}" points="${x2 - l * Math.cos(a - s)},${y2 - l * Math.sin(a - s)} ${x2},${y2} ${x2 - l * Math.cos(a + s)},${y2 - l * Math.sin(a + s)}"/>`;
    };
    /** La geometría de una transición: el camino, dónde va la punta y el punto medio (para el texto) */
    function geo(tr, N, grupo) {
      const a = N[tr.d], b = N[tr.h];
      if (!a || !b) return null;
      if (tr.d === tr.h) {
        const { w, h } = tam(a), hw = w / 2, hh = h / 2, x = a.x, y = a.y, lado = tr.lado || ['arriba', 'abajo', 'derecha', 'izq'][grupo.k % 4];
        if (lado === 'abajo') return { d: `M${x - 14},${y + hh} C${x - 26},${y + hh + 32} ${x + 26},${y + hh + 32} ${x + 14},${y + hh + 1}`, p: [x + 19, y + hh + 10, x + 14, y + hh + 1], m: [x, y + hh + 40], an: 'middle' };
        if (lado === 'izq') return { d: `M${x - hw},${y - 8} C${x - hw - 34},${y - 14} ${x - hw - 34},${y + 14} ${x - hw - 1},${y + 8}`, p: [x - hw - 10, y + 11, x - hw - 1, y + 8], m: [x - hw - 38, y + 3], an: 'end' };
        if (lado === 'derecha') return { d: `M${x + hw},${y - 8} C${x + hw + 34},${y - 14} ${x + hw + 34},${y + 14} ${x + hw + 1},${y + 8}`, p: [x + hw + 10, y + 11, x + hw + 1, y + 8], m: [x + hw + 38, y + 3], an: 'start' };
        return { d: `M${x - 14},${y - hh} C${x - 26},${y - hh - 32} ${x + 26},${y - hh - 32} ${x + 14},${y - hh - 1}`, p: [x + 19, y - hh - 10, x + 14, y - hh - 1], m: [x, y - hh - 30], an: 'middle', arriba: true };
      }
      if (tr.pts && tr.pts.length) {
        const pts = tr.pts, s = borde(a, pts[0]), e = borde(b, pts[pts.length - 1]), todos = [s, ...pts, e];
        const mid = Math.floor(todos.length / 2), m = [(todos[mid - 1][0] + todos[mid][0]) / 2, (todos[mid - 1][1] + todos[mid][1]) / 2];
        const pe = todos[todos.length - 2];
        return { d: 'M' + todos.map(p => p.join(',')).join(' L'), p: [pe[0], pe[1], e[0], e[1]], m, an: 'middle' };
      }
      let s, e;
      if (tr.off && tr.off[0] === 'dx') {
        const ta = tam(a), tb = tam(b), sg = v => v > 0 ? 1 : -1, d = tr.off[1];
        s = [a.x + d, a.y + ta.h / 2 * sg(b.y - a.y)]; e = [b.x + d, b.y - tb.h / 2 * sg(b.y - a.y)];
      } else if (tr.off && tr.off[0] === 'dy') {
        const ta = tam(a), tb = tam(b), sg = v => v > 0 ? 1 : -1, d = tr.off[1];
        s = [a.x + ta.w / 2 * sg(b.x - a.x), a.y + d]; e = [b.x - tb.w / 2 * sg(b.x - a.x), b.y + d];
      } else {
        s = borde(a, [b.x, b.y]); e = borde(b, [a.x, a.y]);
        if (grupo.n > 1) {   // varias entre los mismos dos: se separan
          const L = Math.hypot(e[0] - s[0], e[1] - s[1]) || 1, px = -(e[1] - s[1]) / L, py = (e[0] - s[0]) / L;
          const sg = tr.d < tr.h ? 1 : -1, o = (grupo.k - (grupo.n - 1) / 2) * 16 * sg;
          s = [s[0] + px * o, s[1] + py * o]; e = [e[0] + px * o, e[1] + py * o];
        }
      }
      return { d: `M${s[0]},${s[1]} L${e[0]},${e[1]}`, p: [s[0], s[1], e[0], e[1]], m: [(s[0] + e[0]) / 2, (s[1] + e[1]) / 2], an: 'middle' };
    }
    /** Dibuja una máquina: m = { W, H, nodos, trans } (de la solución o los ítems del alumno). op: edit, marcas, sel, linea, cerca */
    function dibujo(m, op = {}) {
      const N = {}; m.nodos.forEach(n => { N[n.id] = n; });
      const marcas = op.marcas || {}, edit = !!op.edit;
      const par = {}, lazos = {};
      m.trans.forEach(t => { if (t.d === t.h) { lazos[t.d] = (lazos[t.d] || 0) + 1; return; } const k = [t.d, t.h].sort().join('|'); par[k] = (par[k] || 0) + 1; });
      const cuenta = {}, s = [`<svg xmlns="http://www.w3.org/2000/svg" class="maq${edit ? ' edit' : ''}" width="${m.W}" height="${m.H}" viewBox="0 0 ${m.W} ${m.H}">`];
      const textos = [];
      m.trans.forEach(t => {
        const k = t.d === t.h ? 'lazo|' + t.d : [t.d, t.h].sort().join('|');
        cuenta[k] = (cuenta[k] || 0); const grupo = { k: cuenta[k]++, n: t.d === t.h ? lazos[t.d] : par[k] };
        const g = geo(t, N, grupo); if (!g) return;
        const cl = (marcas[t.id] ? ' ' + marcas[t.id] : '') + (op.sel === t.id ? ' sel' : '') + (t.fijo ? ' fijo' : '') + (t.k ? ' ' + t.k : '');
        const dt = edit && t.id ? ` data-tr="${esc(t.id)}"` : '';
        s.push(`<g class="tr${cl}"${dt}><path class="tr-hit" d="${g.d}"/><path class="tr-l" d="${g.d}"/>${punta(g.p[0], g.p[1], g.p[2], g.p[3], '')}</g>`);
        const r = renglones(t.ev);
        const vacia = edit && !r.length && N[t.h] && N[t.h].t !== 'f';
        if (r.length || vacia) {
          // Sin lugar elegido: arriba de una flecha acostada, a la derecha de una parada; la del inicial, arriba del círculo
          const nl = Math.max(r.length, 1), A = N[t.d], vx = Math.abs(g.p[2] - g.p[0]), vy = Math.abs(g.p[3] - g.p[1]);
          let lx = g.m[0], ly, an = g.an;
          if (t.lx != null) { lx = t.lx; ly = t.ly; an = 'middle'; }
          else if (A && A.t === 'i') { lx = A.x - 6; ly = A.y - 22 - (nl - 1) * 12; an = 'start'; }
          else if (t.d === t.h) ly = g.arriba ? g.m[1] - (nl - 1) * 12 : g.m[1] - (nl - 1) * 6 + 4;
          else if (vx >= vy) ly = g.m[1] - 8 - (nl - 1) * 12;
          else { lx = g.m[0] + 8; ly = g.m[1] - (nl - 1) * 6 + 4; an = 'start'; }
          const lineas = vacia ? `<tspan x="${lx}" y="${ly}">¿evento?</tspan>` : r.map((l, i) => `<tspan x="${lx}" y="${ly + i * 12}">${esc(l)}</tspan>`).join('');
          textos.push(`<text class="ev${cl}${vacia ? ' vacio' : ''}"${edit && t.id ? ` data-etq="${esc(t.id)}"` : ''} text-anchor="${an}">${lineas}</text>`);
        }
      });
      if (op.linea) s.push(`<line class="unir" x1="${op.linea[0]}" y1="${op.linea[1]}" x2="${op.linea[2]}" y2="${op.linea[3]}"/>`);
      m.nodos.forEach(n => {
        const cl = (marcas[n.id] ? ' ' + marcas[n.id] : '') + (op.sel === n.id ? ' sel' : '') + (op.cerca === n.id ? ' cerca' : '') + (n.fijo ? ' fijo' : '') + (n.k ? ' ' + n.k : '');
        const dn = edit ? ` data-nodo="${esc(n.id)}"` : '';
        if (n.t === 'i') { s.push(`<g class="nodo ini${cl}"${dn}><circle class="hit" cx="${n.x}" cy="${n.y}" r="13"/><circle class="ini-p" cx="${n.x}" cy="${n.y}" r="7"/>${edit ? `<circle class="asa" data-asa="${esc(n.id)}" cx="${n.x + 15}" cy="${n.y}" r="5"/>` : ''}</g>`); return; }
        if (n.t === 'f') { s.push(`<g class="nodo fin${cl}"${dn}><circle class="hit" cx="${n.x}" cy="${n.y}" r="15"/><circle class="fin-a" cx="${n.x}" cy="${n.y}" r="10"/><circle class="fin-p" cx="${n.x}" cy="${n.y}" r="6"/></g>`); return; }
        const { w, h } = tam(n), x0 = n.x - w / 2, y0 = n.y - h / 2;
        const asas = edit ? [[n.x + w / 2, n.y], [n.x, n.y + h / 2], [n.x - w / 2, n.y], [n.x, n.y - h / 2]].map(([ax, ay]) => `<circle class="asa" data-asa="${esc(n.id)}" cx="${ax}" cy="${ay}" r="5"/>`).join('') : '';
        s.push(`<g class="nodo est${cl}"${dn}><rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="12"/><text class="${n.n ? '' : 'vacio'}" x="${n.x}" y="${n.y + 4}" text-anchor="middle">${esc(n.n || '¿nombre?')}</text>${asas}</g>`);
      });
      s.push(...textos, '</svg>');
      return s.join('');
    }
    const comoMaquina = (items, W, H) => ({ W, H, nodos: items.filter(x => x.t !== 'tr'), trans: items.filter(x => x.t === 'tr') });

    // ───────────── El enunciado, como la hoja del parcial ─────────────
    const hoja = (k, titulo) => `<div class="hoja"><div class="hoja-cab"><b>Cátedra Diseño de Sistemas de Información</b><span>${esc(k.origen)}</span></div>
      <p class="hoja-t">${esc(titulo || 'Reglas de negocio')}</p>
      <table class="cu-tabla rn"><tr class="cab"><td>Regla de negocio</td><td>Descripción</td></tr>${k.reglas.map(([t, d]) => `<tr><td><b>${esc(t)}</b></td><td>${d}</td></tr>`).join('')}</table></div>`;

    // ───────────── Vistas ─────────────
    const migas = partes => `<nav class="migas">${partes.map(([t, go], k) => k === 0 ? `<button class="miga volver" data-ir="${go}">‹ Todos los casos</button>` : go ? `<button class="miga" data-ir="${go}">${esc(t)}</button>` : `<span>${esc(t)}</span>`).join('<span class="sep">›</span>')}</nav>`;
    const hechos = c => delCaso(c).filter(e => (G.ej[e.id] || {}).ok).length;
    /* Lo básico en una tira: cada pieza con su dibujito (mismo trazo que los de la web, viewBox 200×100) lleva a su explicación */
    const PIEZA = {
      clase: ['Una clase', 'azul', '<rect x="50" y="10" width="100" height="80" rx="6"/><path d="M50 30h100"/><rect x="68" y="46" width="64" height="28" rx="14" fill="currentColor" fill-opacity=".16"/>'],
      estado: ['Estado', 'ocre', '<rect x="40" y="30" width="120" height="40" rx="20" fill="currentColor" fill-opacity=".14"/><path d="M72 50h56" stroke-opacity=".5"/>'],
      inicial: ['Inicial', 'verde', '<circle cx="42" cy="50" r="11" fill="currentColor"/><path d="M56 50h46M96 44l6 6-6 6"/><rect x="108" y="32" width="76" height="36" rx="18"/>'],
      final: ['Final', 'coral', '<rect x="14" y="32" width="76" height="36" rx="18"/><path d="M92 50h44M130 44l6 6-6 6"/><circle cx="158" cy="50" r="16"/><circle cx="158" cy="50" r="8" fill="currentColor"/>'],
      transicion: ['Transición', 'lila', '<rect x="10" y="52" width="62" height="32" rx="16"/><rect x="128" y="52" width="62" height="32" rx="16"/><path d="M74 68h50M118 62l6 6-6 6"/><path d="M80 44h40" stroke-opacity=".6"/>'],
      guarda: ['Condición', 'turquesa', '<rect x="10" y="52" width="62" height="32" rx="16"/><rect x="128" y="52" width="62" height="32" rx="16"/><path d="M74 68h50M118 62l6 6-6 6"/><path d="M86 24h-6v24h6M114 24h6v24h-6"/>'],
      auto: ['Autotransición', 'azul', '<rect x="56" y="50" width="88" height="36" rx="18"/><path d="M84 50c-8-40 40-40 32 0M110 44l6 6 5-6"/>'],
      automatico: ['Automáticos', 'ocre', '<circle cx="46" cy="50" r="24"/><path d="M46 36v14l10 6"/><path d="M80 50h42M116 44l6 6-6 6"/><rect x="128" y="32" width="62" height="36" rx="18"/>'],
      idayvuelta: ['Ida y vuelta', 'verde', '<rect x="10" y="34" width="62" height="32" rx="16"/><rect x="128" y="34" width="62" height="32" rx="16"/><path d="M74 43h50M118 37l6 6-6 6"/><path d="M126 58H76M82 52l-6 6 6 6"/>'],
      historial: ['Historial', 'coral', '<rect x="40" y="22" width="120" height="56" rx="22"/><circle cx="100" cy="50" r="15"/><path d="M94 42v16M106 42v16M94 50h12"/>']
    };
    const dibPieza = (id, tono) => `<span class="pz-d tono-${(PIEZA[id] || [])[1] || tono || 'azul'}" aria-hidden="true"><svg viewBox="0 0 200 100" fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">${(PIEZA[id] || [])[2] || '<rect x="40" y="30" width="120" height="40" rx="20"/>'}</svg></span>`;
    function vistaInicio() {
      const tira = `<section class="tira-b">
          <div class="tira-t"><h3>Lo básico</h3><p>Las ${D.reglas.length} reglas de la cátedra y las ${D.basico.length} piezas de toda máquina, cada una con su dibujo.</p><button class="linkv" data-ir="basico">Ver lo básico →</button></div>
          <div class="pz-fila">${D.basico.map(b => `<button class="pz-b" data-ir="basico:${b.id}" title="${esc(b.titulo)}">${dibPieza(b.id)}<span>${esc((PIEZA[b.id] || [b.titulo])[0])}</span></button>`).join('')}</div>
        </section>`;
      const enCurso = (ej() || {}).caso;
      const filas = Object.keys(D.casos).map((c, n) => {
        const k = D.casos[c], es = delCaso(c), h = hechos(c);
        const ne = k.m.nodos.filter(x => x.t === 'e').length, nt = k.m.trans.filter(t => t.ok && !t.opc).length;
        const puntos = es.map(e => { const st = G.ej[e.id]; return st && st.ok ? 'ok' : e.id === G.cur ? 'va' : ''; });
        const todo = h === es.length, cur = c === enCurso && !todo;
        const tam = `${ne} estados · ${nt} transiciones`;
        return `<button class="fila${todo ? ' hecha' : ''}${cur ? ' cur' : ''}" data-ir="caso:${c}">
          <span class="fn">${todo ? '✓' : n + 1}</span>
          <span class="ft"><b>${esc(k.corto)}</b><small class="f-pc">${esc(k.origen)}</small><small class="f-cel">${esc((k.origen.match(/20\d\d/) || [k.origen])[0])} · ${tam}</small></span>
          <span class="ftam">${tam}</span>
          <span class="fp" title="${h} de ${es.length} partes resueltas">${puntos.map(x => `<i class="${x}"></i>`).join('')}</span>
          <span class="fi" aria-hidden="true">›</span></button>`;
      }).join('');
      return `${tira}<div class="lista-c">${filas}</div>`;
    }
    const PRACTICA = { clase: 'estados', estado: 'estados', inicial: 'estados', final: 'estados', transicion: 'transiciones', guarda: 'transiciones', auto: 'transiciones', automatico: 'transiciones', idayvuelta: 'transiciones' };
    function vistaBasico() {
      const reglas = `<section class="card reglas"><h3>Las reglas de siempre</h3><ul>${D.reglas.map(r => `<li>${r}</li>`).join('')}</ul></section>`;
      const cards = D.basico.map(b => `<section class="card basico" id="dsm-b-${b.id}"><h3>${esc(b.titulo)}</h3><p class="cuando"><b>Cuándo:</b> ${b.cuando}</p>
        <div class="mini">${dibujo(b.m)}</div>
        <ul>${(b.notas || []).map(n => `<li>${n}</li>`).join('')}</ul>
        ${b.fijo ? `<div class="fijo"><p><b>Siempre igual:</b> ${b.fijo[0]}</p><p><b>Cambia según el caso:</b> ${b.fijo[1]}</p></div>` : ''}
        ${PRACTICA[b.id] ? `<button class="btn chico" data-practicar="${PRACTICA[b.id]}">Practicar esto →</button>` : ''}</section>`).join('');
      return migas([['Práctica', 'inicio'], ['Lo básico']]) + `<div class="grilla">${reglas}${cards}</div>`;
    }
    const tamCaso = k => `${k.m.nodos.filter(n => n.t === 'e').length} estados, ${k.m.trans.filter(t => t.ok && !t.opc).length} transiciones`;
    const empezada = e => e.id === G.cur || ((G.ej[e.id] || {}).items || []).some(x => !x.fijo);
    const chipsCU = k => `<div class="cus">${k.cus.map(c => `<span class="cu-c">${esc(c)}</span>`).join('')}</div>`;
    function vistaCaso(c) {
      const k = D.casos[c], es = delCaso(c);
      const sig = es.find(e => e.id === G.cur && !(G.ej[e.id] || {}).ok) || es.find(e => !(G.ej[e.id] || {}).ok);
      const sub = { estados: 'Estados, inicial y finales', transiciones: 'Con los estados ya puestos', completa: 'Todo junto, como en el parcial' };
      const pasos = es.map((e, n) => {
        const ok = !!(G.ej[e.id] || {}).ok, esSig = !!sig && e.id === sig.id;
        return `${n ? '<span class="paso-f" aria-hidden="true">›</span>' : ''}<button class="paso${ok ? ' hecha' : ''}${esSig ? ' sig' : ''}" data-ir="ej:${e.id}">
          <span class="pn">${ok ? '✓' : e.parte === 'completa' ? '★' : n + 1}</span><b>${esc(e.titulo)}</b><small>${sub[e.parte] || ''}</small>
          <span class="pe">${ok ? 'Resuelta' : esSig ? 'Te toca esta' : ''}${esSig ? `<span class="btn prim">${empezada(e) ? 'Seguir' : 'Empezar'} →</span>` : ''}</span></button>`;
      }).join('');
      return migas([['Práctica', 'inicio'], [k.corto]]) + `<div class="caso-cab"><span class="etq">${esc(k.origen)}</span><h2>${esc(k.corto)}</h2>
          <p class="meta">Clase ${esc(k.clase)} · ${tamCaso(k)}</p><p class="resu">${esc(k.resumen)}</p></div>
        <div class="pasos">${pasos}</div>
        <div class="caso-g"><div><section class="card"><h3>El enunciado <span class="muted">· ${esc(k.dominio)}</span></h3><p class="muted chico">Las reglas que hablan de los estados de <b>${esc(k.clase)}</b>.</p>${hoja(k)}</section></div>
          <div><section class="card contexto"><h3>Lo que tenés que saber del caso</h3><ul>${k.contexto.map(x => `<li>${x}</li>`).join('')}<li>${esc(k.historial)}</li></ul></section>
          <section class="card"><h3>Casos de uso del dominio <span class="muted">· para nombrar los eventos</span></h3>${chipsCU(k)}</section></div></div>`;
    }
    const PIEZAS = [['e', 'Estado', '<rect x="4" y="5" width="38" height="16" rx="6"/>'],
      ['i', 'Inicial', '<circle class="ll" cx="23" cy="13" r="6"/>'],
      ['f', 'Final', '<circle cx="23" cy="13" r="8"/><circle class="ll" cx="23" cy="13" r="4.5"/>']];
    const paleta = (fijos, mas) => `<div class="paleta"><span class="pal-t">Arrastrá al lienzo<br><span class="muted">o tocá para agregar</span></span>${PIEZAS.filter(p => !fijos || p[0] !== 'e').map(([id, n, d]) => `<button class="pieza" data-pieza="${id}" title="Arrastralo al lugar del lienzo donde va, o tocalo para agregarlo"><svg viewBox="0 0 46 26">${d}</svg><span>${n}</span></button>`).join('')}
      <span class="pal-t pal-tr"><svg viewBox="0 0 40 16"><line x1="3" y1="8" x2="34" y2="8"/><polyline points="28,3 35,8 28,13"/></svg><span>Transición: arrastrá desde un <b>puntito</b> del borde de un estado hasta otro</span></span>${mas || ''}</div>`;
    function vistaEjercicio() {
      const e = ej(), st = estadoEj(e.id), k = caso(e), es = delCaso(e.caso), n = es.indexOf(e);
      const res = S.res, ant = es[n - 1], sig = es[n + 1];
      const m = comoMaquina(st.items, k.m.W, k.m.H);
      const editando = S.edit != null ? st.items.find(x => x.id === S.edit) : null;
      const notas = res ? res.notas.map(x => `<li class="nota ${x.tipo}"${x.ref ? ` data-ref="${esc(x.ref)}"` : ''}>${esc(x.txt).replace(/«(.*?)»/g, '<code>$1</code>')}</li>`).join('') : '';
      let resumen = '';
      if (res && res.resuelto) resumen = `<div class="res ok">¡Bien! ${res.bien} de ${res.total}. ${sig ? `<button class="btn prim" data-ir="ej:${sig.id}">Siguiente parte →</button>` : `<button class="btn prim" data-ir="caso:${e.caso}">Volver al caso</button>`}</div>${notas ? `<ul class="notas">${notas}</ul>` : ''}`;
      else if (res) {
        const cuantas = (...ts) => res.notas.filter(x => ts.includes(x.tipo)).length;
        const f = cuantas('falta'), so = cuantas('sobra'), ma = cuantas('mal'), re = cuantas('nombre', 'frag');
        const prim = res.notas.findIndex(x => ['mal', 'sobra', 'falta', 'nombre', 'frag'].includes(x.tipo));
        const g = [f && `<span><b>✗</b> ${f} ${f === 1 ? 'falta' : 'faltan'}</span>`, so && `<span><b>✗</b> ${so} ${so === 1 ? 'sobra' : 'sobran'}</span>`,
          ma && `<span><b>✗</b> ${ma} mal</span>`, re && `<span class="w"><b>~</b> ${re} para revisar</span>`].filter(Boolean).join('');
        const li = notas.match(/<li[\s\S]*?<\/li>/g) || [];
        resumen = `<div class="res-c"><div class="res-h"><big>${res.bien}<small> de ${res.total}</small></big><span class="res-g">${g}</span><span class="res-m">Mirá las marcas en el lienzo</span></div>
          ${prim >= 0 ? `<div class="res-p"><small>Empezá por acá</small><ul class="notas">${li[prim]}</ul></div>` : ''}
          ${li.length > 1 ? `<button class="res-d" data-acc="detalle"><span>${S.det ? 'Ocultar lo demás' : `Ver lo demás (${li.length - (prim >= 0 ? 1 : 0)})`}</span><span aria-hidden="true">${S.det ? '⌃' : '⌄'}</span></button>${S.det ? `<ul class="notas det">${li.filter((x, j) => j !== prim).join('')}</ul>` : ''}` : ''}</div>`;
      }
      let sol = '';
      if (S.sol) {
        const N = {}; k.m.nodos.forEach(x => { N[x.id] = x; });
        const pq = k.m.nodos.filter(x => x.t === 'e').map(x => `<li><code>${esc(x.n)}</code> — ${esc(x.por || '')}</li>`).join('')
          + k.m.trans.filter(t => t.ok).map(t => `<li class="${t.opc ? 'opc' : ''}"><b>${esc(N[t.d].n)} → ${esc(N[t.h].n)}:</b> <i>${esc(t.ev.replace(/\s*\n\s*/g, ' '))}</i>${t.opc ? ' <span class="muted">(no obligatoria)</span>' : ''}${t.por ? ' — ' + esc(t.por) : ''}</li>`).join('');
        sol = `<section class="card solucion"><h3>Solución</h3><p class="muted chico">Los nombres pueden variar (se aceptan «Al día», «AlDia», masculino o femenino y algunos sinónimos). En el texto de cada flecha alcanza con el caso de uso o el método.</p>
          <div class="lienzo sol">${dibujo(k.m)}</div><ul class="porque">${pq}</ul></section>`;
      }
      const sugs = editando && editando.t === 'tr' ? k.cus.map(c => `<button class="sug" data-sug="${esc(c)}">${esc(c)}</button>`).join('') + '<button class="sug" data-sug=" [condición]">[condición]</button><button class="sug" data-sug=" /método()">/método()</button>' : '';
      const tabs = [['enun', 'Enunciado'], ...(e.parte !== 'estados' ? [['cus', 'Casos de uso']] : []), ['saber', 'Lo que tenés que saber', 'Datos']];
      const tab = tabs.some(x => x[0] === S.tab) ? S.tab : 'enun';
      const panel = tab === 'cus' ? `<p class="muted chico">El evento de cada transición es el caso de uso donde pasa el cambio: el número y el nombre, como la cátedra.</p>${chipsCU(k)}`
        : tab === 'saber' ? `<ul>${k.contexto.map(x => `<li>${x}</li>`).join('')}<li>${esc(k.historial)}</li></ul>`
        : `<p class="muted chico">${esc(k.dominio)} · las reglas que hablan de los estados de <b>${esc(k.clase)}</b>.</p>${hoja(k)}`;
      const barra = es.map(x => `<button class="pp${(G.ej[x.id] || {}).ok ? ' ok' : ''}${x.id === e.id ? ' va' : ''}" data-ir="ej:${x.id}" title="${esc(x.titulo)}" aria-label="${esc(x.titulo)}"></button>`).join('');
      return `${migas([['Práctica', 'inicio'], [k.corto, 'caso:' + e.caso], [e.titulo]])}
        <div class="ej-top"><h2>${esc(e.titulo)}${st.ok ? ' <span class="ok-t">✓ resuelto</span>' : ''}</h2><span class="pps">${barra}</span><span class="muted chico pn-t">Parte ${n + 1} de ${es.length}</span>
          <span class="sp"></span><button class="btn" ${ant ? `data-ir="ej:${ant.id}"` : 'disabled'} aria-label="Parte anterior">‹<span class="t"> Anterior</span></button><button class="btn" ${sig ? `data-ir="ej:${sig.id}"` : 'disabled'} aria-label="Parte siguiente"><span class="t">Siguiente </span>›</button></div>
        <section class="consigna-b"><p><span class="chip">Clase ${esc(k.clase)}</span> ${e.consigna}</p>
          ${st.pistas ? `<div class="pistas">${e.pistas.slice(0, st.pistas).map((p, j) => `<div class="pista"><b>Pista ${j + 1}.</b> ${p}</div>`).join('')}</div>` : ''}</section>
        <div class="cols${G.ancho ? ' ancho' : ''}"><div class="izq">
          <section class="card tabs-c${S.verEnun ? ' abierta' : ''}"><div class="tabs-h"><div class="tabs-l" role="tablist">${tabs.map(([id, t, c]) => `<button class="tab${id === tab ? ' on' : ''}" data-tab="${id}" role="tab" aria-selected="${id === tab}">${c ? `<span class="lg">${t}</span><span class="ct">${c}</span>` : t}</button>`).join('')}</div><button class="tab-ver" data-acc="plegar">${S.verEnun ? 'Ocultar ⌃' : 'Ver ⌄'}</button></div>
            <div class="tab-p">${panel}</div></section>
        </div>
        <div class="der"><section class="card armar">
          ${paleta(e.parte === 'transiciones', `<span class="pal-b"><button class="como" data-acc="ayuda">¿Cómo se usa? ${G.ayuda ? '⌃' : '⌄'}</button><button class="como ancho-b" data-acc="ancho" title="${G.ancho ? 'El enunciado vuelve al costado' : 'El lienzo a todo el ancho y el enunciado abajo'}">${G.ancho ? '⤡ Achicar el lienzo' : '⤢ Agrandar el lienzo'}</button></span>`)}
          <p class="ayuda"${G.ayuda ? '' : ' hidden'}>${e.parte === 'transiciones' ? 'Los estados ya están: movelos si querés. ' : 'Soltá el estado donde va y escribí su nombre (Enter). '}Para una transición, arrastrá desde un puntito del borde de un estado hasta el otro y escribí el evento. Doble clic para cambiar un nombre o un evento; los textos de las flechas se pueden arrastrar.</p>
          <div class="lienzo">${dibujo(m, { edit: true, marcas: res ? res.marcas : null, sel: S.sel })}${editando ? `<input class="en-diag${editando.t === 'tr' ? ' ancho' : ''}" data-campo="nombre" placeholder="${editando.t === 'tr' ? (m.nodos.find(x => x.id === editando.d) || {}).t === 'i' ? 'Caso de uso que lo crea /new()' : 'Caso de uso [condición] /método()' : 'NombreDelEstado'}" autocomplete="off" spellcheck="false">` : ''}</div>
          ${sugs ? `<div class="sugs"><span class="muted chico">Tocá para escribir:</span>${sugs}</div>` : ''}
          <div class="herr">
            <span class="sep"></span>
            <button class="btn" data-acc="editar" ${S.sel ? '' : 'disabled'}>Cambiar nombre</button><button class="btn" data-acc="borrar" ${S.sel ? '' : 'disabled'} title="Borra lo que está marcado (también con Supr)">Borrar lo marcado</button><button class="btn" data-acc="reiniciar" ${st.items.some(x => !x.fijo) ? '' : 'disabled'}>Borrar todo</button>
          </div>
          <div class="acciones">
            <button class="btn" data-acc="pista" ${st.pistas >= e.pistas.length ? 'disabled' : ''}>Pista (${st.pistas}/${e.pistas.length})</button>
            <button class="btn prim" data-acc="corregir">Corregir</button>
            <button class="btn" data-acc="versol">${S.sol ? 'Ocultar solución' : 'Ver solución'}</button>
          </div>
          ${resumen}
        </section></div></div>${sol}`;
    }

    // ───────────── Armado y eventos ─────────────
    function render(foco) {
      root.innerHTML = `<div class="dsm-cuerpo">${G.vista === 'basico' ? vistaBasico() : G.vista === 'caso' ? vistaCaso(G.caso) : G.vista === 'ej' ? vistaEjercicio() : vistaInicio()}</div><div class="aviso"></div>`;
      if (G.vista === 'ej' && S.edit != null) {
        const it = estadoEj(G.cur).items.find(x => x.id === S.edit), inp = $('.en-diag');
        if (it && inp) { inp.value = it.t === 'tr' ? it.ev || '' : it.n || ''; colocarEditor(); inp.focus({ preventScroll: true }); inp.select(); }
      }
      if (foco === 'res') { const r = $('.res, .res-c'); if (r) r.scrollIntoView({ block: 'nearest' }); }
      // El encabezado de la página (el de las pestañas) va solo en el inicio: adentro de un caso, las migas alcanzan
      if (root.parentElement) [...root.parentElement.children].forEach(x => { if (x.matches('.pt-cab, .herr-lead')) x.style.display = G.vista === 'inicio' ? '' : 'none'; });
    }
    /** Redibuja solo el lienzo (mientras se arrastra), sin tocar lo demás */
    function redibujar(op = {}) {
      const L = $('.armar .lienzo'), g = L && L.querySelector('svg'); if (!g) return;
      const st = estadoEj(G.cur), k = caso(ej());
      g.outerHTML = dibujo(comoMaquina(st.items, k.m.W, k.m.H), Object.assign({ edit: true, sel: S.sel }, op));
    }
    function colocarEditor() {
      const L = $('.armar .lienzo'), inp = $('.en-diag'); if (!L || !inp) return;
      const t = L.querySelector(`[data-etq="${CSS.escape(S.edit)}"]`) || L.querySelector(`[data-nodo="${CSS.escape(S.edit)}"]`);
      if (!t) return;
      const r = t.getBoundingClientRect(), R = L.getBoundingClientRect(), w = inp.offsetWidth || 240;
      const cx = r.left + r.width / 2 - R.left + L.scrollLeft;
      inp.style.left = Math.max(4, Math.min(cx - w / 2, L.scrollWidth - w - 4)) + 'px';
      inp.style.top = Math.max(2, r.top - R.top + L.scrollTop + r.height / 2 - 15) + 'px';
    }
    const ir = destino => {
      const [v, id] = destino.split(':');
      S = { sel: null, edit: null, nuevo: null, res: null, sol: false };
      if (v === 'ej') { G.vista = 'ej'; G.cur = id; G.caso = ej().caso; }
      else if (v === 'caso') { G.vista = 'caso'; G.caso = id; }
      else G.vista = v;
      guardar(); render();
      const top = root.getBoundingClientRect().top + window.scrollY - 70;
      // «basico:guarda» abre lo básico en esa pieza
      const b = v === 'basico' && id && root.querySelector('#dsm-b-' + CSS.escape(id));
      if (b) { window.scrollTo(0, b.getBoundingClientRect().top + window.scrollY - 90); b.classList.add('resalta'); setTimeout(() => b.classList.remove('resalta'), 1600); }
      else if (window.scrollY > top) window.scrollTo(0, top);
    };
    function aviso(t) { const a = $('.aviso'); if (!a) return; a.textContent = t; a.classList.add('ver'); clearTimeout(aviso.t); aviso.t = setTimeout(() => a.classList.remove('ver'), 2800); }
    const nuevoId = (st, p) => { st.n = (st.n || 0) + 1; let id = p + st.n; while (st.items.some(x => x.id === id)) { st.n++; id = p + st.n; } return id; };
    const limpiar = (it, k) => {
      const t = tam(it);
      it.x = Math.round(Math.max(t.w / 2 + 4, Math.min(k.m.W - t.w / 2 - 4, it.x)));
      it.y = Math.round(Math.max(t.h / 2 + 4, Math.min(k.m.H - t.h / 2 - 4, it.y)));
    };
    function lugarLibre(st, k) {
      const ns = st.items.filter(x => x.t !== 'tr');
      for (let y = 60; y < k.m.H - 30; y += 90) for (let x = 110; x < k.m.W - 80; x += 170) if (!ns.some(n => Math.abs(n.x - x) < 140 && Math.abs(n.y - y) < 60)) return [x, y];
      return [k.m.W / 2, k.m.H / 2];
    }
    function agregarNodo(tipo, x, y) {
      const st = estadoEj(G.cur), k = caso(ej());
      if (x == null) [x, y] = lugarLibre(st, k);
      const it = { t: tipo, id: nuevoId(st, tipo), x, y };
      if (tipo === 'e') it.n = '';
      limpiar(it, k); st.items.push(it);
      S.sel = it.id; S.res = null;
      if (tipo === 'e') { S.edit = it.id; S.nuevo = it.id; }
      guardar(); render();
    }
    function unir(d, h) {
      const st = estadoEj(G.cur), its = st.items, A = its.find(x => x.id === d), B = its.find(x => x.id === h);
      if (!A || !B) return render();
      if (A.t === 'f') return aviso('Del estado final no sale ninguna flecha.'), render();
      if (B.t === 'i') return aviso('Al estado inicial no llega ninguna flecha: sale de él.'), render();
      if (A.t === 'i' && d === h) return render();
      if (A.t === 'i' && its.some(x => x.t === 'tr' && x.d === d)) return aviso('Del inicial sale una sola flecha, al primer estado.'), render();
      if (B.t === 'f' && its.some(x => x.t === 'tr' && x.d === d && x.h === h)) return render();
      const tr = { t: 'tr', id: nuevoId(st, 't'), d, h, ev: '' };
      its.push(tr); S.sel = tr.id; S.res = null;
      if (B.t !== 'f') { S.edit = tr.id; S.nuevo = tr.id; }
      guardar(); render();
    }
    function borrar(id) {
      const st = estadoEj(G.cur), it = st.items.find(x => x.id === id);
      if (!it) return;
      if (it.fijo) return aviso(it.t === 'tr' ? 'Esa flecha ya viene puesta en esta parte.' : 'En esta parte los estados ya vienen puestos: se pueden mover, pero no borrar.');
      st.items = st.items.filter(x => x.id !== id && !(x.t === 'tr' && (x.d === id || x.h === id)));
      S.sel = null; S.edit = null; S.res = null; guardar(); render();
    }
    function guardarEdicion() {
      const st = estadoEj(G.cur), it = st.items.find(x => x.id === S.edit), inp = $('.en-diag');
      if (!it || !inp) { S.edit = null; return; }
      const v = inp.value.trim();
      if (it.t === 'tr') it.ev = v; else it.n = v.replace(/\s+/g, ' ');
      if (it.t === 'e' && !v && S.nuevo === it.id) st.items = st.items.filter(x => x !== it);
      S.edit = null; S.nuevo = null; S.res = null; guardar();
    }
    function cancelarEdicion() {
      const st = estadoEj(G.cur), it = st.items.find(x => x.id === S.edit);
      if (it && S.nuevo === it.id && it.t === 'e' && !it.n) st.items = st.items.filter(x => x !== it);
      S.edit = null; S.nuevo = null; guardar(); render();
    }
    const svgDe = () => $('.armar .lienzo svg');
    function enSVG(cx, cy) {
      const g = svgDe(); if (!g) return null;
      const p = g.createSVGPoint(); p.x = cx; p.y = cy;
      const q = p.matrixTransform(g.getScreenCTM().inverse()); return { x: q.x, y: q.y };
    }
    const sobreLienzo = (cx, cy) => { const l = $('.armar .lienzo'); if (!l) return false; const r = l.getBoundingClientRect(); return cx >= r.left && cx <= r.right && cy >= r.top && cy <= r.bottom; };
    function nodoEn(p) {
      const st = estadoEj(G.cur);
      const ns = st.items.filter(x => x.t !== 'tr').map(n => ({ n, t: tam(n) }));
      const dentro = ns.find(({ n, t }) => Math.abs(p.x - n.x) <= t.w / 2 + 6 && Math.abs(p.y - n.y) <= t.h / 2 + 6);
      if (dentro) return dentro.n;
      const cerca = ns.map(({ n }) => ({ n, d: Math.hypot(p.x - n.x, p.y - n.y) })).sort((a, b) => a.d - b.d)[0];
      return cerca && cerca.d < 30 ? cerca.n : null;
    }

    root.addEventListener('pointerdown', ev => {
      if (G.vista !== 'ej' || ev.button > 0 || ev.target.closest('.en-diag, .sug')) return;   // tocar una sugerencia no cierra lo que se escribe
      if (S.edit != null) { guardarEdicion(); render(); }
      const pz = ev.target.closest('[data-pieza]'), L = ev.target.closest('.armar .lienzo');
      let d = null;
      if (pz) d = { tipo: 'pieza', pieza: pz.dataset.pieza };
      else if (L) {
        const asa = ev.target.closest('[data-asa]'), etq = ev.target.closest('[data-etq]'), nodo = ev.target.closest('[data-nodo]');
        if (asa) d = { tipo: 'unir', id: asa.dataset.asa };
        else if (etq) d = { tipo: 'etq', id: etq.dataset.etq };
        else if (nodo) d = { tipo: 'mover', id: nodo.dataset.nodo };
      }
      if (!d) return;
      const p = enSVG(ev.clientX, ev.clientY);
      if (d.tipo !== 'pieza' && !p) return;
      if (d.tipo === 'mover' || d.tipo === 'etq') {
        const st = estadoEj(G.cur), it = st.items.find(x => x.id === d.id);
        if (!it) return;
        if (d.tipo === 'mover') { d.dx = p.x - it.x; d.dy = p.y - it.y; }
        else { const t = ev.target.closest('text'), b = t.getBBox(); d.dx = p.x - (it.lx != null ? it.lx : b.x + b.width / 2); d.dy = p.y - (it.ly != null ? it.ly : b.y + 10); d.ox = b.x + b.width / 2; d.oy = b.y + 10; }
      }
      DR = Object.assign(d, { x0: ev.clientX, y0: ev.clientY, movio: false, pid: ev.pointerId });
      if (d.tipo === 'unir') ev.preventDefault();
    });
    root.addEventListener('pointermove', ev => {
      if (!DR || ev.pointerId !== DR.pid) return;
      if (!DR.movio) {
        if (Math.hypot(ev.clientX - DR.x0, ev.clientY - DR.y0) < 5) return;
        DR.movio = true; try { root.setPointerCapture(DR.pid); } catch (e) { /* sin captura */ }
        if (DR.tipo === 'pieza') { const g = document.createElement('div'); g.className = 'dsm dsm-fantasma'; g.innerHTML = $(`[data-pieza="${DR.pieza}"]`).outerHTML; document.body.appendChild(g); DR.fant = g; }
        root.classList.add('arrastrando');
      }
      ev.preventDefault();
      if (DR.fant) { DR.fant.style.left = ev.clientX + 'px'; DR.fant.style.top = ev.clientY + 'px'; return; }
      const p = enSVG(ev.clientX, ev.clientY); if (!p) return;
      const st = estadoEj(G.cur), k = caso(ej()), it = st.items.find(x => x.id === DR.id);
      if (DR.tipo === 'mover' && it) { it.x = p.x - DR.dx; it.y = p.y - DR.dy; limpiar(it, k); redibujar(); }
      if (DR.tipo === 'etq' && it) { it.lx = Math.round(p.x - DR.dx); it.ly = Math.round(p.y - DR.dy); redibujar(); }
      if (DR.tipo === 'unir' && it) {
        const b = nodoEn(p), o = b && b.id !== it.id ? borde(it, [b.x, b.y]) : borde(it, [p.x, p.y]);
        redibujar({ linea: [o[0], o[1], p.x, p.y], cerca: b ? b.id : null });
      }
    });
    const terminar = (ev, ok) => {
      if (!DR || ev.pointerId !== DR.pid) return;
      const d = DR; DR = null;
      if (d.fant) d.fant.remove(); root.classList.remove('arrastrando');
      if (!d.movio) { if (d.tipo === 'unir' && ok) S.sel = d.id; return; }
      sinClick = true; setTimeout(() => { sinClick = false; }, 0);
      if (!ok) return render();
      const p = enSVG(ev.clientX, ev.clientY);
      if (d.tipo === 'pieza') { if (p && sobreLienzo(ev.clientX, ev.clientY)) agregarNodo(d.pieza, p.x, p.y); else render(); return; }
      if (d.tipo === 'unir') { const b = p && nodoEn(p); if (b) unir(d.id, b.id); else render(); return; }
      if (d.tipo === 'mover') S.sel = d.id;
      S.res = null; guardar(); render();
    };
    root.addEventListener('pointerup', ev => terminar(ev, true));
    root.addEventListener('pointercancel', ev => terminar(ev, false));

    root.addEventListener('click', ev => {
      if (sinClick) return;
      const t = ev.target.closest('button, [data-ir], [data-nodo], [data-tr], [data-etq], [data-ref], .armar .lienzo svg');
      if (!t || !root.contains(t) || t.disabled) return;
      if (t.dataset.pieza) { agregarNodo(t.dataset.pieza); return; }
      if (t.dataset.ir) { ev.stopPropagation(); ir(t.dataset.ir); return; }
      if (t.dataset.practicar) { const e = D.ejercicios.find(x => x.parte === t.dataset.practicar); if (e) ir('ej:' + e.id); return; }
      if (G.vista !== 'ej') return;
      if (t.dataset.tab) { S.tab = t.dataset.tab; S.verEnun = true; render(); return; }
      const st = estadoEj(G.cur), e = ej();
      const id = t.dataset.nodo || t.dataset.tr || t.dataset.etq;
      if (id) {
        const it = st.items.find(x => x.id === id), ahora = Date.now(), dos = ultClick.id === id && ahora - ultClick.t < 450;
        ultClick = { id, t: ahora };
        if (dos && it && (it.t === 'e' || (it.t === 'tr' && (st.items.find(x => x.id === it.h) || {}).t !== 'f'))) {
          if (it.fijo) return aviso(it.t === 'e' ? 'En esta parte los estados ya tienen nombre.' : 'Esa flecha ya viene puesta.');
          S.sel = S.edit = id; S.nuevo = null; render(); return;
        }
        S.sel = id; S.edit = null; render(); return;
      }
      if (t.dataset.ref) { S.sel = t.dataset.ref; render(); const x = $(`.armar [data-nodo="${CSS.escape(S.sel)}"], .armar [data-tr="${CSS.escape(S.sel)}"]`); if (x) x.scrollIntoView({ block: 'nearest' }); return; }
      if (t.dataset.sug != null) {
        const inp = $('.en-diag'); if (!inp) return;
        const v = t.dataset.sug;
        if (v.startsWith(' ')) inp.value = (inp.value.trim() + v);
        else { const resto = inp.value.replace(/^[^[/]*/, '').trim(); inp.value = v + (resto ? ' ' + resto : ' '); }
        inp.focus(); if (v === ' [condición]') { const i = inp.value.lastIndexOf('condición'); inp.setSelectionRange(i, i + 9); } else if (v === ' /método()') { const i = inp.value.lastIndexOf('método'); inp.setSelectionRange(i, i + 6); }
        return;
      }
      if (t.matches('svg')) { if (S.sel) { S.sel = null; render(); } return; }
      const acc = t.dataset.acc; if (!acc) return;
      if (acc === 'ayuda') { G.ayuda = !G.ayuda; guardar(); render(); return; }
      if (acc === 'ancho') { G.ancho = !G.ancho; guardar(); render(); return; }
      if (acc === 'plegar') { S.verEnun = !S.verEnun; render(); return; }
      if (acc === 'detalle') { S.det = !S.det; render(); return; }
      if (acc === 'borrar' && S.sel) return borrar(S.sel);
      if (acc === 'editar' && S.sel) {
        const it = st.items.find(x => x.id === S.sel);
        if (!it || it.t === 'i' || it.t === 'f') return aviso('El inicial y el final no tienen nombre.');
        if (it.t === 'tr' && (st.items.find(x => x.id === it.h) || {}).t === 'f') return aviso('La flecha al final no lleva texto.');
        if (it.fijo) return aviso('Eso ya viene puesto en esta parte.');
        S.edit = S.sel; S.nuevo = null; render(); return;
      }
      if (acc === 'pista') { st.pistas = Math.min(st.pistas + 1, e.pistas.length); guardar(); render(); return; }
      if (acc === 'corregir') { S.det = false; S.res = C.corregir(st.items, caso(e).m, e.parte); if (S.res.resuelto) st.ok = true; guardar(); render('res'); return; }
      if (acc === 'versol') { S.sol = !S.sol; if (S.sol) st.vio = true; guardar(); render(); if (S.sol) $('.solucion').scrollIntoView({ block: 'start', behavior: 'smooth' }); return; }
      if (acc === 'reiniciar') {
        if (!confirm('¿Borrar todo lo que armaste en esta parte?')) return;
        delete G.ej[e.id]; estadoEj(e.id).pistas = st.pistas;
        S = { sel: null, edit: null, nuevo: null, res: null, sol: false }; guardar(); render(); return;
      }
    });
    root.addEventListener('keydown', ev => {
      if (ev.target.classList && ev.target.classList.contains('en-diag')) {
        if (ev.key === 'Enter') { ev.preventDefault(); guardarEdicion(); render(); }
        else if (ev.key === 'Escape') { ev.preventDefault(); cancelarEdicion(); }
        return;
      }
      if (G.vista !== 'ej') return;
      if (ev.key === 'Escape' && S.sel) { S.sel = null; render(); }
      if ((ev.key === 'Delete' || ev.key === 'Backspace') && S.sel && !/INPUT|SELECT|TEXTAREA/.test(ev.target.tagName)) { ev.preventDefault(); borrar(S.sel); }
    });
    root.tabIndex = -1;
    render();
  }

  window.DsiMaquina = { montar };
})();
