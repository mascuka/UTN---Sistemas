/* Dibujos de las tarjetas de «Teoría jugando»: un SVG por tarjeta (clave "tema/tarjeta"), armado con piezas chicas
   (cajas, flechas, estados, líneas de vida, clases UML, actores…). Todo mide sobre un lienzo de 480 de ancho; los
   colores salen de la web y del tema por clases (b, bc, l, c, ok, mal…), así anda en claro y en oscuro.
   window.DST_DIBUJOS(iconos) devuelve { clave: () => '<svg…>' }. */
window.DST_DIBUJOS = function (ICONOS) {
  'use strict';
  const E = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const W = 480;

  /* ---------- piezas ---------- */
  // texto de una o varias líneas («\n»), centrado en (x, y)
  function T(x, y, t, c = 't', a = 'middle', dy) {
    const ls = String(t).split('\n'), d = dy || (/\bts\b|\btm\b/.test(c) ? 14 : 17), y0 = y - (ls.length - 1) * d / 2;
    return `<text class="${c}" x="${x}" y="${y0}" text-anchor="${a}" dominant-baseline="central">${ls.map((l, i) => `<tspan x="${x}" dy="${i ? d : 0}">${E(l)}</tspan>`).join('')}</text>`;
  }
  // texto con partes de distinta clase en una línea: [[texto, clase], …]
  const TP = (x, y, partes, a = 'middle') => `<text x="${x}" y="${y}" text-anchor="${a}" dominant-baseline="central">${partes.map(([s, c]) => `<tspan class="${c}">${E(s)}</tspan>`).join('')}</text>`;
  const caja = (x, y, w, h, t, c = 'b', tc = 't', r = 9) => `<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}"/>` + (t ? T(x + w / 2, y + h / 2, t, tc) : '');
  const rect = (x, y, w, h, c = 'b', r = 9) => `<rect class="${c}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}"/>`;
  const circ = (x, y, r, c = 'b') => `<circle class="${c}" cx="${x}" cy="${y}" r="${r}"/>`;
  const elip = (x, y, rx, ry, t, c = 'b', tc = 't') => `<ellipse class="${c}" cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/>` + (t ? T(x, y, t, tc) : '');
  const camino = (d, c = 'l') => `<path class="${c}" d="${d}"/>`;
  function punta(x, y, ang, tipo, c = '') {
    const g = d => `<path class="p ${tipo} ${c}" d="${d}" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(ang * 180 / Math.PI).toFixed(1)})"/>`;
    return tipo === 'cerrada' ? g('M0 0L-10 -5L-10 5Z') : tipo === 'abierta' ? g('M-10 -6L0 0L-10 6') : tipo === 'tri' ? g('M0 0L-13 -7.5L-13 7.5Z')
      : tipo === 'rombo' || tipo === 'rombol' ? g('M0 0L-10 -6L-20 0L-10 6Z') : '';
  }
  const LARGO = { cerrada: 9, tri: 13, rombo: 20, rombol: 20, abierta: 0, nada: 0 };
  // flecha recta: o.c color (c, ok, mal, m), o.pun punteada, o.fin / o.ini (cerrada, abierta, tri, rombo, rombol, nada), o.et etiqueta
  function F(x1, y1, x2, y2, o = {}) {
    const ang = Math.atan2(y2 - y1, x2 - x1), fin = o.fin || 'cerrada', ini = o.ini || 'nada';
    const lf = LARGO[fin], li = LARGO[ini];
    const ax = x1 + Math.cos(ang) * li, ay = y1 + Math.sin(ang) * li, bx = x2 - Math.cos(ang) * lf, by = y2 - Math.sin(ang) * lf;
    let h = `<path class="l ${o.c || ''} ${o.pun ? 'pun' : ''} ${o.g ? 'g' : ''}" d="M${ax.toFixed(1)} ${ay.toFixed(1)}L${bx.toFixed(1)} ${by.toFixed(1)}"/>`;
    h += punta(x2, y2, ang, fin, o.c) + (ini !== 'nada' ? punta(x1, y1, ang + Math.PI, ini, o.c) : '');
    if (o.et) h += ET((x1 + x2) / 2 + (o.dx || 0), (y1 + y2) / 2 + (o.dy === undefined ? -10 : o.dy), o.et, o.etc);
    return h;
  }
  // flecha curva (cuadrática con control cx, cy)
  function FC(x1, y1, cx, cy, x2, y2, o = {}) {
    const ang = Math.atan2(y2 - cy, x2 - cx), fin = o.fin || 'cerrada', lf = LARGO[fin];
    const bx = x2 - Math.cos(ang) * lf, by = y2 - Math.sin(ang) * lf;
    let h = `<path class="l ${o.c || ''} ${o.pun ? 'pun' : ''} ${o.g ? 'g' : ''}" d="M${x1} ${y1}Q${cx} ${cy} ${bx.toFixed(1)} ${by.toFixed(1)}"/>` + punta(x2, y2, ang, fin, o.c);
    if (o.et) h += ET((x1 + 2 * cx + x2) / 4 + (o.dx || 0), (y1 + 2 * cy + y2) / 4 + (o.dy || 0), o.et, o.etc);
    return h;
  }
  const ET = (x, y, t, c) => T(x, y, t, 'et ' + (c || ''));
  // ícono de la interfaz (24×24) en (x, y) con tamaño s
  const ICO = (k, x, y, s = 24, c = 'ico') => `<g class="${c}" transform="translate(${x - s / 2} ${y - s / 2}) scale(${s / 24})">${ICONOS[k] || ''}</g>`;
  // estereotipos de análisis
  const bnd = (x, y, r = 12, c = 'est') => `<g class="${c}"><path d="M${x - r - 10} ${y - r + 2}v${2 * r - 4}M${x - r - 10} ${y}h10"/><circle cx="${x}" cy="${y}" r="${r}"/></g>`;
  const ctl = (x, y, r = 12, c = 'est') => `<g class="${c}"><circle cx="${x}" cy="${y}" r="${r}"/><path d="M${x - 3} ${y - r - 4}l6 4-6 4"/></g>`;
  const ent = (x, y, r = 12, c = 'est') => `<g class="${c}"><circle cx="${x}" cy="${y}" r="${r}"/><path d="M${x - r} ${y + r + 3}h${2 * r}"/></g>`;
  const EST = { bnd, ctl, ent };
  // clase de análisis con su ícono y el nombre abajo
  const icoClase = (tipo, x, y, n, c = 'est') => EST[tipo](x, y, 13, c) + T(x, y + 30, n, 'ts');
  // actor (monigote) con la cabeza en (x, y)
  const actor = (x, y, n, c = 'act') => `<g class="${c}"><circle cx="${x}" cy="${y}" r="7"/><path d="M${x} ${y + 7}v16M${x - 11} ${y + 13}h22M${x} ${y + 23}l-9 13M${x} ${y + 23}l9 13"/></g>` + (n ? T(x, y + 50, n, 'ts') : '');
  // estado (rectángulo redondeado) centrado en (x, y)
  const est = (x, y, w, t, c = 'b', tc = 't', h = 36) => caja(x - w / 2, y - h / 2, w, h, t, c, tc, 15);
  const ini = (x, y) => circ(x, y, 8, 'lleno');
  const fin = (x, y) => circ(x, y, 11, 'b') + circ(x, y, 6, 'lleno');
  // clase UML: devuelve el SVG; o.est estereotipo (bnd, ctl, ent o texto «…»), o.at atributos, o.me métodos, o.c clase de la caja
  function clase(x, y, w, n, o = {}) {
    const at = o.at || [], me = o.me || [], hh = o.est ? 40 : 28;
    let h = rect(x, y, w, hh + Math.max(at.length, o.vacio ? 1 : 0) * 16 + (at.length || o.vacio ? 10 : 0) + me.length * 16 + (me.length ? 10 : 0), o.c || 'b', 5);
    if (o.est && EST[o.est]) h += EST[o.est](x + 22, y + hh / 2, 9, 'est chico') + T(x + 38, y + hh / 2, n, 'tb', 'start');
    else if (o.est) h += T(x + w / 2, y + 12, o.est, 'ts') + T(x + w / 2, y + 28, n, 'tb');
    else h += T(x + w / 2, y + hh / 2, n, 'tb');
    let yy = y + hh;
    if (at.length || o.vacio) { h += camino(`M${x} ${yy}h${w}`, 'l fino'); at.forEach((a, i) => { h += T(x + 10, yy + 13 + i * 16, a, o.atc || 'tm', 'start'); }); yy += Math.max(at.length, 1) * 16 + 10; }
    if (me.length) { h += camino(`M${x} ${yy}h${w}`, 'l fino'); me.forEach((m, i) => { h += T(x + 10, yy + 13 + i * 16, m, (o.mec && o.mec[i]) || 'tm', 'start'); }); }
    return h;
  }
  // línea de vida: cabeza en (x, y), línea hasta y2. o.actor monigote; o.est ícono de estereotipo; o.w ancho
  function vida(x, y, n, y2, o = {}) {
    if (o.actor) return actor(x, y + 8, '') + T(x, y + 56, n, 'ts') + camino(`M${x} ${y + 66}V${y2}`, 'l pun m');
    const w = o.w || 108;
    return caja(x - w / 2, y, w, 32, '', o.c || 'b', 't', 6) + (o.est ? EST[o.est](x - w / 2 + 18, y + 16, 7, 'est chico') + T(x + 9, y + 16, n, o.tc || 'tb') : T(x, y + 16, n, o.tc || 'tb')) + camino(`M${x} ${y + 32}V${y2}`, 'l pun m');
  }
  const msg = (x1, x2, y, t, o = {}) => F(x1, y, x2, y, Object.assign({ et: t, dy: -10, etc: 'tm' }, o));
  const ret = (x1, x2, y, t) => F(x1, y, x2, y, { et: t, dy: -10, etc: 'tm', pun: true, fin: 'abierta' });
  const auto = (x, y, t, c = '') => camino(`M${x} ${y}h30v18h-21`, 'l ' + c) + punta(x, y + 18, Math.PI, 'cerrada', c) + T(x + 36, y + 9, t, 'tm et', 'start');
  // fragmento combinado
  function frag(x, y, w, h, tipo, cond, c = '') {
    const tw = tipo.length * 8 + 16;
    return rect(x, y, w, h, 'frag ' + c, 3) + camino(`M${x} ${y + 18}h${tw}l8 -8v-10`, 'l fino') + T(x + 7, y + 10, tipo, 'tb chico', 'start') + (cond ? T(x + tw + 14, y + 11, cond, 'tm', 'start') : '');
  }
  // paquete UML
  const paq = (x, y, w, h, n, c = 'b') => `<path class="${c}" d="M${x} ${y + 16}V${y + 3}a3 3 0 0 1 3-3h${Math.min(w * 0.42, 130)}a3 3 0 0 1 3 3v13h${w - Math.min(w * 0.42, 130) - 6}a3 3 0 0 1 3 3v${h - 19}a3 3 0 0 1-3 3H${x + 3}a3 3 0 0 1-3-3z"/>` + T(x + 10, y + 9, n, 'tb chico', 'start');
  // nota con la esquina doblada
  const nota = (x, y, w, h, t, tc = 'ts') => `<path class="nota" d="M${x} ${y}h${w - 12}l12 12v${h - 12}h-${w}z M${x + w - 12} ${y}v12h12"/>` + T(x + (w - 6) / 2, y + h / 2, t, tc);
  // marcas de bien y mal
  const ok = (x, y, r = 10) => circ(x, y, r, 'marca-ok') + camino(`M${x - r * 0.45} ${y}l${r * 0.3} ${r * 0.35}l${r * 0.6} -${r * 0.7}`, 'l blanco');
  const mal = (x, y, r = 10) => circ(x, y, r, 'marca-mal') + camino(`M${x - r * 0.4} ${y - r * 0.4}l${r * 0.8} ${r * 0.8}M${x + r * 0.4} ${y - r * 0.4}l-${r * 0.8} ${r * 0.8}`, 'l blanco');
  // base de datos
  const bd = (x, y, w, h, t) => `<path class="b" d="M${x} ${y + 8}a${w / 2} 8 0 0 1 ${w} 0v${h - 16}a${w / 2} 8 0 0 1-${w} 0z"/><path class="l fino" d="M${x} ${y + 8}a${w / 2} 8 0 0 0 ${w} 0"/>` + (t ? T(x + w / 2, y + h + 14, t, 'ts') : '');
  // hoja de un diagrama (para «un diagrama adentro de una vista»)
  const hoja = (x, y, w, h, t, c = 'b') => `<path class="${c}" d="M${x} ${y}h${w - 12}l12 12v${h - 12}h-${w}z"/><path class="l fino" d="M${x + w - 12} ${y}v12h12"/>` + (t ? T(x + 8, y + 12, t, 'ts', 'start') : '');
  const svg = (h, cuerpo, pie) => ({ h, svg: `<svg class="dib" viewBox="0 0 ${W} ${h}" role="img" aria-hidden="true">${cuerpo}</svg>`, pie: pie || '' });

  /* ---------- los dibujos ---------- */
  const D = {};

  // ===== PUD =====
  D['pud/pud'] = () => svg(250,
    `<path class="bc" d="M40 72L240 18L440 72Z"/>${T(240, 54, 'PUD', 'tt c')}` + rect(36, 72, 408, 14, 'bc', 3) +
    ['Dirigido por\ncasos de uso', 'Centrado en la\narquitectura', 'Iterativo e\nincremental'].map((t, i) => caja(52 + i * 132, 94, 112, 112, t, 'b', 'tb', 4)).join('') +
    caja(26, 210, 428, 26, 'UML en todos los modelos', 'bs', 'ts', 4),
    'Los tres pilares del PUD: si te preguntan qué lo define, son estos tres.');

  D['pud/dirigido'] = () => svg(170,
    camino('M98 92H468', 'l c grueso') + elip(58, 92, 46, 28, 'Caso\nde uso', 'bc', 'tb') +
    [['Análisis', 'realización'], ['Diseño', 'clases'], ['Implem.', 'componentes'], ['Prueba', 'casos de\nprueba']].map(([n, s], i) => caja(118 + i * 88, 72, 78, 40, n, 'b', 'tb', 7) + T(157 + i * 88, 130, s, 'ts')).join('') +
    T(290, 40, 'el caso de uso es el hilo que recorre todo', 'ts c'),
    'Cada flujo de trabajo parte de los casos de uso; en el análisis, cada CU tiene su realización.');

  D['pud/arquitectura'] = () => svg(175,
    caja(20, 62, 150, 52, 'Casos de uso', 'bc', 'tb') + caja(310, 62, 150, 52, 'Arquitectura', 'bc', 'tb') +
    FC(170, 74, 240, 26, 310, 74, { c: 'c', et: 'guían', dy: -14 }) + FC(310, 102, 240, 150, 170, 102, { c: 'c', et: 'influye en cuáles se eligen', dy: 12 }),
    'Se desarrollan juntos: los casos de uso tienen que encajar en la arquitectura.');

  D['pud/iterativo'] = () => {
    const ciclo = (cx, cy, r) => { const a0 = -60 * Math.PI / 180, a1 = 230 * Math.PI / 180, p = a => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
      const [x0, y0] = p(a0), [x1, y1] = p(a1); return camino(`M${x0.toFixed(1)} ${y0.toFixed(1)}A${r} ${r} 0 1 1 ${x1.toFixed(1)} ${y1.toFixed(1)}`, 'l c') + punta(x1, y1, a1 + Math.PI / 2, 'cerrada', 'c'); };
    let h = '';
    [90, 240, 390].forEach((cx, i) => {
      h += ciclo(cx, 62, 34) + T(cx, 62, 'Iteración\n' + (i + 1), 'ts');
      for (let k = 0; k <= i; k++) h += rect(cx - 38, 168 - k * 22, 76, 18, 'bc', 4);
      h += T(cx, 112, 'R·A·D·I·P', 'tm m');
    });
    h += F(130, 62, 196, 62, { c: 'm' }) + F(280, 62, 346, 62, { c: 'm' }) + T(240, 200, 'cada iteración deja un incremento: el producto crece', 'ts c');
    return svg(212, h, 'Iteración = una pasada por los flujos. Incremento = lo que creció el producto.');
  };

  D['pud/fases'] = () => {
    const fs = ['Inicio', 'Elaboración', 'Construcción', 'Transición'];
    let h = '';
    fs.forEach((f, i) => { const x = 14 + i * 114, el = i === 1;
      h += `<path class="${el ? 'bc' : 'b'}" d="M${x} 30h102l12 22-12 22h-102${i ? 'l12 -22z' : 'z'}"/>` + T(x + 58 + (i ? 6 : 0), 52, f, el ? 'tb c' : 'tb');
      h += `<path class="hito" d="M${x + 112} 86l6 6-6 6-6-6z"/>`; });
    h += T(458, 108, 'hito', 'ts', 'end');
    h += camino('M14 200H466', 'l m') + `<path class="area" d="M14 198C70 196 96 120 160 118S250 150 300 176S420 196 466 197V200H14Z"/>` + T(160, 140, 'peso del análisis', 'tb c');
    return svg(214, h, 'El análisis pesa más en elaboración: ahí se analizan la mayoría de los casos de uso.');
  };

  D['pud/workflows'] = () => {
    const fl = [['Requerimientos', 'Modelo de casos de uso'], ['Análisis', 'Modelo de análisis'], ['Diseño', 'Modelo de diseño'], ['Implementación', 'Modelo de implementación'], ['Prueba', 'Modelo de prueba']];
    let h = '';
    fl.forEach(([w, m], i) => { const y = 12 + i * 42, an = i === 1;
      h += caja(20, y, 160, 32, w, an ? 'bc' : 'b', an ? 'tb c' : 'tb', 7) + F(184, y + 16, 254, y + 16, { c: 'm', et: 'deja', dy: -9, etc: 'ts' }) + caja(258, y, 200, 32, m, 'bs', 't', 7);
      if (i < 4) h += F(100, y + 32, 100, y + 42, { c: 'm' }); });
    return svg(222, h, 'Cada flujo toma el modelo del anterior y lo acerca al código.');
  };

  D['pud/analisis'] = () => svg(180,
    caja(8, 52, 138, 64, 'Requerimientos\n(lenguaje del\ncliente)', 'b', 'ts') + F(148, 84, 180, 84, { c: 'c' }) +
    `<path class="bc" d="M182 36h116l-16 48 16 48H182l16-48z"/>` + T(240, 76, 'Análisis', 'tb c') + T(240, 98, 'refina y\nestructura', 'ts') + F(300, 84, 332, 84, { c: 'c' }) +
    caja(334, 52, 138, 64, 'Modelo de análisis\n(lenguaje del\ndesarrollador)', 'bok', 'ts') + T(403, 140, 'primera aproximación\nal diseño', 'ts c'),
    'Entran los requerimientos como los entiende el cliente; sale una especificación precisa para el desarrollador.');

  D['pud/cu-vs-an'] = () => {
    const filas = [['Lenguaje', 'del cliente', 'del desarrollador'], ['Vista', 'externa (de afuera)', 'interna (de adentro)'], ['Se arma por', 'casos de uso', 'clases y paquetes'],
                   ['Redundancias', 'puede tener', 'no debería tener'], ['Sirve como', 'contrato con el cliente', 'primer corte del diseño']];
    let h = caja(124, 8, 172, 36, 'Modelo de casos de uso', 'bs', 'tb', 6) + caja(302, 8, 172, 36, 'Modelo de análisis', 'bc', 'tb c', 6);
    filas.forEach(([l, a, b], i) => { const y = 52 + i * 34;
      if (i % 2 === 0) h += rect(6, y - 3, 468, 32, 'zebra', 5);
      h += T(14, y + 13, l, 'tb chico', 'start') + T(210, y + 13, a, i === 3 ? 'tmal' : 't') + T(388, y + 13, b, i === 3 ? 'tok' : 't'); });
    return svg(226, h);
  };

  D['pud/trabajadores'] = () => {
    const ts = [['Arquitecto', 'Modelo de análisis y\ndescripción de la\narquitectura'], ['Ingeniero de\ncasos de uso', 'Realizaciones de\nCU–análisis'], ['Ingeniero de\ncomponentes', 'Clases y paquetes\ndel análisis']];
    let h = '';
    ts.forEach(([n, r], i) => { const x = 80 + i * 160;
      h += circ(x, 36, 27, 'bc') + actor(x, 20, '', 'act c') + T(x, 80, n, 'tb') + F(x, 100, x, 128, { c: 'c', et: 'responde por', dx: 44, dy: 0, etc: 'ts' }) + caja(x - 70, 132, 140, 64, r, 'b', 'ts'); });
    return svg(206, h, 'Los tres trabajadores del análisis y de qué artefacto se hace cargo cada uno.');
  };

  D['pud/actividades'] = () => {
    const fila = (y, n, acts) => caja(8, y, 156, acts.length > 1 ? 74 : 34, n, 'bs', 'tb', 7) + acts.map((a, k) => F(166, y + 17 + k * 40, 212, y + 17 + k * 40, { c: 'c' }) + caja(214, y + k * 40, 258, 34, a, 'bc', 't', 17)).join('');
    return svg(204, fila(10, 'Arquitecto', ['Análisis de la arquitectura']) + fila(58, 'Ingeniero de CU', ['Analizar un caso de uso']) +
      fila(106, 'Ingeniero de\ncomponentes', ['Analizar una clase', 'Analizar un paquete']) + T(240, 196, 'en «Analizar un caso de uso» se usan los GRASP', 'ts c'));
  };

  D['pud/dominio'] = () => {
    const zona = (x, t, a, b, s) => rect(x, 12, 228, 186, 'bs', 12) + T(x + 114, 34, t, 'tb c') + caja(x + 24, 54, 180, 34, a, 'b', 't', 7) + caja(x + 24, 96, 180, 34, b, 'b', 't', 7) + T(x + 114, 166, s, 'ts');
    return svg(210, zona(6, 'Dominio del problema', 'Requerimientos', 'Análisis', 'conceptos y reglas\ndel negocio, sin tecnología') +
      zona(246, 'Dominio de la solución', 'Diseño', 'Implementación', 'lenguaje, base de datos,\nplataforma') + ICO('codigo', 452, 34, 18, 'ico m'),
      'El análisis se queda del lado del problema: por eso no decide lenguaje ni base de datos.');
  };

  D['pud/opciones'] = () => {
    const op = [['infinito', 'Mantenerlo', 'consistente toda\nla vida del sistema', 'sistemas complejos'], ['arena', 'Transitorio', 'se deja al\nempezar el diseño', 'complejidad media'], ['prohibido', 'Sin modelo', 'se analiza en\nrequerimientos o diseño', 'sistemas simples']];
    let h = '';
    op.forEach(([ic, t, d, s], i) => { const x = 8 + i * 158;
      h += rect(x, 10, 148, 150, 'b', 12) + ICO(ic, x + 74, 38, 30, 'ico c') + T(x + 74, 70, t, 'tb') + T(x + 74, 104, d, 'ts') + caja(x + 14, 128, 120, 22, s, 'bs', 'ts', 11); });
    h += F(30, 184, 450, 184, { c: 'm', ini: 'cerrada', fin: 'cerrada' }) + T(30, 200, 'más complejo', 'ts', 'start') + T(450, 200, 'más simple', 'ts', 'end');
    return svg(210, h, 'Se elige según el costo y el beneficio.');
  };

  // ===== MODELO DE ANÁLISIS =====
  D['modelo/modelo'] = () => svg(214,
    paq(6, 6, 468, 200, 'Sistema de análisis', 'bs') + paq(24, 44, 206, 150, 'Préstamos') + paq(250, 44, 206, 150, 'Clientes') +
    bnd(66, 96) + ctl(118, 96) + ent(168, 96) + elip(127, 156, 86, 20, 'Realización: Registrar pago', 'bn', 'ts') +
    ent(310, 96) + ent(360, 96) + bnd(410, 96, 12) + elip(353, 156, 86, 20, 'Realización: Alta de cliente', 'bn', 'ts'),
    'Paquetes con clases de análisis y realizaciones adentro; el de más arriba es el sistema de análisis.');

  D['modelo/clase'] = () => svg(210,
    clase(20, 14, 196, 'Préstamo', { est: 'ent', at: ['monto', 'fechaOtorgamiento', 'tasa'], me: ['calcular su saldo', 'conocer sus cuotas'], mec: ['t', 't'] }) +
    F(320, 34, 220, 34, { c: 'c', fin: 'abierta' }) + T(326, 34, 'siempre con un\nestereotipo', 'ts', 'start') +
    F(320, 86, 220, 86, { c: 'c', fin: 'abierta' }) + T(326, 86, 'atributos conceptuales\n(del dominio)', 'ts', 'start') +
    F(320, 150, 220, 150, { c: 'c', fin: 'abierta' }) + T(326, 150, 'responsabilidades,\nno métodos con firma', 'ts', 'start'),
    'Una clase de análisis piensa en el qué, sin tecnología.');

  D['modelo/boundary'] = () => svg(210,
    actor(46, 46, 'Cliente') + F(66, 70, 168, 70, { c: 'm', fin: 'nada' }) + bnd(196, 70, 14, 'est c') + T(196, 104, 'PantallaRegistrarPago', 'ts') +
    bnd(196, 156, 14, 'est c') + T(196, 190, 'InterfazSistemaBancario', 'ts') + F(224, 156, 336, 156, { c: 'm', fin: 'nada' }) +
    caja(340, 132, 128, 48, '«actor»\nSistema bancario', 'bs', 'ts', 6) + nota(300, 32, 170, 60, 'cada interfaz se asocia\ncon al menos un actor'),
    'Pantallas, interfaces con otros sistemas, dispositivos y documentos que se emiten.');

  D['modelo/control'] = () => svg(214,
    bnd(66, 92, 15) + T(60, 126, 'Pantalla', 'ts') + F(92, 92, 194, 92, { c: 'c', et: 'le avisa' }) +
    ctl(222, 92, 17, 'est c') + T(222, 130, 'Gestor', 'tb c') + T(222, 152, 'coordina y\nsecuencia', 'ts') +
    F(248, 82, 352, 50, { c: 'c', et: 'le pide', dy: -8 }) + F(248, 102, 352, 140, { c: 'c' }) + ent(378, 46) + T(378, 80, 'Préstamo', 'ts') + ent(378, 140) + T(378, 174, 'Cuota', 'ts') +
    FC(70, 66, 200, 4, 352, 36, { c: 'mal', pun: true }) + mal(206, 22, 9) + T(206, 46, 'nunca directo', 'tmal chico'),
    'La de control hace de intermediaria: la pantalla no le habla a las entidades.');

  D['modelo/entity'] = () => svg(200,
    caja(8, 36, 148, 70, 'Modelo de dominio\nPréstamo · Cuota\nCliente', 'bs', 'ts') + F(158, 70, 214, 70, { c: 'c', pun: true, fin: 'abierta', et: '«trace»', etc: 'tm' }) +
    icoClase('ent', 250, 60, 'Préstamo', 'est c') + icoClase('ent', 330, 60, 'Cuota', 'est c') + icoClase('ent', 410, 60, 'Cliente', 'est c') +
    bd(300, 128, 60, 44, 'información que dura (persistente)'),
    'Las entidades vienen del dominio: tienen trazabilidad hacia el problema.');

  D['modelo/fabpura'] = () => svg(206,
    rect(6, 10, 226, 186, 'bs', 12) + T(119, 30, 'Vienen del dominio', 'tb') + icoClase('ent', 70, 80, 'Préstamo') + icoClase('ent', 168, 80, 'Cuota') + T(119, 160, 'tienen «trace» hacia\nel dominio del problema', 'ts') +
    rect(248, 10, 226, 186, 'bn', 12) + T(361, 30, 'Fabricación pura', 'tb c') + icoClase('bnd', 312, 80, 'PantallaX', 'est c') + icoClase('ctl', 410, 80, 'GestorX', 'est c') + T(361, 160, 'se inventan para la\nsolución: sin traza', 'ts'),
    'Interfaz y control aparecen recién en el análisis, para que la solución tenga más calidad.');

  D['modelo/realizacion'] = () => svg(232,
    elip(78, 58, 70, 28, 'Registrar pago', 'bc', 'tb') + T(78, 98, 'caso de uso', 'ts') +
    elip(340, 58, 128, 34, 'Realización de CU–análisis\nRegistrar pago', 'bn', 'tb chico') + F(212, 58, 150, 58, { c: 'c', pun: true, fin: 'abierta', et: '«trace»', etc: 'tm' }) +
    F(300, 92, 276, 124, { c: 'm' }) + F(380, 92, 404, 124, { c: 'm' }) +
    hoja(216, 126, 120, 74, '') + rect(232, 146, 34, 18, 'b', 2) + rect(290, 146, 34, 18, 'b', 2) + camino('M266 155h24', 'l fino') + rect(258, 176, 40, 16, 'b', 2) + T(276, 214, 'vista estática', 'ts') +
    hoja(348, 126, 120, 74, '') + camino('M372 140v52M408 140v52M444 140v52', 'l pun m fino') + F(372, 156, 408, 156, { c: 'm' }) + F(408, 176, 444, 176, { c: 'm' }) + T(408, 214, 'vista dinámica', 'ts'),
    'Una colaboración que cuenta cómo se hace el caso de uso con objetos de análisis.');

  D['modelo/paquete'] = () => {
    const nudos = (ox, conex) => { const ps = [[ox + 50, 80], [ox + 140, 74], [ox + 60, 150], [ox + 150, 146]]; let h = conex.map(([a, b]) => camino(`M${ps[a][0]} ${ps[a][1]}L${ps[b][0]} ${ps[b][1]}`, 'l c')).join(''); ps.forEach(([x, y]) => { h += circ(x, y, 11, 'bc'); }); return h; };
    return svg(214, paq(14, 34, 196, 150, 'Préstamos') + paq(270, 34, 196, 150, 'Clientes') + nudos(24, [[0, 1], [0, 2], [1, 3], [2, 3], [0, 3], [1, 2]]) + nudos(280, [[0, 1], [0, 2], [1, 3], [2, 3], [0, 3]]) +
      camino('M174 146C220 120 260 120 330 80', 'l m pun') + T(120, 204, 'mucho adentro: alta cohesión', 'tok chico') + T(368, 204, 'poco afuera: bajo acoplamiento', 'tok chico'));
  };

  D['modelo/arqdesc'] = () => {
    let h = rect(8, 14, 208, 150, 'bs', 10);
    for (let f = 0; f < 4; f++) for (let c = 0; c < 6; c++) { const k = f * 6 + c, dest = [2, 9, 16].includes(k); h += rect(22 + c * 32, 28 + f * 33, 22, 22, dest ? 'bc' : 'tenue', 4); }
    h += F(222, 90, 270, 90, { c: 'c' }) + ['las divisiones en paquetes', 'las clases clave', 'las realizaciones críticas'].map((t, i) => caja(276, 30 + i * 44, 196, 34, t, 'bc', 't', 7)).join('');
    return svg(176, h, 'La vista del modelo de análisis con lo que importa para la arquitectura.');
  };

  // ===== UML 2.0 =====
  D['uml/uml'] = () => svg(214,
    camino('M154 52L204 82M326 52L276 82M154 156L204 126M326 156L276 126', 'l m') + circ(240, 104, 44, 'bc') + T(240, 104, 'UML', 'tt c') +
    [['ojo', 'Visualizar', 96, 44], ['doc', 'Especificar', 384, 44], ['martillo', 'Construir', 96, 164], ['libro', 'Documentar', 384, 164]]
      .map(([ic, t, x, y]) => caja(x - 64, y - 22, 128, 44, '', 'b', 't', 22) + ICO(ic, x - 42, y, 20, 'ico c') + T(x - 26, y, t, 'tb', 'start')).join(''),
    'Un lenguaje para dibujar los modelos. No dice qué hacer ni cuándo: eso es el PUD.');

  D['uml/mvd'] = () => svg(226,
    rect(6, 6, 468, 212, 'bs', 12) + T(18, 24, 'Modelo de análisis', 'tb c', 'start') +
    rect(20, 40, 214, 166, 'b', 10) + T(127, 58, 'Vista estática', 'tb') + hoja(36, 74, 182, 118, 'Diagrama de clases') + clase(66, 106, 122, 'Préstamo', { c: 'bc', vacio: true }) +
    rect(246, 40, 214, 166, 'b', 10) + T(353, 58, 'Vista dinámica', 'tb') + hoja(260, 74, 92, 118, 'Secuencia') + hoja(360, 74, 92, 118, 'Comunicación') +
    caja(270, 104, 72, 24, ':Préstamo', 'bc', 'tm', 4) + camino('M306 128v52', 'l pun m') + caja(370, 104, 72, 24, ':Préstamo', 'bc', 'tm', 4) + camino('M406 128v26', 'l fino') + caja(374, 154, 64, 22, ':Cuota', 'b', 'tm', 4),
    'La misma clase aparece en varias vistas; cada vista se dibuja con uno o más diagramas.');

  D['uml/bloques'] = () => svg(208,
    caja(20, 12, 440, 40, 'Mecanismos comunes', 'bs', 'tb', 8) + rect(20, 60, 440, 40, 'bs', 8) + TP(240, 80, [['Reglas  ', 'tb'], ['nombres · alcance · visibilidad · integridad · ejecución', 'ts']]) +
    rect(20, 108, 440, 90, 'bc', 8) + T(240, 126, 'Bloques de construcción', 'tb c') +
    ['Elementos', 'Relaciones', 'Diagramas'].map((t, i) => caja(36 + i * 140, 142, 128, 44, t, 'b', 'tb', 6)).join(''),
    'De qué está hecho UML: los bloques, las reglas para combinarlos y los mecanismos comunes.');

  D['uml/mecanismos'] = () => svg(212,
    [['Especificaciones', 'lo que dice cada\nelemento por detrás'], ['Adornos', 'detalles a la vista:\nvisibilidad, multiplicidad'], ['Divisiones comunes', 'clase y objeto,\ninterfaz e\nimplementación']]
      .map(([t, d], i) => rect(8 + i * 158, 8, 148, 88, 'b', 10) + T(82 + i * 158, 28, t, 'tb') + T(82 + i * 158, 64, d, 'ts')).join('') +
    rect(8, 106, 464, 98, 'bc', 10) + T(240, 124, 'Mecanismos de extensibilidad', 'tb c') +
    [['«estereotipo»', 'un tipo nuevo'], ['{etiqueta = valor}', 'una propiedad nueva'], ['{restricción}', 'una regla nueva']]
      .map(([t, d], i) => caja(22 + i * 150, 140, 138, 30, t, 'b', 'tm', 15) + T(91 + i * 150, 188, d, 'ts')).join(''));

  D['uml/estereotipo'] = () => svg(204,
    caja(180, 10, 120, 40, 'Clase', 'b', 'tb', 5) +
    [['bnd', '«boundary»', 80], ['ctl', '«control»', 240], ['ent', '«entity»', 400]].map(([e, t, x]) => F(240, 50, x, 104, { c: 'c', fin: 'abierta' }) + caja(x - 70, 106, 140, 54, '', 'bc', 't', 8) + EST[e](x - 38, 133, 12, 'est c') + T(x + 14, 133, t, 'tm')).join('') +
    T(240, 186, 'entre « » o con su ícono · también «include» y «trace»', 'ts'),
    'Un estereotipo crea un tipo nuevo de elemento a partir de uno que ya existe.');

  D['uml/estructura'] = () => {
    const panel = (x, y, t, cont, no) => rect(x, y, 146, 96, 'b', 10) + cont + T(x + 73, y + 80, t, 'tb') + (no ? T(x + 73, y + 112, 'no se usa en el análisis', 'ts m') : '');
    return svg(244,
      panel(8, 8, 'Clases', rect(26, 20, 44, 34, 'b', 3) + camino('M26 32h44M70 37h38', 'l fino') + rect(108, 20, 44, 34, 'b', 3) + camino('M108 32h44', 'l fino')) +
      panel(167, 8, 'Objetos', caja(187, 24, 106, 28, 'p1:Préstamo', 'bs', 'tm', 4) + camino('M200 46h80', 'l fino')) +
      panel(326, 8, 'Paquetes', paq(362, 18, 76, 44, '')) +
      panel(88, 128, 'Componentes', rect(128, 140, 66, 40, 'b', 3) + rect(120, 148, 16, 8, 'b', 1) + rect(120, 164, 16, 8, 'b', 1), true).replace('y="240"', 'y="236"') +
      panel(247, 128, 'Despliegue', `<path class="b" d="M290 152h56v30h-56z M290 152l10-10h56l-10 10z M346 182l10-10v-30l-10 10z"/>`, true),
      'Los diagramas de estructura muestran lo estático.');
  };

  D['uml/comportamiento'] = () => {
    const panel = (x, y, t, cont, c = 'b') => rect(x, y, 228, 98, c, 10) + cont + T(x + 114, y + 84, t, c === 'bc' ? 'tb c' : 'tb');
    return svg(218,
      panel(8, 8, 'Casos de uso', actor(50, 22, '') + camino('M66 40L120 40', 'l') + elip(170, 40, 56, 18, 'Registrar pago', 'b', 'ts')) +
      panel(244, 8, 'Actividad', ini(262, 40) + F(270, 40, 284, 40) + caja(286, 26, 70, 28, 'Validar', 'b', 'ts', 12) + F(356, 40, 372, 40) + `<path class="b" d="M384 28l12 12-12 12-12-12z"/>` + F(396, 40, 412, 30) + F(396, 40, 412, 52)) +
      panel(8, 112, 'Máquina de estados', ini(28, 146) + F(36, 146, 52, 146) + est(94, 146, 82, 'Pendiente', 'b', 'ts', 28) + F(136, 146, 154, 146) + est(194, 146, 76, 'Pagada', 'b', 'ts', 28)) +
      panel(244, 112, 'Interacción (un subgrupo)', camino('M280 128v44M340 128v44M400 128v44', 'l pun m') + rect(266, 120, 28, 12, 'b', 2) + rect(326, 120, 28, 12, 'b', 2) + rect(386, 120, 28, 12, 'b', 2) + F(280, 144, 340, 144) + F(340, 162, 400, 162), 'bc'),
      'Los de comportamiento muestran lo dinámico; los de interacción son un subgrupo.');
  };

  D['uml/interaccion'] = () => svg(222,
    vida(40, 10, ':Pantalla', 160, { w: 72, tc: 'tm' }) + vida(122, 10, ':Gestor', 160, { w: 72, tc: 'tm' }) + vida(204, 10, ':Cuota', 160, { w: 66, tc: 'tm' }) +
    msg(40, 122, 70, 'opcion()') + msg(122, 204, 100, 'buscar()') + msg(122, 204, 132, 'getMonto()') + T(122, 186, 'Secuencia: el orden\nen el tiempo', 'tb chico') +
    camino('M346 54H396M434 68V128', 'l') + caja(262, 40, 84, 28, ':Pantalla', 'b', 'tm', 5) + caja(396, 40, 76, 28, ':Gestor', 'b', 'tm', 5) + caja(398, 128, 72, 28, ':Cuota', 'b', 'tm', 5) +
    F(352, 32, 390, 32, { c: 'c' }) + T(371, 18, '1: opcion()', 'tm c') + F(446, 76, 446, 120, { c: 'c' }) + T(426, 98, '1.1: buscar()', 'tm c', 'end') +
    T(370, 186, 'Comunicación: los enlaces\ny mensajes numerados', 'tb chico'),
    'Muestran lo mismo de dos formas: los dos muestran objetos, no clases.');

  D['uml/dependencia'] = () => svg(150,
    caja(24, 40, 150, 46, 'GestorX', 'b', 'tb', 5) + F(176, 63, 302, 63, { pun: true, fin: 'abierta', c: 'c', et: 'usa', etc: 'tb c' }) + caja(306, 40, 150, 46, 'Fecha', 'b', 'tb', 5) +
    T(240, 116, 'calcularMora(f: Fecha) → la usa en un método, no la guarda', 'tm'),
    'Relación de uso: si cambia Fecha, puede afectar al gestor.');

  D['uml/asociacion'] = () => svg(150,
    caja(24, 40, 150, 46, 'Préstamo', 'b', 'tb', 5) + camino('M174 63H306', 'l g') + T(184, 50, '1', 'tm', 'start') + T(298, 50, '1..*', 'tm', 'end') + T(240, 78, 'tiene', 'ts') + caja(306, 40, 150, 46, 'Cuota', 'b', 'tb', 5) +
    T(240, 116, 'un enlace estable: cada préstamo conoce sus cuotas', 'ts'),
    'Línea continua, con multiplicidad en cada punta.');

  D['uml/agregacion'] = () => svg(150,
    caja(24, 40, 150, 46, 'Equipo', 'b', 'tb', 5) + F(306, 63, 174, 63, { fin: 'rombo', g: true }) + T(198, 50, '0..1', 'tm', 'start') + T(298, 50, '*', 'tm', 'end') + caja(306, 40, 150, 46, 'Jugador', 'b', 'tb', 5) +
    T(240, 116, 'todo y parte: el jugador existe sin el equipo y puede cambiarse', 'ts'),
    'Rombo vacío del lado del todo.');

  D['uml/composicion'] = () => svg(150,
    caja(24, 40, 150, 46, 'Factura', 'b', 'tb', 5) + F(306, 63, 174, 63, { fin: 'rombol', g: true }) + T(198, 50, '1', 'tm', 'start') + T(298, 50, '1..*', 'tm', 'end') + caja(306, 40, 150, 46, 'DetalleFactura', 'b', 'tb', 5) +
    T(240, 116, 'el detalle pertenece a una sola factura y vive y muere con ella', 'ts'),
    'Rombo lleno del lado del todo.');

  D['uml/generalizacion'] = () => svg(190,
    caja(170, 12, 140, 44, 'Préstamo', 'bc', 'tb c', 5) + camino('M113 130V98H367V130', 'l') + F(240, 98, 240, 56, { fin: 'tri' }) + T(254, 80, 'es un', 'ts', 'start') +
    caja(18, 130, 190, 44, 'PréstamoPersonal', 'b', 'tb', 5) + caja(272, 130, 190, 44, 'PréstamoHipotecario', 'b', 'tb', 5),
    'Los hijos heredan del padre: el triángulo vacío apunta al padre.');

  D['uml/realizacion-rel'] = () => svg(190,
    clase(160, 12, 160, 'Notificador', { est: '«interface»', c: 'bc' }) + F(240, 128, 240, 54, { pun: true, fin: 'tri' }) + T(254, 92, 'cumple el contrato', 'ts', 'start') +
    caja(160, 128, 160, 42, 'ServicioMail', 'b', 'tb', 5),
    'Línea punteada con triángulo vacío: uno especifica, el otro cumple.');

  // ===== MÁQUINA DE ESTADOS =====
  D['me/maquina'] = () => svg(196,
    ini(18, 60) + F(26, 60, 50, 60) + est(98, 60, 92, 'Solicitado') + F(144, 60, 166, 60) + est(214, 60, 96, 'Programado') + F(262, 60, 284, 60) + est(324, 60, 76, 'Vigente') + F(362, 60, 382, 60) + est(428, 60, 88, 'Finalizado', 'bok') +
    F(120, 78, 190, 124, { c: 'mal' }) + est(222, 140, 88, 'Anulado', 'bmal') + F(266, 140, 300, 140) + fin(312, 140) + F(426, 78, 322, 134) +
    T(98, 108, 'evaluación\nnegativa', 'ts'),
    'La vida de un Préstamo: cada flecha es un cambio que permiten las reglas del negocio.');

  D['me/estado'] = () => svg(178,
    est(240, 84, 176, 'Vigente', 'bc', 'tt c', 64) + T(96, 26, 'cumple una condición:\ntiene cuotas por pagar', 'ts') + F(110, 46, 160, 66, { c: 'm', fin: 'abierta' }) +
    T(390, 26, 'espera un evento:\nque se pague una cuota', 'ts') + F(374, 46, 324, 66, { c: 'm', fin: 'abierta' }) + T(240, 150, 'se nombra con un adjetivo: cómo está el objeto', 'ts c'),
    'Un estado es una situación en la vida del objeto.');

  D['me/transicion'] = () => svg(140,
    est(60, 64, 100, 'Pendiente') + F(110, 64, 372, 64, { et: '3. Registrar pago de cuota /pagar()', etc: 'tm', dy: -14, g: true }) + est(420, 64, 96, 'Pagada', 'bok') +
    T(240, 112, 'ocurre el evento → el objeto pasa al otro estado', 'ts'));

  D['me/evento'] = () => svg(150,
    est(70, 74, 108, 'Pendiente') + F(124, 74, 352, 74, { g: true }) + est(406, 74, 100, 'Pagada', 'bok') +
    TP(238, 48, [['3. Registrar pago de cuota', 'tb c'], [' /pagar()', 'tm m']]) + camino('M134 60H316', 'l c') +
    T(240, 118, 'el evento: el caso de uso, con su número, en el que pasa el cambio', 'ts c'));

  D['me/guarda'] = () => svg(200,
    est(78, 100, 110, 'Solicitada') + T(78, 50, 'evento de las dos:\n2. Evaluar solicitud', 'ts') +
    F(134, 92, 332, 46) + TP(222, 44, [['[exitosa]', 'tb c'], [' /programar()', 'tm']]) + est(392, 40, 116, 'Programada', 'bok') +
    F(134, 108, 332, 154) + TP(222, 158, [['[negativa]', 'tb c'], [' /anular()', 'tm']]) + est(392, 160, 116, 'Anulada', 'bmal'),
    'El mismo caso de uso lleva a dos estados: la condición decide cuál.');

  D['me/accion'] = () => svg(214,
    est(70, 50, 108, 'Pendiente') + F(124, 50, 356, 50, { g: true }) + est(410, 50, 100, 'Pagada', 'bok') +
    TP(240, 28, [['3. Registrar pago ', 'tm m'], ['/pagar()', 'tb c']]) + camino('M306 40C312 80 330 96 336 112', 'l c pun') +
    clase(268, 114, 160, 'Cuota', { at: ['fechaVencimiento', 'monto'], me: ['pagar()'], mec: ['tb c'] }) +
    T(130, 156, 'el método está en la clase\nde la máquina y aparece\nen alguna secuencia', 'ts'),
    'La acción es el método que hace el cambio.');

  D['me/notacion'] = () => svg(206,
    caja(36, 30, 36, 34, '3.', 'bs', 'tm') + caja(80, 30, 306, 34, 'Registrar pago de cuota de un préstamo', 'bc', 'tm') +
    T(54, 82, 'número', 'ts') + T(233, 82, 'evento: el caso de uso', 'tb c') +
    caja(110, 110, 172, 34, '[es la última cuota]', 'b', 'tm') + caja(292, 110, 92, 34, '/pagar()', 'bok', 'tm') +
    T(196, 162, 'condición (si hace falta)', 'tb') + T(338, 162, 'acción: el método', 'tok') +
    T(240, 194, 'N. Caso de uso [condición] /método()', 'tm c'));

  D['me/inicial'] = () => svg(170,
    nota(14, 12, 174, 46, 'pseudoestado: el objeto\nnunca está acá') + camino('M70 58V90', 'l pun m') + ini(70, 100) +
    F(80, 100, 330, 100, { et: '1. Registrar solicitud /new()', etc: 'tm', dy: -14 }) + est(390, 100, 116, 'Solicitado') + T(205, 134, 'el /new() crea el objeto', 'ts c'));

  D['me/final'] = () => svg(196,
    est(110, 48, 124, 'Finalizado', 'bok') + est(110, 148, 124, 'Anulado', 'bmal') + F(174, 56, 302, 92) + F(174, 140, 302, 108) + fin(314, 100) + T(334, 100, 'fin de su vida útil', 'ts', 'start'),
    'Al estado final pueden llegar varias flechas.');

  D['me/auto'] = () => svg(178,
    est(160, 124, 112, 'Vigente', 'bc', 'tb c') + camino('M138 106C112 44 208 44 182 106', 'l c') + punta(182, 106, Math.atan2(62, -26), 'cerrada', 'c') +
    TP(160, 28, [['3. Registrar pago ', 'tm'], ['[no es la última]', 'tb c'], [' /pagar()', 'tm']]) +
    F(218, 124, 352, 124, { et: '[es la última]', etc: 'tm' }) + est(408, 124, 104, 'Finalizado', 'bok'),
    'Sale de Vigente y vuelve a Vigente: el objeto no cambia de estado.');

  D['me/cambioestado'] = () => svg(214,
    clase(8, 20, 104, 'Préstamo', { vacio: true }) + camino('M112 45H176', 'l') + T(120, 34, '1', 'tm', 'start') + T(170, 34, '*', 'tm', 'end') +
    clase(176, 10, 152, 'CambioEstado', { at: ['fechaHoraInicio', 'fechaHoraFin'], c: 'bc' }) + camino('M328 45H382', 'l') + T(336, 34, '*', 'tm', 'start') + T(376, 34, '1', 'tm', 'end') +
    clase(382, 20, 90, 'Estado', { at: ['nombre', 'ámbito'] }) +
    caja(20, 120, 138, 30, 'Solicitado', 'bs', 't', 6) + T(89, 166, '01/03 → 05/03', 'tm') + caja(166, 120, 138, 30, 'Programado', 'bs', 't', 6) + T(235, 166, '05/03 → 10/03', 'tm') +
    caja(312, 120, 150, 30, 'Vigente', 'bok', 'tb', 6) + T(387, 166, '10/03 → (sin fin)', 'tm') + T(387, 190, 'el actual: sin fechaHoraFin', 'tok'),
    'Cada cambio de estado deja un CambioEstado con su fecha y hora.');

  D['me/consistencia-me'] = () => svg(206,
    rect(8, 10, 148, 160, 'b', 10) + T(82, 28, 'Máquina', 'tb') + est(82, 64, 100, 'Pendiente', 'b', 'ts', 28) + F(82, 78, 82, 118, { et: '/pagar()', etc: 'tb c', dx: 0, dy: 0 }) + est(82, 132, 100, 'Pagada', 'bok', 'ts', 28) +
    rect(166, 10, 148, 160, 'b', 10) + T(240, 28, 'Clase', 'tb') + clase(180, 52, 120, 'Cuota', { vacio: true, me: ['pagar()'], mec: ['tb c'] }) +
    rect(324, 10, 148, 160, 'b', 10) + T(398, 28, 'Secuencia', 'tb') + caja(334, 48, 56, 26, ':Gestor', 'b', 'tm', 4) + caja(400, 48, 62, 26, ':Cuota', 'b', 'tm', 4) +
    camino('M362 74V156M431 74V156', 'l pun m') + F(362, 110, 431, 110, { et: 'pagar()', etc: 'tb c' }) + ok(161, 186, 9) + ok(319, 186, 9) + T(240, 186, 'el mismo método', 'tok'),
    'El método de la transición está en la clase y es un mensaje que esa clase recibe.');

  // ===== REALIZACIONES Y SECUENCIA =====
  const tiempo = (x, y1, y2) => F(x, y1, x, y2, { c: 'c' }) + `<text class="ts c" transform="translate(${x - 8} ${(y1 + y2) / 2}) rotate(-90)" text-anchor="middle">tiempo</text>`;
  D['sec/secuencia'] = () => svg(236,
    tiempo(22, 84, 222) + vida(64, 8, 'Actor', 226, { actor: true }) + vida(180, 22, ':Pantalla', 226, { est: 'bnd' }) + vida(298, 22, ':Gestor', 226, { est: 'ctl' }) + vida(414, 22, ':Préstamo', 226, { est: 'ent', w: 112 }) +
    msg(64, 180, 100, 'opcion()') + msg(180, 298, 130, 'opcion()') + msg(298, 414, 160, 'getMonto()') + msg(298, 180, 196, 'mostrar()'),
    'Objetos (no clases) mandándose mensajes de arriba hacia abajo: la vista dinámica de la realización.');

  D['sec/lineas'] = () => svg(220,
    vida(60, 8, 'Actor', 150, { actor: true }) + vida(180, 22, ':Pantalla', 150, { est: 'bnd' }) + vida(298, 22, ':Gestor', 150, { est: 'ctl' }) + vida(414, 22, ':Préstamo', 150, { est: 'ent', w: 112 }) +
    [60, 180, 298, 414].map((x, i) => circ(x + (i ? 0 : 0), 92, 11, 'bc') + T(x, 92, String(i + 1), 'tb c')).join('') +
    F(60, 124, 180, 124, { c: 'ok' }) + F(180, 124, 298, 124, { c: 'ok' }) + F(298, 124, 414, 124, { c: 'ok' }) +
    FC(60, 150, 180, 196, 298, 150, { c: 'mal', pun: true }) + mal(180, 172, 9) + T(240, 210, 'el actor solo le habla a la pantalla, y la pantalla solo al gestor', 'ts'));

  D['sec/empieza'] = () => svg(206,
    vida(56, 8, 'Actor', 200, { actor: true }) + vida(220, 22, ':PantallaX', 200, { est: 'bnd', w: 116 }) + vida(400, 22, ':GestorX', 200, { est: 'ctl' }) +
    msg(56, 220, 96, 'opcionX()') + auto(220, 116, 'habilitarVentana()') + msg(220, 400, 172, 'opcionX()'),
    'El actor elige la opción, la pantalla se muestra y le avisa al gestor.');

  D['sec/tomar'] = () => svg(206,
    vida(56, 8, 'Actor', 200, { actor: true }) + vida(220, 22, ':PantallaX', 200, { est: 'bnd', w: 116 }) + vida(400, 22, ':GestorX', 200, { est: 'ctl' }) +
    msg(400, 220, 96, 'solicitarX()') + msg(56, 220, 136, 'tomarX()') + msg(220, 400, 176, 'tomarX()'),
    'El gestor pide, el actor elige o ingresa, y la pantalla se lo pasa al gestor.');

  D['sec/fragmentos'] = () => {
    const fr = (x, y, tipo, cond, cuerpo) => frag(x, y, 226, 92, tipo, cond, 'c') + cuerpo;
    return svg(206,
      fr(6, 8, 'loop', '[por cada préstamo]', F(30, 50, 200, 50, { et: 'getNumero()', etc: 'tm', dy: -8 }) + F(30, 82, 200, 82, { et: 'getMonto()', etc: 'tm', dy: -8 })) +
      fr(248, 8, 'opt', '[tiene deuda]', F(272, 66, 442, 66, { et: 'mostrarAviso()', etc: 'tm', dy: -8 })) +
      fr(6, 108, 'alt', '[efectivo]', F(30, 140, 200, 140, { et: 'cobrarEfectivo()', etc: 'tm', dy: -8 }) + camino('M6 154H232', 'l pun fino') + T(14, 164, '[tarjeta]', 'tm', 'start') + F(30, 188, 200, 188, { et: 'cobrarTarjeta()', etc: 'tm', dy: -8 })) +
      fr(248, 108, 'par', '', F(272, 140, 442, 140, { et: 'avisarCliente()', etc: 'tm', dy: -8 }) + camino('M248 154H474', 'l pun fino') + F(272, 186, 442, 186, { et: 'registrar()', etc: 'tm', dy: -8 })),
      'loop: se repite · opt: solo si se cumple · alt: uno de varios caminos · par: al mismo tiempo.');
  };

  D['sec/asterisco'] = () => svg(190,
    vida(86, 10, ':Préstamo', 120, { est: 'ent', w: 112 }) + rect(334, 42, 124, 30, 'b', 6) + rect(326, 34, 124, 30, 'b', 6) + caja(318, 26, 124, 30, ':CambioEstado', 'b', 'tm', 6) +
    msg(86, 316, 96, '*esEstadoActual()', { c: 'c', etc: 'tb c' }) + T(240, 140, 'un mismo mensaje, a cada uno de los objetos', 'ts c') + T(240, 164, 'si en el ciclo hay varios mensajes, va un fragmento loop', 'ts'));

  D['sec/estado-actual'] = () => svg(208,
    vida(54, 8, ':Préstamo', 200, { w: 98 }) + vida(178, 8, ':CambioEstado', 200, { w: 120 }) + vida(312, 8, 'actual:CambioEstado', 200, { w: 136, tc: 'tb chico' }) + vida(434, 8, ':Estado', 200, { w: 80 }) +
    msg(54, 178, 84, '*esEstadoActual()') + msg(54, 312, 126, 'esActivo()') + msg(312, 434, 168, 'esActivo()'),
    'Cada uno responde con lo que conoce: el gestor no recorre ni compara nombres (Experto).');

  D['sec/cambio'] = () => svg(244,
    vida(50, 8, ':GestorX', 236, { est: 'ctl', w: 96 }) + vida(172, 8, ':Préstamo', 236, { w: 100 }) + vida(312, 8, 'actual:CambioEstado', 236, { w: 140, tc: 'tb chico' }) +
    auto(50, 60, 'getFechaHoraActual()') + msg(50, 172, 116, 'finalizar(f, e)') + msg(172, 312, 146, '*esEstadoActual()') + msg(172, 312, 176, 'setFechaHoraFin(f)') +
    msg(172, 376, 214, 'new(f, estado)', { c: 'c', etc: 'tb c' }) + caja(378, 199, 98, 30, ':CambioEstado', 'bc', 'tm', 6),
    'El objeto cierra su CambioEstado actual y crea el nuevo; el gestor no lo crea (Creador).');

  D['sec/include'] = () => svg(196,
    vida(100, 10, ':PantallaX', 176, { est: 'bnd', w: 116 }) + vida(330, 10, ':GestorX', 176, { est: 'ctl' }) +
    msg(100, 330, 78, 'tomarConfirmacion()') + auto(330, 104, 'llamarCUX()', 'c') + nota(150, 128, 132, 40, '«include»\nCU X', 'tb c') + camino('M282 140L328 118', 'l pun m'),
    'El otro caso de uso no se dibuja adentro: se lo llama y se deja la nota.');

  D['sec/fin'] = () => svg(176,
    vida(44, 8, 'Actor', 160, { actor: true }) + vida(186, 22, ':PantallaX', 160, { est: 'bnd', w: 116 }) + vida(340, 22, ':GestorX', 160, { est: 'ctl' }) +
    msg(186, 340, 92, 'tomarConfirmacion()') + auto(340, 118, 'finCU()', 'c'),
    'Siempre la última línea: el gestor se manda finCU().');

  D['sec/consistencia'] = () => {
    const n = (x, y, k) => circ(x, y, 10, 'bc') + T(x, y, String(k), 'tb c chico');
    return svg(246,
      vida(60, 10, ':GestorX', 140, { w: 96 }) + vida(200, 10, ':Cuota', 140, { w: 84 }) + msg(60, 200, 92, 'pagar()', { etc: 'tb c' }) + n(254, 26, 1) + n(92, 82, 2) +
      clase(310, 10, 150, 'GestorX', {}) + F(385, 38, 385, 88, { fin: 'abierta' }) + clase(310, 88, 150, 'Cuota', { at: ['monto'], me: ['pagar()'], mec: ['tb c'] }) + n(400, 62, 3) + n(296, 102, 1) + n(296, 150, 2) +
      [[1, ':Cuota es de una clase que está en la vista'], [2, 'pagar() es un método de Cuota, la que lo recibe'], [3, 'GestorX conoce a Cuota: hay una asociación']]
        .map(([k, t], i) => n(28, 182 + i * 22, k) + T(46, 182 + i * 22, t, 't chico', 'start')).join(''));
  };

  D['sec/vista'] = () => svg(222,
    clase(10, 14, 150, 'PantallaX', { est: 'bnd', me: ['opcionX()', 'tomarX()'] }) + camino('M160 50H230', 'l') +
    clase(230, 14, 150, 'GestorX', { est: 'ctl', me: ['opcionX()', 'buscarX()'] }) + camino('M305 106V138', 'l') +
    clase(230, 138, 130, 'Préstamo', { est: 'ent', me: ['getMonto()'] }) + camino('M360 158H380', 'l') + T(372, 146, '1..*', 'tm') +
    clase(380, 138, 92, 'Cuota', { est: 'ent' }),
    'Solo las clases del escenario: la pantalla, el gestor y las entidades, con sus métodos.');

  // ===== GRASP =====
  D['grasp/grasp'] = () => {
    const ps = [['Controlador', 85, 34], ['Experto', 395, 34], ['Creador', 70, 112], ['Bajo acoplamiento', 404, 112], ['Alta cohesión', 240, 192]];
    return svg(214, ps.map(([, x, y]) => camino(`M240 108L${x} ${y}`, 'l m')).join('') + caja(146, 82, 188, 54, '¿En qué clase\nva este método?', 'bc', 'tb c', 27) +
      ps.map(([t, x, y]) => { const w = t.length * 8 + 26; return caja(x - w / 2, y - 16, w, 32, t, 'b', 'tb', 16); }).join(''),
      'Los cinco patrones que usa la cátedra para repartir las responsabilidades.');
  };

  D['grasp/responsabilidad'] = () => svg(190,
    rect(8, 10, 226, 138, 'bc', 14) + ICO('engranaje', 121, 42, 34, 'ico c') + T(121, 80, 'Hacer', 'tt c') + T(121, 118, 'una Venta crea\nsus DetalleVenta', 'ts') +
    rect(246, 10, 226, 138, 'bs', 14) + ICO('libro', 359, 42, 34, 'ico') + T(359, 80, 'Conocer', 'tt') + T(359, 118, 'una Venta conoce\nsu total', 'ts') +
    T(240, 172, 'los métodos son la forma de cumplir una responsabilidad', 'ts'));

  D['grasp/hacer'] = () => {
    const p = (x, t, cont) => rect(x, 10, 148, 154, 'b', 12) + cont + T(x + 74, 136, t, 'ts');
    return svg(176,
      p(8, 'él mismo: crea,\ncalcula, cambia su estado', caja(38, 52, 80, 30, ':Venta', 'bc', 'tm', 6) + camino('M118 60h18v16h-18', 'l c') + punta(118, 76, Math.PI, 'cerrada', 'c')) +
      p(166, 'inicia una acción\nen otro objeto', caja(194, 28, 92, 28, ':Gestor', 'bc', 'tm', 6) + F(240, 56, 240, 90, { c: 'c' }) + caja(194, 92, 92, 28, ':Película', 'b', 'tm', 6)) +
      p(324, 'controla y coordina\na otros', caja(358, 30, 80, 28, ':Gestor', 'bc', 'tm', 6) + F(370, 58, 344, 92, { c: 'c' }) + F(398, 58, 398, 92, { c: 'c' }) + F(426, 58, 452, 92, { c: 'c' }) +
        rect(330, 94, 28, 18, 'b', 3) + rect(384, 94, 28, 18, 'b', 3) + rect(438, 94, 28, 18, 'b', 3)));
  };

  D['grasp/conocer'] = () => {
    const p = (x, t, cont) => rect(x, 10, 148, 154, 'b', 12) + cont + T(x + 74, 140, t, 'ts');
    return svg(176,
      p(8, 'sus datos privados', clase(28, 30, 108, 'Cliente', { at: ['- dni', '- nombre'] }) + ICO('candado', 126, 100, 18, 'ico c')) +
      p(166, 'los objetos\nrelacionados', caja(186, 28, 108, 28, 'Préstamo', 'b', 'tb', 5) + camino('M240 56V86', 'l g') + caja(186, 86, 108, 28, 'Cliente', 'bc', 'tb', 5)) +
      p(324, 'lo que puede calcular', T(398, 34, 'fechaNacimiento', 'tm') + F(398, 46, 398, 66, { c: 'c' }) + ICO('calc', 398, 80, 24, 'ico c') + F(398, 94, 398, 108, { c: 'c' }) + T(398, 118, 'edad', 'tb c')));
  };

  D['grasp/controlador'] = () => svg(236,
    actor(24, 22, '') + ICO('rayo', 70, 34, 18, 'ico c') + F(38, 52, 104, 52, { c: 'c' }) + T(70, 72, 'evento\ndel sistema', 'ts c') +
    bnd(132, 52, 14) + T(128, 84, 'Pantalla', 'ts') + F(154, 52, 244, 52, { c: 'ok' }) + ctl(270, 52, 16, 'est c') + T(270, 86, 'Gestor', 'tb c') + F(294, 52, 384, 52, { c: 'ok' }) + ent(410, 52) + T(410, 84, 'Préstamo', 'ts') + ok(462, 22) +
    camino('M10 112H470', 'l pun fino m') +
    bnd(132, 168, 14) + T(128, 200, 'Pantalla', 'ts') + T(132, 222, 'busca, calcula, decide', 'tmal') + F(154, 160, 300, 138, { c: 'mal' }) + F(154, 176, 300, 196, { c: 'mal' }) +
    ent(326, 136) + T(370, 136, 'Préstamo', 'ts', 'start') + ent(326, 196) + T(370, 196, 'Cuota', 'ts', 'start') + mal(462, 140),
    'Arriba, con Controlador: la pantalla solo avisa. Abajo, sin él: la lógica queda pegada a la pantalla.');

  D['grasp/experto'] = () => {
    const lado = (x, etq, bien) => caja(x + 64, 18, 100, 30, ':Gestor', 'bc', 'tm', 6) + [0, 1, 2].map(k => F(x + 114, 48, x + 38 + k * 76, 108, { c: bien ? 'ok' : 'mal' }) + caja(x + 8 + k * 76, 110, 62, 28, ':Peli', 'b', 'tm', 5)).join('') +
      T(x + 114, 78, etq, (bien ? 'tok' : 'tmal') + ' et') + (bien ? ok(x + 206, 26) : mal(x + 206, 26));
    return svg(214, rect(6, 6, 228, 168, 'b', 12) + lado(6, 'getNombre()', false) + T(120, 158, 'y compara él todos los nombres', 'ts') +
      rect(246, 6, 228, 168, 'b', 12) + lado(246, 'esTuNombre(n)', true) + T(360, 158, 'cada película se fija sola', 'ts') +
      T(120, 196, 'se sobrecarga el gestor', 'tmal') + T(360, 196, 'lo hace quien conoce', 'tok'));
  };

  D['grasp/creador'] = () => svg(208,
    caja(30, 14, 140, 40, 'Pedido', 'b', 'tb', 5) + F(300, 34, 170, 34, { fin: 'rombol', g: true }) + caja(300, 14, 170, 40, 'DetallePedido', 'b', 'tb', 5) + T(286, 22, '1..*', 'tm', 'end') +
    caja(20, 96, 110, 32, ':Pedido', 'bc', 'tm', 6) + F(130, 112, 270, 112, { c: 'ok', et: 'new()', etc: 'tm' }) + caja(272, 96, 140, 32, ':DetallePedido', 'b', 'tm', 6) + ok(442, 112) +
    caja(20, 152, 110, 32, ':GestorX', 'b', 'tm', 6) + F(130, 168, 270, 168, { c: 'mal', pun: true, et: 'new()', etc: 'tm' }) + caja(272, 152, 140, 32, ':DetallePedido', 'b', 'tm', 6) + mal(442, 168),
    'Quien contiene, crea. Si crea el gestor, se acopla con clases que no conoce.');

  D['grasp/bajo'] = () => {
    const ps = ox => [[ox + 114, 34], [ox + 196, 82], [ox + 166, 152], [ox + 62, 152], [ox + 32, 82]];
    const grafo = (ox, pares, c) => { const p = ps(ox); return pares.map(([a, b]) => camino(`M${p[a][0]} ${p[a][1]}L${p[b][0]} ${p[b][1]}`, 'l ' + c)).join('') + p.map(([x, y]) => circ(x, y, 13, 'bc')).join(''); };
    const todos = []; for (let a = 0; a < 5; a++) for (let b = a + 1; b < 5; b++) todos.push([a, b]);
    return svg(206, rect(6, 6, 228, 168, 'b', 12) + grafo(6, todos, 'mal') + rect(246, 6, 228, 168, 'b', 12) + grafo(246, [[0, 1], [0, 4], [1, 2], [4, 3]], 'ok') +
      T(120, 192, 'todos dependen de todos', 'tmal') + T(360, 192, 'cada uno depende de pocos', 'tok'),
      'Con bajo acoplamiento, un cambio no se propaga por todo el sistema.');
  };

  D['grasp/alta'] = () => svg(206,
    clase(16, 16, 200, 'Gestor', { me: ['registrarPago()', 'mandarMails()', 'imprimirReportes()', 'calcularSueldos()'], mec: ['tm', 'tmal', 'tmal', 'tmal'] }) + mal(222, 24) +
    clase(266, 16, 200, 'GestorRegistrarPago', { me: ['registrarPago()'] }) + clase(266, 98, 200, 'Notificador', { me: ['mandarMail()'] }) + ok(470, 24) +
    T(116, 160, 'hace de todo: baja cohesión', 'tmal') + T(366, 176, 'cada una, lo suyo: alta cohesión', 'tok'),
    'Pocas responsabilidades y bien relacionadas: más fácil de entender y de cambiar.');

  D['grasp/capas'] = () => svg(214,
    rect(84, 8, 388, 60, 'bc', 10) + T(96, 38, 'Presentación', 'tb c', 'start') + bnd(310, 38, 13) + T(334, 38, 'PantallaX', 'ts', 'start') +
    rect(84, 76, 388, 60, 'bc', 10) + T(96, 106, 'Lógica del\nnegocio', 'tb c', 'start') + ctl(250, 106, 13) + T(272, 106, 'GestorX', 'ts', 'start') + ent(360, 106, 13) + T(382, 106, 'Préstamo', 'ts', 'start') +
    rect(84, 144, 388, 60, 'bs', 10) + T(96, 174, 'Datos', 'tb', 'start') + bd(318, 156, 40, 36, '') +
    camino('M70 12H60V132H70', 'l c') + T(34, 72, 'en el\nanálisis', 'ts c'),
    'El controlador separa la pantalla de la lógica del negocio.');

  // las piezas, para las filminas (no enumerable: no es un dibujo de tarjeta)
  Object.defineProperty(D, '_h', { value: { T, TP, caja, rect, circ, elip, camino, punta, F, FC, ET, ICO, bnd, ctl, ent, EST, icoClase, actor, est, ini, fin, clase, vida, msg, ret, auto, frag, paq, nota, ok, mal, bd, hoja }, enumerable: false });
  return D;
};
