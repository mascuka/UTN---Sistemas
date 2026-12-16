/* Teoría jugando (DSI · 1º Parcial): tarjetas para aprender cada concepto y juegos para fijarlo.
   Los datos vienen de contenido.py (window.DST_DATOS, lo arma armar.py); el progreso queda en localStorage (dsi-teoria:v1):
   XP, estrellas por juego, tarjetas vistas y el récord del desafío. Siempre abre en el inicio. */
window.DsiTeoria = (function () {
  'use strict';
  const D = window.DST_DATOS;
  const CLAVE = 'dsi-teoria:v1';
  const TEMAS = D.temas;
  const TEMA = {}, JUEGO = {};
  TEMAS.forEach(t => t.juegos.forEach(j => { JUEGO[j.id] = { t, j }; })), TEMAS.forEach(t => { TEMA[t.id] = t; });

  /* ---------- dibujitos ---------- */
  const SV = (vb, c, d) => `<svg class="${c}" viewBox="${vb}" aria-hidden="true">${d}</svg>`;
  const ICO = {
    bnd: SV('0 0 46 30', 'ic-uml', '<path d="M3 5v20M3 15h11"/><circle cx="27" cy="15" r="11"/>'),
    ctl: SV('0 0 46 30', 'ic-uml', '<circle cx="23" cy="16" r="11"/><path d="M20 1.8l6 3.4-6 3.4"/>'),
    ent: SV('0 0 46 30', 'ic-uml', '<circle cx="23" cy="13" r="10"/><path d="M11 27.5h24"/>'),
    dep: SV('0 0 90 20', 'ic-rel', '<path d="M4 10h80" stroke-dasharray="5 4"/><path d="M74 3l10 7-10 7"/>'),
    aso: SV('0 0 90 20', 'ic-rel', '<path d="M4 10h82"/>'),
    agr: SV('0 0 90 20', 'ic-rel', '<path d="M4 10l9-6 9 6-9 6z"/><path d="M22 10h64"/>'),
    com: SV('0 0 90 20', 'ic-rel', '<path d="M4 10l9-6 9 6-9 6z" class="lleno"/><path d="M22 10h64"/>'),
    gen: SV('0 0 90 20', 'ic-rel', '<path d="M4 10h70"/><path d="M74 2l12 8-12 8z"/>'),
    rea: SV('0 0 90 20', 'ic-rel', '<path d="M4 10h70" stroke-dasharray="5 4"/><path d="M74 2l12 8-12 8z"/>'),
    ini: SV('0 0 30 30', 'ic-me', '<circle cx="15" cy="15" r="9" class="lleno"/>'),
    fin: SV('0 0 30 30', 'ic-me', '<circle cx="15" cy="15" r="11"/><circle cx="15" cy="15" r="6" class="lleno"/>'),
    est: SV('0 0 64 30', 'ic-me', '<rect x="3" y="4" width="58" height="22" rx="9"/><text x="32" y="19.3" text-anchor="middle">Vigente</text>'),
  };
  const I = {   // íconos de la interfaz (24×24, trazo)
    ciclo: '<path d="M20 12a8 8 0 1 1-2.4-5.7"/><path d="M20 4.5v4h-4"/>',
    clases: '<path d="M2.5 8.5v7M2.5 12h3"/><circle cx="9.5" cy="12" r="4"/><circle cx="19" cy="10.5" r="3"/><path d="M15.5 16h7"/>',
    uml: '<rect x="4" y="3.5" width="16" height="17" rx="1.5"/><path d="M4 8.5h16M4 13.5h16"/>',
    estados: '<circle cx="4.5" cy="12" r="2.3" fill="currentColor"/><rect x="10" y="7.5" width="11.5" height="9" rx="3.5"/><path d="M7 12h3"/>',
    secuencia: '<rect x="2.5" y="3" width="7" height="4" rx="1"/><rect x="14.5" y="3" width="7" height="4" rx="1"/><path d="M6 7v14M18 7v14" stroke-dasharray="2 2"/><path d="M6 13h12M15.5 11l2.5 2-2.5 2"/>',
    grasp: '<path d="M4 9h4a2.2 2.2 0 1 1 4.4 0H16v3.6a2.2 2.2 0 1 1 0 4.4V20.5H4z"/>',
    quien: '<circle cx="12" cy="12" r="9.5"/><path d="M9.3 9.3a2.8 2.8 0 1 1 3.9 2.6c-.8.4-1.2 1-1.2 1.9v.6"/><circle cx="12" cy="17.3" r=".6" fill="currentColor"/>',
    escribir: '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    unir: '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M7 6.5c6 0 4 11 10 11"/>',
    clasificar: '<rect x="3" y="12" width="8" height="8" rx="1.5"/><rect x="13" y="12" width="8" height="8" rx="1.5"/><path d="M7 3v6M5 7l2 2 2-2M17 3v6M15 7l2 2 2-2"/>',
    ordenar: '<path d="M10 6h11M10 12h11M10 18h11"/><path d="M4 5l1.5-1v5M3.5 13.5c.4-1.4 3-1.4 3 .1 0 1.1-3 2.4-3 3.9h3"/>',
    vf: '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 1.5M10 2.5h4M12 2.5V6"/>',
    caso: '<path d="M4 5.5h16v10H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    memoria: '<rect x="3" y="4" width="10" height="14" rx="2"/><path d="M11 6.5l6.6 1.6a2 2 0 0 1 1.5 2.4l-2.4 10a2 2 0 0 1-2.4 1.5l-5-1.2"/>',
    completar: '<path d="M3 7h6M15 7h6M3 12h4M17 12h4M3 17h10"/><rect x="9.5" y="4.5" width="5" height="5" rx="1" stroke-dasharray="2 1.5"/><rect x="7.5" y="9.5" width="9" height="5" rx="1" stroke-dasharray="2 1.5"/>',
    mapa: '<rect x="2.5" y="3" width="7" height="5" rx="1.2"/><rect x="14.5" y="3" width="7" height="5" rx="1.2"/><rect x="8.5" y="16" width="7" height="5" rx="1.2"/><path d="M9.5 5.5h5M6 8l4.5 8M18 8l-4.5 8"/>',
    desafio: '<path d="M12 20.5s-8-4.6-8-10.4A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 8 2.8c0 5.8-8 10.4-8 10.4z"/>',
    estrella: '<path d="M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3-4.6-4.4 6.3-.9z"/>',
    fuego: '<path d="M12 21.5c-4 0-6.5-2.7-6.5-6.2 0-3.6 2.7-5.6 3.6-9.3 1.9 1.4 2.6 3.4 2.6 5.1 1-.6 1.7-1.8 1.9-3.1 2.5 2 4.9 4.6 4.9 7.5 0 3.5-2.5 6-6.5 6z"/>',
    rayo: '<path d="M13.5 2.5L4.5 13.5h6.5l-1 8 9-11h-6.5z"/>',
    corazon: '<path d="M12 20.5s-8-4.6-8-10.4A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 8 2.8c0 5.8-8 10.4-8 10.4z"/>',
    medalla: '<circle cx="12" cy="15" r="5.5"/><path d="M8.5 10.5L5.5 3h4l2.5 5 2.5-5h4l-3 7.5"/>',
    libro: '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a1.5 1.5 0 0 0-1.5-1.5H4zM20 4.5h-6a2 2 0 0 0-2 2V20a1.5 1.5 0 0 1 1.5-1.5H20z"/>',
    tilde: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    cruz: '<path d="M6 6l12 12M18 6L6 18"/>',
    pista: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    codigo: '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
    infinito: '<path d="M12 12c-2-2.5-3.5-4-5.5-4a4 4 0 0 0 0 8c2 0 3.5-1.5 5.5-4s3.5-4 5.5-4a4 4 0 0 1 0 8c-2 0-3.5-1.5-5.5-4z"/>',
    arena: '<path d="M6 3h12M6 21h12M7 3v2.5a5 5 0 0 0 10 0V3M7 21v-2.5a5 5 0 0 1 10 0V21"/>',
    prohibido: '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
    ojo: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    engranaje: '<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="6.5"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    objetivo: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/>',
    alerta: '<path d="M12 3.5L2.5 20h19z"/><path d="M12 10v4.5"/><circle cx="12" cy="17.2" r=".8" fill="currentColor"/>',
    lupa: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    doc: '<path d="M6 2.5h8l4 4v15H6z"/><path d="M14 2.5v4h4M9 11h6M9 15h6"/>',
    martillo: '<path d="M3 21l9.5-9.5M12 5.5l2.5-2.5 6.5 6.5-2.5 2.5zM10.5 7l6.5 6.5"/>',
    calc: '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8 6.5h8M8.5 11h1M11.5 11h1M14.5 11h1M8.5 14.5h1M11.5 14.5h1M14.5 14.5h1M8.5 18h1M11.5 18h1M14.5 18h1"/>',
    candado: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    enlace: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    chat: '<path d="M4 5.5h16v10H9l-5 4z"/>',
    play: '<path d="M8 5v14l11-7z" fill="currentColor"/>',
    pausa: '<rect x="6.5" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/><rect x="13.5" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/>',
    voz: '<path d="M4 9.5h4l5-4v13l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>',
    mudo: '<path d="M4 9.5h4l5-4v13l-5-4H4z"/><path d="M17 9.5l5 5M22 9.5l-5 5"/>',
    pantalla: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    mano: '<path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V11m0-1.5a1.5 1.5 0 0 1 3 0V11m0-.5a1.5 1.5 0 0 1 3 0v4.5a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-2.7L4.3 15a1.5 1.5 0 0 1 2.4-1.8L9 15"/>',
    camara: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    pelicula: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 8h4M3 12h4M3 16h4M17 8h4M17 12h4M17 16h4"/>',
    tacho: '<path d="M4 7h16M9 7V4.5h6V7M6.5 7l1 13h9l1-13M10 11v5M14 11v5"/>',
    atras: '<path d="M15 5l-7 7 7 7"/>',
    adelante: '<path d="M9 5l7 7-7 7"/>',
  };
  const DIB = window.DST_DIBUJOS ? window.DST_DIBUJOS(I) : {};
  const FIL = window.DST_FILMINAS ? window.DST_FILMINAS({ ic: (k, c) => ic(k, c), ICO, D: DIB._h }) : { pilares: [], final: null, decks: {} };
  const PIL = {}; FIL.pilares.concat(FIL.final ? [FIL.final] : []).forEach(p => { PIL[p.id] = p; });
  const ic = (k, c) => `<svg class="dsti ${c || ''}" viewBox="0 0 24 24" aria-hidden="true">${I[k] || ''}</svg>`;
  const conIco = s => String(s).replace(/@\{(\w+)\}/g, (m, k) => ICO[k] || m);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const sinHtml = s => String(s).replace(/<[^>]+>/g, '');
  const TIPOS = {
    quien: ['¿Quién soy?', 'Adiviná con pistas'], escribir: ['Escribilo', 'Escribí el nombre'], unir: ['Unir con flechas', 'Cada uno con su pareja'],
    clasificar: ['Clasificar', 'Cada ficha a su caja'], ordenar: ['Ordenar', 'Ponelos en orden'], vf: ['Contrarreloj', 'Verdadero o falso, rápido'],
    caso: ['Casos', '¿Qué hacés acá?'], memoria: ['Memotest', 'Encontrá los pares'], completar: ['Completar', 'Llená los huecos'],
    mapa: ['Mapa de relaciones', 'Completá el mapa'],
  };
  const NIVELES = [[0, 'Pasante'], [300, 'Analista trainee'], [900, 'Analista junior'], [1800, 'Analista semi senior'],
                   [3000, 'Analista senior'], [4500, 'Arquitecto del sistema'], [6500, 'Leyenda del PUD']];

  /* ---------- progreso ---------- */
  const nuevo = () => ({ xp: 0, vistas: {}, juegos: {}, desafio: 0, ultima: null, decks: {}, voz: false });
  function cargar() {
    try { const s = JSON.parse(localStorage.getItem(CLAVE)); if (s && typeof s === 'object') return Object.assign(nuevo(), s); } catch (e) { /* sin almacenamiento */ }
    return nuevo();
  }
  let est = cargar();
  const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(est)); } catch (e) { /* sin almacenamiento */ } };
  function nivel(xp) {
    let i = 0; while (i + 1 < NIVELES.length && xp >= NIVELES[i + 1][0]) i++;
    const desde = NIVELES[i][0], hasta = i + 1 < NIVELES.length ? NIVELES[i + 1][0] : null;
    return { i, nombre: NIVELES[i][1], sig: hasta === null ? '' : NIVELES[i + 1][1], falta: hasta === null ? 0 : hasta - xp, pct: hasta === null ? 100 : Math.round(100 * (xp - desde) / (hasta - desde)) };
  }
  const estrellas = pct => pct >= 0.95 ? 3 : pct >= 0.75 ? 2 : pct >= 0.5 ? 1 : 0;
  const estrellasDe = id => (est.juegos[id] || {}).e || 0;
  const vistasDe = t => t.tarjetas.filter(x => est.vistas[t.id + '/' + x.id]).length;
  const estrellasTema = t => t.juegos.reduce((a, j) => a + estrellasDe(j.id), 0);
  function medalla(t) {   // oro: todo con 3 estrellas; plata: todo con 2 o más; bronce: todo jugado con al menos 1
    const es = t.juegos.map(j => estrellasDe(j.id)), min = Math.min(...es);
    return min >= 3 ? 'oro' : min >= 2 ? 'plata' : min >= 1 ? 'bronce' : '';
  }
  const pintaEstrellas = (n, c) => `<span class="estrellas ${c || ''}">${[0, 1, 2].map(k => ic('estrella', k < n ? 'on' : '')).join('')}</span>`;

  /* ---------- utilidades ---------- */
  function mezclar(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(Math.random() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; } return a; }
  const rango = n => Array.from({ length: n }, (_, i) => i);
  function mezclarDistinto(n) { let o = mezclar(rango(n)); for (let k = 0; k < 10 && n > 1 && o.every((x, i) => x === i); k++) o = mezclar(rango(n)); return o; }
  const norm = s => sinHtml(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[«»"'`´.,;:¿?¡!()[\]/–—-]/g, ' ').replace(/\s+/g, ' ').trim();
  const PREF = /^(el|la|los|las|un|una|patron|patron de|diagrama|diagrama de|fase|fase de|flujo de trabajo de|flujo de|clase|clase de)\s+/;
  const variantes = s => { const a = norm(s), v = [a]; let b = a; for (let k = 0; k < 3; k++) { const c = b.replace(PREF, ''); if (c === b) break; b = c; v.push(b); } return v; };
  function lev(a, b) {
    const m = a.length, n = b.length; if (!m) return n; if (!n) return m;
    let p = rango(n + 1), q = new Array(n + 1);
    for (let i = 1; i <= m; i++) { q[0] = i; for (let j = 1; j <= n; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); [p, q] = [q, p]; }
    return p[n];
  }
  function comparar(v, x) {   // 'ok', 'casi' (se escribe distinto) o 'mal'
    const tu = variantes(v), cs = [x.r, ...(x.alt || [])].flatMap(variantes);
    if (tu.some(a => cs.includes(a))) return 'ok';
    for (const a of tu) for (const c of cs) { const tol = c.length >= 10 ? 2 : c.length >= 5 ? 1 : 0; if (tol && lev(a, c) <= tol) return 'casi'; }
    return 'mal';
  }

  /* ---------- montaje y navegación ---------- */
  let R = null, V = { v: 'inicio' }, G = null, F = null, reloj = null, tragarClick = false, arr = null, ro = null;
  function montar(el) {
    if (ro) ro.disconnect();
    el.innerHTML = '<div class="dst"></div>';
    R = el.firstChild;
    est = cargar();
    R.addEventListener('click', alClick);
    R.addEventListener('input', e => { if (e.target.matches('.esc-in') && G && G.S) G.S.rondas[G.i].valor = e.target.value; });
    R.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('.esc-in')) { e.preventDefault(); accion('g-comp'); } });
    R.addEventListener('pointerdown', arrastreIni);
    R.addEventListener('pointermove', arrastreMov);
    R.addEventListener('pointerup', arrastreFin);
    R.addEventListener('pointercancel', () => { arr = null; quitarTemp(); });
    R.addEventListener('dragstart', e => { const c = e.target.closest && e.target.closest('.ficha[draggable]'); if (c) { e.dataTransfer.setData('text/plain', c.dataset.k); e.dataTransfer.effectAllowed = 'move'; } });
    R.addEventListener('dragover', e => { if (e.target.closest && e.target.closest('[data-caja]')) e.preventDefault(); });
    R.addEventListener('drop', e => { const c = e.target.closest && e.target.closest('[data-caja]'); if (!c) return; e.preventDefault(); const k = e.dataTransfer.getData('text/plain'); if (k !== '') { G.S.sel = +k; accion('g-caja', { c: c.dataset.caja }); } });
    if (!window.__dstTeclas) { window.__dstTeclas = true; document.addEventListener('keydown', e => window.DsiTeoria && window.DsiTeoria._tecla(e)); }
    if (window.ResizeObserver) { ro = new ResizeObserver(() => requestAnimationFrame(redibujar)); ro.observe(R); }
    if (VOZ.ok) { try { speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged = () => llenarVoces(); } catch (e) { /* nada */ } }
    R.addEventListener('change', e => { if (e.target.matches('[data-voz-sel]')) { est.vozNombre = e.target.value; guardar(); } });
    ir({ v: 'inicio' }, true);
  }
  function ir(v, sinScroll) {
    if (V.v === 'filmina' && v.v !== 'filmina') { pararFilmina(); if (F) F.play = false; }
    V = v; pararReloj(); pintar();
    if (!sinScroll && R.getBoundingClientRect().top < 0) R.scrollIntoView({ block: 'start' });
  }
  function pintar() {
    if (!R) return;
    let h;
    if (V.v === 'tema') h = vTema(TEMA[V.t]);
    else if (V.v === 'aprender') h = vAprender(TEMA[V.t], V.i);
    else if (V.v === 'juego' && G) h = vJuego();
    else if (V.v === 'sueltos') h = vSueltos();
    else if (V.v === 'filmina' && F) h = vFilmina();
    else h = vInicio();
    R.innerHTML = h;
    despues();
  }
  function despues() {
    redibujar();
    const inp = R.querySelector('.esc-in:not([disabled])'); if (inp) { inp.focus(); const n = inp.value.length; inp.setSelectionRange(n, n); }
    if (G && G.flot) { flotar(G.flot); G.flot = null; }
    if (G && G.fin && G.res && G.res.e === 3 && !G.res.conf) { G.res.conf = true; confeti(); }
    if (G && !G.fin && G.tipo === 'vf' && V.v === 'juego' && G.S.corriendo && G.S.resp == null) arrancarReloj();
    if (V.v === 'filmina' && F && F.s >= 0 && !F.fin) aplicarPaso(false);
    if (V.v === 'filmina' && F && F.fin && !F.conf) { F.conf = true; confeti('.fpd'); }
    if (V.v === 'filmina' && F && F.s < 0) llenarVoces();
  }
  function redibujar() { if (!R || !G || V.v !== 'juego' || G.fin) return; if (G.tipo === 'unir') dibujarUnir(); if (G.tipo === 'mapa') dibujarMapa(); }
  const migas = (...xs) => `<nav class="migas"><button class="miga" data-a="inicio">Teoría jugando</button>${xs.map(x => `<span class="sep">›</span>${x}`).join('')}</nav>`;
  const migaSueltos = '<button class="miga" data-a="sueltos">Juegos sueltos</button>';
  const migaTema = t => `${migaSueltos}<span class="sep">›</span><button class="miga" data-a="tema" data-t="${t.id}">${esc(t.titulo)}</button>`;

  function alClick(e) {
    if (tragarClick) { tragarClick = false; e.preventDefault(); return; }
    let b = e.target.closest('[data-a]');
    while (b && b.disabled) b = b.parentElement && b.parentElement.closest('[data-a]');   // un botón apagado adentro de algo que se toca (una ficha puesta en su caja)
    if (!b || !R.contains(b)) {
      // en una filmina, tocar la escena (fuera de los botones) avanza, como en un video
      if (V.v === 'filmina' && e.target.closest && e.target.closest('.fl-escena') && !e.target.closest('button')) siguiente();
      return;
    }
    accion(b.dataset.a, b.dataset, b);
  }
  function accion(a, ds, el) {
    ds = ds || {};
    if (a === 'inicio') return ir({ v: 'inicio' });
    if (a === 'tema') { G = null; return ir({ v: 'tema', t: ds.t }); }
    if (a === 'aprender') return ir({ v: 'aprender', t: ds.t, i: +ds.i || 0 });
    if (a === 'tarj-ant') return ir({ v: 'aprender', t: V.t, i: Math.max(0, V.i - 1) });
    if (a === 'tarj-sig') return tarjetaSiguiente();
    if (a === 'juego') return empezar(ds.id);
    if (a === 'desafio') return empezarDesafio();
    if (a === 'sueltos') { G = null; return ir({ v: 'sueltos' }); }
    if (a === 'deck') return abrirDeck(ds.d);
    if (a.startsWith('fl-')) return accionF(a, ds, el);
    if (a === 'otra') return G.tipo === 'desafio' ? empezarDesafio() : empezar(G.j.id, G.volver);
    if (a === 'seguir' && est.ultima) { const u = est.ultima; return u.v === 'juego' && JUEGO[u.id] ? empezar(u.id) : TEMA[u.t] ? ir({ v: 'aprender', t: u.t, i: u.i || 0 }) : ir({ v: 'inicio' }); }
    if (a === 'borrar-progreso') { if (confirm('¿Borrar todo el progreso de Teoría jugando (XP, estrellas y tarjetas vistas)?')) { est = nuevo(); guardar(); ir({ v: 'inicio' }); } return; }
    if (a.startsWith('g-') && G && !G.fin) { const f = ACC[G.tipo]; if (f) f(a, ds, el); }
  }

  /* ---------- inicio: el templo de los 4 pilares ---------- */
  function vInicio() {
    const nv = nivel(est.xp), av = V.aviso && PIL[V.aviso];
    return `
      <div class="templo">
        <div class="tp-techo"><small>DSI · 1º Parcial</small><b>Los 4 pilares de la teoría</b></div>
        <div class="tp-viga"></div>
        <div class="tp-cols">${FIL.pilares.map((p, i) => pilarHtml(p, i)).join('')}</div>
        ${FIL.final ? baseHtml(FIL.final) : ''}
      </div>
      ${av ? avisoPronto(av) : ''}
      <div class="tp-pie"><span>${ic('rayo')}Nivel ${nv.i + 1} · ${esc(nv.nombre)} · ${est.xp} XP</span><button class="linkb" data-a="sueltos">Juegos y tarjetas sueltas</button><button class="linkb" data-a="borrar-progreso">Empezar de cero</button></div>`;
  }
  const pctDeck = id => { const d = FIL.decks[id], g = est.decks[id] || {}; return !d ? 0 : g.fin ? 100 : Math.round(100 * ((g.s ?? -1) + 1) / d.slides.length); };
  function pilarHtml(p, i) {
    const d = FIL.decks[p.id], g = est.decks[p.id] || {}, pct = pctDeck(p.id);
    return `<button class="tp-col c-${p.color} ${d ? '' : 'pronto'} ${g.fin ? 'visto' : ''}" data-a="deck" data-d="${p.id}">
      <span class="tp-capitel"></span>
      <span class="tp-fuste">
        <span class="tp-num">${i + 1}</span>
        <span class="tp-ico">${ic(p.ico)}</span>
        <b>${esc(p.titulo)}</b><small>${esc(p.sub)}</small>
        <span class="tp-meta">${d ? `${d.slides.length} filminas · ${minutosDeck(d)} min` : 'Próximamente'}</span>
        ${d ? `<span class="progreso"><i style="width:${pct}%"></i></span><span class="tp-play">${ic(g.fin ? 'tilde' : 'play')}${g.fin ? 'Verlo otra vez' : pct ? 'Seguir' : 'Mirar'}</span>` : ''}
      </span>
      <span class="tp-basa"></span>
    </button>`;
  }
  function baseHtml(p) {
    const d = FIL.decks[p.id];
    return `<button class="tp-base c-${p.color} ${d ? '' : 'pronto'}" data-a="deck" data-d="${p.id}">
      <span class="tp-ico">${ic(p.ico)}</span><span class="tp-btxt"><b>${esc(p.titulo)}</b><small>${esc(p.sub)}</small></span>
      <span class="tp-meta">${d ? `${d.slides.length} filminas` : 'Próximamente'}</span></button>`;
  }
  function avisoPronto(p) {
    return `<div class="tp-aviso c-${p.color}">${ic('pista')}<div><b>${esc(p.titulo)}: todavía sin filminas.</b>
      <p>${p.sueltos.length ? 'Primero armé UML 2.0 para que lo mires y me digas si va por ahí. Mientras, tenés sus juegos sueltos:' : 'Se arma cuando estén los cuatro pilares: ahí se ve cómo se conectan en un mismo caso.'}</p>
      ${p.sueltos.length ? `<div class="tp-aviso-b">${p.sueltos.map(t => `<button class="btn" data-a="tema" data-t="${t}">${ic(TEMA[t].ico)}${esc(TEMA[t].titulo)}</button>`).join('')}</div>` : ''}</div></div>`;
  }

  /* ---------- juegos sueltos (la versión de tarjetas y juegos por tema) ---------- */
  function vSueltos() {
    const nv = nivel(est.xp);
    const totE = TEMAS.reduce((a, t) => a + t.juegos.length * 3, 0), misE = TEMAS.reduce((a, t) => a + estrellasTema(t), 0);
    const meds = TEMAS.filter(medalla).length;
    const u = est.ultima, uTxt = u && u.v === 'juego' && JUEGO[u.id] ? JUEGO[u.id].j.titulo : u && TEMA[u.t] ? 'Tarjetas de ' + TEMA[u.t].titulo : '';
    return `${migas('<span class="aqui">Juegos sueltos</span>')}
      <div class="perfil">
        <div class="pf-nivel"><span class="pf-num">${nv.i + 1}</span>
          <div class="pf-txt"><b>${esc(nv.nombre)}</b><small>${est.xp} XP${nv.sig ? ` · faltan ${nv.falta} para <i>${esc(nv.sig)}</i>` : ' · nivel máximo'}</small>
            <span class="progreso"><i style="width:${nv.pct}%"></i></span></div></div>
        <div class="pf-datos">
          <span title="Estrellas">${ic('estrella', 'on')}<b>${misE}</b>/${totE}</span>
          <span title="Medallas de tema">${ic('medalla')}<b>${meds}</b>/${TEMAS.length}</span>
          <span title="Récord del desafío final">${ic('corazon')}<b>${est.desafio}</b></span>
        </div>
      </div>
      ${uTxt ? `<button class="btn seguir" data-a="seguir">${ic('rayo')} Seguir: ${esc(uTxt)}</button>` : ''}
      <div class="temas">${TEMAS.map(t => {
        const v = vistasDe(t), e = estrellasTema(t), md = medalla(t), tot = t.juegos.length * 3;
        return `<button class="tema c-${t.color}" data-a="tema" data-t="${t.id}">
          <span class="t-ico">${ic(t.ico)}</span>
          <span class="t-txt"><b>${esc(t.titulo)}</b><small>${esc(t.corto)}</small></span>
          ${md ? `<span class="t-med ${md}" title="Medalla de ${md}">${ic('medalla')}</span>` : ''}
          <span class="t-prog"><span>${ic('libro')}${v}/${t.tarjetas.length} tarjetas</span><span>${ic('estrella', 'on')}${e}/${tot}</span></span>
          <span class="progreso"><i style="width:${Math.round(100 * (v / t.tarjetas.length * 0.3 + e / tot * 0.7))}%"></i></span>
        </button>`;
      }).join('')}</div>
      <button class="desafio-card" data-a="desafio">
        <span class="t-ico">${ic('desafio')}</span>
        <span class="t-txt"><b>Desafío final</b><small>Preguntas de todos los temas mezcladas. Tenés 3 vidas: ¿hasta dónde llegás?${est.desafio ? ` Tu récord: ${est.desafio}.` : ''}</small></span>
        <span class="btn prim">Jugar</span>
      </button>
      <p class="pie">El progreso queda guardado en este navegador. <button class="linkb" data-a="borrar-progreso">Empezar de cero</button></p>`;
  }

  /* ---------- tema ---------- */
  function vTema(t) {
    const v = vistasDe(t), sigT = t.tarjetas.findIndex(x => !est.vistas[t.id + '/' + x.id]);
    return `${migas(migaSueltos, `<span class="aqui">${esc(t.titulo)}</span>`)}
      <header class="t-cab c-${t.color}"><span class="t-ico">${ic(t.ico)}</span><div><h2>${esc(t.titulo)}</h2><p>${esc(t.corto)}</p></div></header>
      <section class="paso">
        <h3><span class="p-n">1</span>Aprendé <small>${v} de ${t.tarjetas.length} tarjetas vistas</small></h3>
        <div class="chips-t">${t.tarjetas.map((x, i) => `<button class="chip-t ${est.vistas[t.id + '/' + x.id] ? 'vista' : ''}" data-a="aprender" data-t="${t.id}" data-i="${i}">${est.vistas[t.id + '/' + x.id] ? ic('tilde') : ''}${esc(sinHtml(x.nombre))}</button>`).join('')}</div>
        <button class="btn prim" data-a="aprender" data-t="${t.id}" data-i="${sigT < 0 ? 0 : sigT}">${ic('libro')} ${v === 0 ? 'Empezar las tarjetas' : sigT < 0 ? 'Repasar las tarjetas' : 'Seguir con las tarjetas'}</button>
      </section>
      <section class="paso">
        <h3><span class="p-n">2</span>Jugá <small>${estrellasTema(t)} de ${t.juegos.length * 3} estrellas</small></h3>
        <div class="juegos">${t.juegos.map(j => `<button class="juego c-${t.color}" data-a="juego" data-id="${j.id}">
          <span class="j-ico">${ic(j.tipo)}</span>
          <span class="j-txt"><small>${TIPOS[j.tipo][0]}</small><b>${esc(j.titulo)}</b></span>
          ${pintaEstrellas(estrellasDe(j.id))}
        </button>`).join('')}</div>
      </section>`;
  }

  /* ---------- tarjetas ---------- */
  function vAprender(t, i) {
    const x = t.tarjetas[i], n = t.tarjetas.length, f = DIB[t.id + '/' + x.id], d = f ? f() : null;
    est.ultima = { v: 'aprender', t: t.id, i }; guardar();
    const bloque = (c, ico, l, s) => s ? `<div class="tj-b ${c}"><span class="tj-l">${ic(ico)}${l}</span><p>${conIco(s)}</p></div>` : '';
    return `${migas(migaTema(t), '<span class="aqui">Tarjetas</span>')}
      <div class="flash c-${t.color}">
        <div class="f-cab"><span>${i + 1} de ${n}</span><span class="puntos">${t.tarjetas.map((y, k) => `<button class="pt ${k === i ? 'on' : ''} ${est.vistas[t.id + '/' + y.id] ? 'vista' : ''}" data-a="aprender" data-t="${t.id}" data-i="${k}" aria-label="Tarjeta ${k + 1}"></button>`).join('')}</span></div>
        <article class="tarj">
          <header class="tj-cab"><span class="tj-ico">${x.ico ? ICO[x.ico] : ic(t.ico)}</span><div><small>${esc(t.titulo)}</small><h2>${conIco(x.nombre)}</h2></div></header>
          <div class="tj-cuerpo">
            <p class="tj-que">${conIco(x.que)}</p>
            ${d ? `<figure class="tj-fig"><div class="tj-lienzo">${d.svg}</div>${d.pie ? `<figcaption>${conIco(d.pie)}</figcaption>` : ''}</figure>` : ''}
            ${x.para || x.ej ? `<div class="tj-grid">${bloque('para', 'objetivo', 'Para qué sirve', x.para)}${bloque('ej', 'chat', 'Ejemplo', x.ej)}</div>` : ''}
            ${x.truco ? `<div class="tj-truco">${ic('pista')}<div><b>Para acordarte</b><p>${conIco(x.truco)}</p></div></div>` : ''}
            ${x.ojo ? `<div class="tj-ojo">${ic('alerta')}<div><b>Ojo en el parcial</b><p>${conIco(x.ojo)}</p></div></div>` : ''}
          </div>
        </article>
        <div class="f-nav">
          <button class="btn" data-a="tarj-ant" ${i === 0 ? 'disabled' : ''}>‹ Anterior</button>
          <button class="btn prim" data-a="tarj-sig">${i + 1 < n ? 'Entendido, siguiente ›' : 'Entendido: ¡a jugar!'}</button>
        </div>
      </div>`;
  }
  function tarjetaSiguiente() {
    const t = TEMA[V.t], x = t.tarjetas[V.i], k = t.id + '/' + x.id;
    if (!est.vistas[k]) { est.vistas[k] = 1; est.xp += 3; guardar(); }
    if (V.i + 1 < t.tarjetas.length) return ir({ v: 'aprender', t: t.id, i: V.i + 1 });
    const j = t.juegos.find(y => estrellasDe(y.id) < 3) || t.juegos[0];
    empezar(j.id);
  }

  /* ---------- juegos: lo común ---------- */
  function empezar(id, volver) {
    const { t, j } = JUEGO[id];
    G = { t, j, tipo: j.tipo, i: 0, ok: 0, total: 0, pts: 0, racha: 0, maxRacha: 0, errores: [], fin: false, res: null, S: null, volver: volver || null };
    INI[j.tipo](G, j);
    est.ultima = { v: 'juego', id }; guardar();
    ir({ v: 'juego', id });
  }
  function acierto(p) { G.ok++; G.racha++; G.maxRacha = Math.max(G.maxRacha, G.racha); const extra = G.racha >= 3 ? 2 : 0; G.pts += p + extra; G.flot = '+' + (p + extra); }
  function fallo(err) { G.racha = 0; if (err) G.errores.push(err); }
  function terminar() {
    pararReloj();
    const pct = G.pct != null ? G.pct : (G.total ? G.ok / G.total : 0), e = estrellas(pct);
    const prev = est.juegos[G.j.id] || { e: 0, p: 0, n: 0 };
    const xp = G.pts + Math.max(0, e - prev.e) * 15;
    est.juegos[G.j.id] = { e: Math.max(prev.e, e), p: Math.max(prev.p, G.pts), n: (prev.n || 0) + 1 };
    const antes = nivel(est.xp).i; est.xp += xp; guardar();
    G.fin = true; G.res = { e, xp, record: prev.n > 0 && e > prev.e, subio: nivel(est.xp).i > antes ? nivel(est.xp).nombre : '' };
    pintar();
  }
  function vJuego() {
    const t = G.t, j = G.j;
    const aqui = `<span class="aqui">${esc(j.titulo)}</span>`, cab = G.volver ? migas('<button class="miga" data-a="fl-volver">‹ Volver a la filmina</button>', aqui) : t ? migas(migaTema(t), aqui) : migas(migaSueltos, aqui);
    if (G.fin) return cab + vResultado();
    const p = PINTA[G.tipo](G);
    return `${cab}
      <div class="jg c-${t ? t.color : 'rojo'}">
        <div class="j-cab"><span class="j-tipo">${ic(G.tipo === 'desafio' ? 'desafio' : G.tipo)}${G.tipo === 'desafio' ? 'Desafío final' : TIPOS[G.tipo][0]}</span><h2>${esc(j.titulo)}</h2>${j.consigna ? `<p class="consigna">${esc(j.consigna)}</p>` : ''}</div>
        <div class="hud"><span class="h-ronda">${p.hud}</span>${p.extra || ''}<span class="h-pts">${ic('rayo')}<b>${G.pts}</b></span><span class="h-racha ${G.racha >= 3 ? 'on' : ''}" title="Racha: aciertos seguidos (desde 3, cada acierto suma 2 más)">${ic('fuego')}${G.racha}</span></div>
        <div class="h-barra"><i style="width:${Math.round(100 * p.prog)}%"></i></div>
        <div class="j-cuerpo">${p.body}</div>
      </div>`;
  }
  function vResultado() {
    const r = G.res, t = G.t, des = G.tipo === 'desafio';
    const frase = des ? (r.record ? '¡Nuevo récord!' : '¡Se terminaron las vidas!') : ['A repasar y de nuevo', 'Bien, se puede mejorar', '¡Muy bien!', '¡Perfecto!'][r.e];
    const sig = !des && (t.juegos[t.juegos.indexOf(G.j) + 1] || null);
    const errs = G.errores.map(x => `<div class="err">${x.tema ? `<span class="err-tema">${esc(x.tema)}</span>` : ''}<b>${conIco(x.q)}</b>
      <div class="err-r">${x.tu != null ? `<span class="mal">${ic('cruz')}${x.tuEsc ? esc(x.tu) : conIco(x.tu)}</span>` : ''}<span class="bien">${ic('tilde')}${conIco(x.bien)}</span></div>
      ${x.ex ? `<p>${conIco(x.ex)}</p>` : ''}</div>`).join('');
    return `<div class="res c-${t ? t.color : 'rojo'}">
      ${des ? `<div class="res-grande">${G.ok}</div>` : `<div class="res-est">${[0, 1, 2].map(k => `<span class="re ${k < r.e ? 'on' : ''}" style="--d:${0.15 + k * 0.2}s">${ic('estrella')}</span>`).join('')}</div>`}
      <h2>${frase}</h2>
      <p class="res-n">${G.resumen || (des ? `respuestas bien seguidas de ${G.total}` : `${G.ok} de ${G.total} bien`)} · <b class="xp">+${r.xp} XP</b>${r.record && !des ? ' <span class="chip">Mejoraste tu récord</span>' : ''}${G.maxRacha >= 3 ? ` · racha máxima ${G.maxRacha}` : ''}</p>
      ${r.subio ? `<p class="res-nivel">${ic('medalla')} Subiste a <b>${esc(r.subio)}</b></p>` : ''}
      ${errs ? `<div class="res-err"><h3>Para repasar</h3>${errs}</div>` : `<p class="res-perf">${ic('tilde')} Sin errores.</p>`}
      <div class="res-bot">
        <button class="btn" data-a="otra">Jugar otra vez</button>
        ${G.volver ? '<button class="btn prim" data-a="fl-volver">Volver a la filmina ›</button>' : des ? '<button class="btn prim" data-a="sueltos">Volver</button>' : sig ? `<button class="btn prim" data-a="juego" data-id="${sig.id}">Siguiente: ${esc(sig.titulo)} ›</button>` : ''}
        ${des || G.volver ? '' : `<button class="btn" data-a="tema" data-t="${t.id}">Volver al tema</button>`}
      </div>
    </div>`;
  }
  const fb = (ok, titulo, ex, boton) => `<div class="fb ${ok ? 'ok' : 'mal'}" role="status">${ic(ok ? 'tilde' : 'cruz')}<div><b>${titulo}</b>${ex ? `<p>${conIco(ex)}</p>` : ''}</div>${boton || ''}</div>`;
  const botonSig = (ultima, txt) => `<button class="btn prim sig" data-a="g-sig">${txt || (ultima ? 'Ver resultado' : 'Siguiente ›')}</button>`;
  function siguienteRonda() { G.i++; if (G.i >= G.S.rondas.length) terminar(); else pintar(); }

  /* ---------- tipos de juego ---------- */
  const INI = {}, PINTA = {}, ACC = {};

  // ¿Quién soy?
  INI.quien = (G, j) => {
    const pool = j.items.map(x => [x.r, x.g || '']).concat(j.distr || []);
    G.S = { rondas: mezclar(j.items).slice(0, 8).map(x => {
      const otros = [...mezclar(pool.filter(p => p[0] !== x.r && p[1] === (x.g || ''))), ...mezclar(pool.filter(p => p[0] !== x.r && p[1] !== (x.g || '')))];
      const op = []; for (const o of otros) if (!op.includes(o[0]) && op.length < 3) op.push(o[0]);
      return { x, op: mezclar([x.r, ...op]), vistas: 1, resp: null };
    }) };
    G.total = G.S.rondas.length;
  };
  PINTA.quien = G => {
    const R_ = G.S.rondas[G.i], x = R_.x, ult = G.i + 1 === G.S.rondas.length, n = R_.resp == null ? R_.vistas : x.pistas.length;
    return { hud: `Ronda ${G.i + 1} de ${G.S.rondas.length}`, prog: (G.i + (R_.resp != null ? 1 : 0)) / G.S.rondas.length, body: `
      <ol class="pistas">${x.pistas.slice(0, n).map((p, k) => `<li class="${k === n - 1 && R_.resp == null && k ? 'nueva' : ''}"><span class="p-k">Pista ${k + 1}</span>${conIco(p)}</li>`).join('')}</ol>
      ${R_.resp == null && R_.vistas < x.pistas.length ? `<button class="btn pista-b" data-a="g-pista">${ic('pista')} Otra pista <small>(vale menos)</small></button>` : ''}
      <div class="ops">${R_.op.map((o, k) => `<button class="op ${R_.resp != null ? (o === x.r ? 'ok' : k === R_.resp ? 'mal' : 'apagada') : ''}" data-a="g-op" data-k="${k}" ${R_.resp != null ? 'disabled' : ''}><span class="op-l">${k + 1}</span>${conIco(o)}</button>`).join('')}</div>
      ${R_.resp != null ? fb(R_.op[R_.resp] === x.r, R_.op[R_.resp] === x.r ? `¡Sí! Soy ${sinHtml(x.r)}.` : `No: soy ${sinHtml(x.r)}.`, x.ex, botonSig(ult)) : ''}` };
  };
  ACC.quien = (a, ds) => {
    const R_ = G.S.rondas[G.i];
    if (a === 'g-pista' && R_.resp == null) { R_.vistas = Math.min(R_.vistas + 1, R_.x.pistas.length); return pintar(); }
    if (a === 'g-op' && R_.resp == null) {
      R_.resp = +ds.k;
      if (R_.op[R_.resp] === R_.x.r) acierto([10, 7, 5][R_.vistas - 1] || 5);
      else fallo({ q: R_.x.pistas.join(' '), tu: R_.op[R_.resp], bien: R_.x.r, ex: R_.x.ex });
      return pintar();
    }
    if (a === 'g-sig' && R_.resp != null) siguienteRonda();
  };

  // Escribilo
  INI.escribir = (G, j) => { G.S = { rondas: mezclar(j.items).slice(0, 8).map(x => ({ x, pista: 0, intentos: 0, resp: null, valor: '', nota: '' })) }; G.total = G.S.rondas.length; };
  function mascara(r, n) {
    let k = 0;
    return [...r].map(ch => /[\s–-]/.test(ch) ? '<span class="m-esp"></span>' : `<span class="m-l">${k++ < n ? esc(ch) : ''}</span>`).join('');
  }
  PINTA.escribir = G => {
    const R_ = G.S.rondas[G.i], x = R_.x, ult = G.i + 1 === G.S.rondas.length, letras = x.r.replace(/[\s–-]/g, '').length;
    const mostrar = R_.resp ? letras : R_.pista === 0 ? 0 : R_.pista === 1 ? 1 : Math.ceil(letras / 2);
    return { hud: `Palabra ${G.i + 1} de ${G.S.rondas.length}`, prog: (G.i + (R_.resp ? 1 : 0)) / G.S.rondas.length, body: `
      <div class="defi">${conIco(x.d)}</div>
      <div class="mascara ${R_.resp ? 'llena ' + R_.resp : ''}" aria-hidden="true">${(R_.pista || R_.resp) ? mascara(x.r, mostrar) : `<span class="m-cant">${x.r.split(/\s+/).length > 1 ? x.r.split(/\s+/).length + ' palabras' : letras + ' letras'}</span>`}</div>
      <div class="esc-fila ${R_.nota === 'otra' ? 'sacudir' : ''}">
        <input class="esc-in" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Escribí acá…" value="${esc(R_.valor)}" ${R_.resp ? 'disabled' : ''} aria-label="Tu respuesta">
        ${R_.resp ? '' : `<button class="btn prim" data-a="g-comp">Comprobar</button>`}
      </div>
      ${R_.resp ? '' : `<div class="esc-bot"><button class="btn" data-a="g-pista" ${R_.pista >= 2 ? 'disabled' : ''}>${ic('pista')} Pista</button><button class="linkb" data-a="g-nose">No sé, mostrame</button>${R_.nota === 'otra' ? '<span class="aviso">No es eso. Probá otra vez o pedí una pista.</span>' : ''}</div>`}
      ${R_.resp === 'ok' ? fb(true, R_.nota === 'casi' ? `¡Bien! Ojo, se escribe «${sinHtml(x.r)}».` : '¡Bien!', x.ex, botonSig(ult)) : ''}
      ${R_.resp === 'mal' ? fb(false, `Era «${sinHtml(x.r)}».`, x.ex, botonSig(ult)) : ''}` };
  };
  ACC.escribir = a => {
    const R_ = G.S.rondas[G.i], x = R_.x;
    if (a === 'g-sig' && R_.resp) return siguienteRonda();
    if (R_.resp) return;
    if (a === 'g-pista') { R_.pista = Math.min(2, R_.pista + 1); R_.nota = ''; return pintar(); }
    if (a === 'g-nose') { R_.resp = 'mal'; fallo({ q: x.d, tu: R_.valor || '(no sé)', tuEsc: true, bien: x.r, ex: x.ex }); return pintar(); }
    if (a === 'g-comp') {
      if (!R_.valor.trim()) return;
      const c = comparar(R_.valor, x);
      if (c !== 'mal') { R_.resp = 'ok'; R_.nota = c; acierto(Math.max(3, 10 - 3 * R_.pista - 3 * R_.intentos)); }
      else if (++R_.intentos >= 2) { R_.resp = 'mal'; R_.nota = ''; fallo({ q: x.d, tu: R_.valor, tuEsc: true, bien: x.r, ex: x.ex }); }
      else R_.nota = 'otra';
      pintar();
    }
  };

  // Unir con flechas
  INI.unir = (G, j) => { const n = j.pares.length; G.S = { izq: mezclar(rango(n)), der: mezclarDistinto(n), links: {}, sel: null, resp: false }; G.total = n; };
  PINTA.unir = G => {
    const S = G.S, j = G.j, n = j.pares.length, hechos = Object.keys(S.links).length;
    const colorDe = i => Object.keys(S.links).map(Number).sort((a, b) => a - b).indexOf(i) % 6;
    const derDe = d => { const i = Object.keys(S.links).find(k => S.links[k] === d); return i === undefined ? null : +i; };
    const it = (lado, k) => {
      const linked = lado === 'i' ? (k in S.links ? k : null) : derDe(k);
      const sel = S.sel && S.sel.lado === lado && S.sel.k === k;
      const est_ = S.resp && linked != null ? (lado === 'i' ? (S.links[k] === k ? 'ok' : 'mal') : (linked === k ? 'ok' : 'mal')) : '';
      return `<button class="u-it ${sel ? 'sel' : ''} ${linked != null ? 'unido u-c' + colorDe(linked) : ''} ${est_}" data-a="g-u" data-l="${lado}" data-k="${k}" ${S.resp ? 'disabled' : ''}>
        <span class="u-txt">${conIco(j.pares[k][lado === 'i' ? 0 : 1])}</span><span class="u-pt"></span></button>`;
    };
    const malos = S.resp ? rango(n).filter(i => S.links[i] !== i) : [];
    return { hud: S.resp ? `${G.ok} de ${n} bien` : `${hechos} de ${n} unidos`, prog: hechos / n, body: `
      <div class="unir ${S.resp ? 'listo' : ''}"><svg class="u-lineas" aria-hidden="true"></svg>
        <div class="u-col">${S.izq.map(k => it('i', k)).join('')}</div>
        <div class="u-col der">${S.der.map(k => it('d', k)).join('')}</div>
      </div>
      ${S.resp ? fb(!malos.length, malos.length ? `${malos.length === 1 ? 'Una flecha quedó mal' : malos.length + ' flechas quedaron mal'}: en rojo. Las correctas:` : '¡Todas bien!',
        malos.map(i => `<span class="par-ok">${conIco(j.pares[i][0])} → ${conIco(j.pares[i][1])}${j.ex && j.ex[i] ? ` <small>(${j.ex[i]})</small>` : ''}</span>`).join(''), botonSig(true))
      : `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${hechos < n ? 'disabled' : ''}>Comprobar</button><button class="btn" data-a="g-borrar" ${hechos ? '' : 'disabled'}>Borrar las flechas</button><span class="ayuda">Tocá uno de cada lado, o arrastrá de uno al otro.</span></div>`}` };
  };
  function unirPar(i, d) { const S = G.S; for (const k of Object.keys(S.links)) if (S.links[k] === d) delete S.links[k]; S.links[i] = d; S.sel = null; }
  ACC.unir = (a, ds) => {
    const S = G.S;
    if (a === 'g-sig' && S.resp) return terminar();
    if (S.resp) return;
    if (a === 'g-u') {
      const lado = ds.l, k = +ds.k;
      if (S.sel && S.sel.lado !== lado) unirPar(lado === 'i' ? k : S.sel.k, lado === 'i' ? S.sel.k : k);
      else if (S.sel && S.sel.k === k) S.sel = null;
      else {
        if (lado === 'i' && k in S.links) delete S.links[k];
        if (lado === 'd') for (const x of Object.keys(S.links)) if (S.links[x] === k) delete S.links[x];
        S.sel = { lado, k };
      }
      return pintar();
    }
    if (a === 'g-borrar') { S.links = {}; S.sel = null; return pintar(); }
    if (a === 'g-comp' && Object.keys(S.links).length === G.j.pares.length) {
      S.resp = true;
      rango(G.j.pares.length).forEach(i => S.links[i] === i ? acierto(10) : fallo({ q: G.j.pares[i][0], tu: G.j.pares[S.links[i]][1], bien: G.j.pares[i][1], ex: G.j.ex && G.j.ex[i] }));
      G.flot = null; pintar();
    }
  };
  function dibujarUnir() {
    const U = R.querySelector('.unir'); if (!U) return;
    const svg = U.querySelector('.u-lineas'), box = U.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${box.width} ${box.height}`); svg.setAttribute('width', box.width); svg.setAttribute('height', box.height);
    const pos = (l, k) => { const el = U.querySelector(`.u-it[data-l="${l}"][data-k="${k}"]`); if (!el) return null; const r = el.getBoundingClientRect(); return { x: (l === 'i' ? r.right : r.left) - box.left, y: r.top + r.height / 2 - box.top }; };
    const ks = Object.keys(G.S.links).map(Number).sort((a, b) => a - b);
    svg.innerHTML = ks.map((i, c) => {
      const a = pos('i', i), b = pos('d', G.S.links[i]); if (!a || !b) return '';
      const dx = (b.x - a.x) * 0.45, cl = G.S.resp ? (G.S.links[i] === i ? 'ok' : 'mal') : 'u-c' + (c % 6);
      return `<path class="u-l ${cl}" d="M${a.x} ${a.y}C${a.x + dx} ${a.y} ${b.x - dx} ${b.y} ${b.x} ${b.y}"/>`;
    }).join('') + '<path class="u-l temp" d=""/>';
  }
  function arrastreIni(e) {
    const it = e.target.closest && e.target.closest('.u-it');
    if (!it || !G || G.tipo !== 'unir' || G.S.resp || e.button > 0) return;
    arr = { el: it, lado: it.dataset.l, k: +it.dataset.k, x: e.clientX, y: e.clientY, mov: false, id: e.pointerId };
  }
  function arrastreMov(e) {
    if (!arr) return;
    if (!arr.mov && Math.hypot(e.clientX - arr.x, e.clientY - arr.y) < 8) return;
    if (!arr.mov) { arr.mov = true; try { arr.el.setPointerCapture(arr.id); } catch (_) { /* nada */ } arr.el.classList.add('sel'); }
    e.preventDefault();
    const U = R.querySelector('.unir'), t = U && U.querySelector('.u-l.temp'); if (!t) return;
    const box = U.getBoundingClientRect(), r = arr.el.getBoundingClientRect();
    const x1 = (arr.lado === 'i' ? r.right : r.left) - box.left, y1 = r.top + r.height / 2 - box.top, x2 = e.clientX - box.left, y2 = e.clientY - box.top, dx = (x2 - x1) * 0.45;
    t.setAttribute('d', `M${x1} ${y1}C${x1 + dx} ${y1} ${x2 - dx} ${y2} ${x2} ${y2}`);
  }
  function arrastreFin(e) {
    if (!arr) return;
    const a = arr; arr = null;
    if (!a.mov) return;
    tragarClick = true; setTimeout(() => { tragarClick = false; }, 0);
    const bajo = document.elementFromPoint(e.clientX, e.clientY), dst = bajo && bajo.closest('.u-it');
    if (dst && dst.dataset.l !== a.lado) unirPar(a.lado === 'i' ? a.k : +dst.dataset.k, a.lado === 'i' ? +dst.dataset.k : a.k);
    pintar();
  }
  function quitarTemp() { const t = R && R.querySelector('.u-l.temp'); if (t) t.setAttribute('d', ''); }

  // Clasificar
  INI.clasificar = (G, j) => { G.S = { orden: mezclar(rango(j.items.length)), pos: {}, sel: null, resp: false }; G.total = j.items.length; };
  PINTA.clasificar = G => {
    const S = G.S, j = G.j, n = j.items.length, puestos = Object.keys(S.pos).length;
    const ficha = k => {
      const it = j.items[k], st = S.resp ? (S.pos[k] === it[1] ? 'ok' : 'mal') : '';
      return `<button class="ficha ${S.sel === k ? 'sel' : ''} ${st}" data-a="g-c" data-k="${k}" ${S.resp ? 'disabled' : 'draggable="true"'}>${conIco(it[0])}${st === 'mal' ? `<small class="va">va en ${sinHtml(conIco(j.cajas[it[1]])).trim()}</small>` : ''}</button>`;
    };
    const libres = S.orden.filter(k => !(k in S.pos));
    const malos = S.resp ? rango(n).filter(k => S.pos[k] !== j.items[k][1]) : [];
    return { hud: S.resp ? `${G.ok} de ${n} bien` : `${puestos} de ${n} ubicadas`, prog: puestos / n, body: `
      ${S.resp ? '' : `<div class="pozo" data-caja="-1">${libres.length ? libres.map(ficha).join('') : '<span class="vacio">Listo: ya ubicaste todas. Comprobá.</span>'}</div>`}
      <div class="cajas" style="--n:${j.cajas.length}">${j.cajas.map((c, ci) => `<div class="caja ${S.sel != null ? 'abierta' : ''}" data-a="g-caja" data-c="${ci}" data-caja="${ci}">
        <h4>${conIco(c)}</h4><div class="c-fichas">${S.orden.filter(k => S.pos[k] === ci).map(ficha).join('') || '<span class="vacio">Tocá una ficha y después acá</span>'}</div></div>`).join('')}</div>
      ${S.resp ? fb(!malos.length, malos.length ? `${malos.length === 1 ? 'Una ficha' : malos.length + ' fichas'} en otra caja:` : '¡Todas en su lugar!',
        malos.map(k => `<span class="par-ok"><b>${conIco(j.items[k][0])}</b> → ${conIco(j.cajas[j.items[k][1]])}${j.items[k][2] ? ` <small>(${j.items[k][2]})</small>` : ''}</span>`).join(''), botonSig(true))
      : `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${puestos < n ? 'disabled' : ''}>Comprobar</button><span class="ayuda">Tocá una ficha y después la caja, o arrastrala. Para sacarla, tocala.</span></div>`}` };
  };
  ACC.clasificar = (a, ds) => {
    const S = G.S, j = G.j;
    if (a === 'g-sig' && S.resp) return terminar();
    if (S.resp) return;
    if (a === 'g-c') {
      const k = +ds.k;
      if (S.sel != null && S.sel !== k && k in S.pos) { S.pos[S.sel] = S.pos[k]; S.sel = null; return pintar(); }   // tocó una ficha ya puesta con otra elegida: va a esa caja
      if (k in S.pos) { delete S.pos[k]; S.sel = k; } else S.sel = S.sel === k ? null : k;
      return pintar();
    }
    if (a === 'g-caja' && S.sel != null) { const c = +ds.c; if (c < 0) delete S.pos[S.sel]; else S.pos[S.sel] = c; S.sel = null; return pintar(); }
    if (a === 'g-comp' && Object.keys(S.pos).length === j.items.length) {
      S.resp = true;
      rango(j.items.length).forEach(k => S.pos[k] === j.items[k][1] ? acierto(10) : fallo({ q: j.items[k][0], tu: j.cajas[S.pos[k]], bien: j.cajas[j.items[k][1]], ex: j.items[k][2] }));
      G.flot = null; pintar();
    }
  };

  // Ordenar
  INI.ordenar = (G, j) => { G.S = { rondas: j.rondas.map(r => ({ r, pozo: mezclarDistinto(r.items.length), orden: [], resp: false })) }; G.total = j.rondas.reduce((a, r) => a + r.items.length, 0); };
  PINTA.ordenar = G => {
    const R_ = G.S.rondas[G.i], it = R_.r.items, n = it.length, ult = G.i + 1 === G.S.rondas.length;
    const bien = R_.resp ? R_.orden.filter((k, p) => k === p).length : 0;
    return { hud: `Ronda ${G.i + 1} de ${G.S.rondas.length}`, prog: (G.i + R_.orden.length / n) / G.S.rondas.length, body: `
      <h3 class="o-tit">${esc(R_.r.t)}</h3>
      <ol class="o-lista">${rango(n).map(p => { const k = R_.orden[p]; const st = R_.resp ? (k === p ? 'ok' : 'mal') : '';
        return `<li class="slot ${k != null ? 'lleno' : ''} ${st}"><span class="o-n">${p + 1}</span>${k != null ? `<button class="o-f" data-a="g-o-q" data-p="${p}" ${R_.resp ? 'disabled' : ''}>${conIco(it[k])}</button>` : `<span class="vacio">${p === R_.orden.length ? 'Tocá abajo el que va acá' : ''}</span>`}</li>`; }).join('')}</ol>
      ${R_.resp ? '' : `<div class="o-pozo">${R_.pozo.filter(k => !R_.orden.includes(k)).map(k => `<button class="ficha" data-a="g-o" data-k="${k}">${conIco(it[k])}</button>`).join('')}</div>`}
      ${R_.resp ? fb(bien === n, bien === n ? '¡En orden!' : 'El orden correcto es:', (bien === n ? '' : `<ol class="o-bien">${it.map(x => `<li>${conIco(x)}</li>`).join('')}</ol>`) + (R_.r.ex || ''), botonSig(ult))
      : `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${R_.orden.length < n ? 'disabled' : ''}>Comprobar</button><button class="btn" data-a="g-o-borrar" ${R_.orden.length ? '' : 'disabled'}>Empezar de nuevo</button></div>`}` };
  };
  ACC.ordenar = (a, ds) => {
    const R_ = G.S.rondas[G.i], n = R_.r.items.length;
    if (a === 'g-sig' && R_.resp) return siguienteRonda();
    if (R_.resp) return;
    if (a === 'g-o') { const k = +ds.k; if (!R_.orden.includes(k)) R_.orden.push(k); return pintar(); }
    if (a === 'g-o-q') { R_.orden.splice(+ds.p, 1); return pintar(); }
    if (a === 'g-o-borrar') { R_.orden = []; return pintar(); }
    if (a === 'g-comp' && R_.orden.length === n) {
      R_.resp = true;
      let malas = 0; R_.orden.forEach((k, p) => { if (k === p) acierto(5); else { malas++; G.racha = 0; } });
      if (malas) fallo({ q: R_.r.t, tu: R_.orden.map(k => R_.r.items[k]).join(' → '), bien: R_.r.items.join(' → '), ex: R_.r.ex });
      G.flot = null; pintar();
    }
  };

  // Contrarreloj (verdadero o falso)
  INI.vf = (G, j) => { G.S = { rondas: mezclar(j.items), seg: j.segundos || Math.max(45, j.items.length * 6), quedan: 0, corriendo: false, resp: null, tiempo: false }; G.S.quedan = G.S.seg * 1000; G.total = j.items.length; };
  PINTA.vf = G => {
    const S = G.S;
    const reloj_ = `<div class="vf-reloj ${S.quedan < 10000 ? 'poco' : ''}"><i style="width:${100 * S.quedan / (S.seg * 1000)}%"></i><span>${Math.ceil(S.quedan / 1000)} s</span></div>`;
    if (!S.corriendo) return { hud: `${G.S.rondas.length} afirmaciones`, prog: 0, body: `${reloj_}
      <div class="vf-intro"><p>Tenés <b>${S.seg} segundos</b> para ${G.S.rondas.length} afirmaciones. El reloj se frena mientras leés la explicación.</p>
      <p class="ayuda">Teclas: <kbd>V</kbd> verdadero · <kbd>F</kbd> falso · <kbd>Enter</kbd> seguir.</p>
      <button class="btn prim grande" data-a="g-start">${ic('vf')} ¡Arrancar!</button></div>` };
    const x = S.rondas[G.i], ult = G.i + 1 === S.rondas.length;
    return { hud: `${G.i + 1} de ${S.rondas.length}`, prog: (G.i + (S.resp != null ? 1 : 0)) / S.rondas.length, body: `${reloj_}
      <div class="vf-carta ${S.resp != null ? (S.resp === x[1] ? 'ok' : 'mal') : ''}">${conIco(x[0])}</div>
      <div class="vf-bot"><button class="btn vf-v" data-a="g-vf" data-v="1" ${S.resp != null ? 'disabled' : ''}>Verdadero</button><button class="btn vf-f" data-a="g-vf" data-v="0" ${S.resp != null ? 'disabled' : ''}>Falso</button></div>
      ${S.resp != null ? fb(S.resp === x[1], S.resp === x[1] ? '¡Bien!' : `No: es ${x[1] ? 'verdadero' : 'falso'}.`, x[2], botonSig(ult, ult ? 'Ver resultado' : 'Seguir ›')) : ''}` };
  };
  ACC.vf = (a, ds) => {
    const S = G.S;
    if (a === 'g-start' && !S.corriendo) { S.corriendo = true; S.t0 = performance.now(); return pintar(); }
    if (!S.corriendo) return;
    const x = S.rondas[G.i];
    if (a === 'g-vf' && S.resp == null) {
      S.resp = ds.v === '1';
      if (S.resp === x[1]) { acierto(10); clearTimeout(S.auto); S.auto = setTimeout(() => { if (G && G.S === S && S.resp != null && !G.fin && V.v === 'juego') accion('g-sig'); }, x[2] ? 1700 : 700); }
      else fallo({ q: x[0], tu: S.resp ? 'Verdadero' : 'Falso', bien: x[1] ? 'Verdadero' : 'Falso', ex: x[2] });
      pararReloj(); return pintar();
    }
    if (a === 'g-sig' && S.resp != null) { clearTimeout(S.auto); S.resp = null; G.i++; if (G.i >= S.rondas.length) return terminar(); return pintar(); }
  };
  function arrancarReloj() {
    pararReloj();
    const S = G.S; let t = performance.now();
    reloj = setInterval(() => {
      if (!R || !R.isConnected || !G || G.S !== S || G.fin || V.v !== 'juego') return pararReloj();
      const ahora = performance.now(); S.quedan -= ahora - t; t = ahora;
      if (S.quedan <= 0) { S.quedan = 0; S.tiempo = true; G.resumen = `Se terminó el tiempo: ${G.ok} de ${G.total} bien`; return terminar(); }
      const b = R.querySelector('.vf-reloj'); if (b) { b.querySelector('i').style.width = (100 * S.quedan / (S.seg * 1000)) + '%'; b.querySelector('span').textContent = Math.ceil(S.quedan / 1000) + ' s'; b.classList.toggle('poco', S.quedan < 10000); }
    }, 100);
  }
  function pararReloj() { if (reloj) { clearInterval(reloj); reloj = null; } }

  // Casos (y desafío final)
  function pintaPregunta(x, P, extraHud) {
    const multi = Array.isArray(x.r), ult = G.i + 1 === G.S.rondas.length && G.tipo !== 'desafio';
    const okDe = k => multi ? x.r.includes(k) : k === x.r;
    const bien = P.resp && (multi ? x.r.length === P.marc.length && x.r.every(k => P.marc.includes(k)) : P.marc[0] === x.r);
    return `${x.tema ? `<span class="p-tema c-${x.tema.color}">${esc(x.tema.titulo)}</span>` : ''}
      ${x.s ? `<div class="caso-s">${conIco(x.s)}</div>` : ''}
      <p class="caso-q">${conIco(x.q)}${multi ? ' <small>(puede haber varias)</small>' : ''}</p>
      <div class="ops">${P.ops.map((k, pos) => {
        const st = P.resp ? (okDe(k) ? 'ok' : P.marc.includes(k) ? 'mal' : 'apagada') : P.marc.includes(k) ? 'marcada' : '';
        return `<button class="op ${multi ? 'multi' : ''} ${st}" data-a="g-op" data-k="${k}" ${P.resp ? 'disabled' : ''}><span class="op-l">${multi ? (P.marc.includes(k) ? '✓' : '') : pos + 1}</span>${conIco(x.op[k])}</button>`;
      }).join('')}</div>
      ${!P.resp && multi ? `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${P.marc.length ? '' : 'disabled'}>Comprobar</button></div>` : ''}
      ${P.resp ? fb(bien, bien ? '¡Bien!' : multi ? 'No del todo: las correctas están en verde.' : `No: era «${sinHtml(conIco(x.op[x.r]))}».`, x.ex, botonSig(ult, G.tipo === 'desafio' && G.S.vidas === 0 ? 'Ver resultado' : null)) : ''}${extraHud || ''}`;
  }
  function responder(x, P) {
    const multi = Array.isArray(x.r);
    P.resp = true;
    const bien = multi ? x.r.length === P.marc.length && x.r.every(k => P.marc.includes(k)) : P.marc[0] === x.r;
    if (bien) acierto(10);
    else fallo({ tema: x.tema ? x.tema.titulo : '', q: (x.s ? x.s + ' ' : '') + x.q, tu: P.marc.map(k => x.op[k]).join(' · '), bien: multi ? x.r.map(k => x.op[k]).join(' · ') : x.op[x.r], ex: x.ex });
    return bien;
  }
  INI.caso = (G, j) => { G.S = { rondas: mezclar(j.items).map(x => ({ x, ops: x.vf ? [0, 1] : mezclar(rango(x.op.length)), marc: [], resp: false })) }; G.total = G.S.rondas.length; };
  PINTA.caso = G => { const P = G.S.rondas[G.i]; return { hud: `Caso ${G.i + 1} de ${G.S.rondas.length}`, prog: (G.i + (P.resp ? 1 : 0)) / G.S.rondas.length, body: pintaPregunta(P.x, P) }; };
  ACC.caso = (a, ds) => {
    const P = G.S.rondas[G.i], x = P.x, multi = Array.isArray(x.r);
    if (a === 'g-sig' && P.resp) return siguienteRonda();
    if (P.resp) return;
    if (a === 'g-op') { const k = +ds.k; if (multi) { P.marc = P.marc.includes(k) ? P.marc.filter(y => y !== k) : [...P.marc, k]; return pintar(); } P.marc = [k]; responder(x, P); return pintar(); }
    if (a === 'g-comp' && multi && P.marc.length) { responder(x, P); return pintar(); }
  };

  // Desafío final: preguntas de todos los temas y 3 vidas
  function poolDesafio() {
    const P = [];
    TEMAS.forEach(t => t.juegos.forEach(j => {
      if (j.tipo === 'caso') j.items.forEach(x => P.push(Object.assign({ tema: t }, x)));
      if (j.tipo === 'vf') j.items.forEach(([a, v, ex]) => P.push({ tema: t, s: '', q: a, op: ['Verdadero', 'Falso'], r: v ? 0 : 1, ex, vf: true }));
      if (j.tipo === 'quien') {
        const todos = j.items.map(x => x.r).concat((j.distr || []).map(d => d[0]));
        j.items.forEach(x => { const otros = mezclar(todos.filter(r => r !== x.r)).filter((r, i, a) => a.indexOf(r) === i).slice(0, 3); P.push({ tema: t, s: x.pistas.join(' '), q: '¿Quién soy?', op: [x.r, ...otros], r: 0, ex: x.ex }); });
      }
    }));
    return mezclar(P);
  }
  function empezarDesafio() {
    const rondas = poolDesafio().map(x => ({ x, ops: x.vf ? [0, 1] : mezclar(rango(x.op.length)), marc: [], resp: false }));
    G = { t: null, j: { id: 'desafio', titulo: 'Desafío final', consigna: 'Preguntas de todos los temas. Cada error te saca una vida; con 3 errores se termina.' },
          tipo: 'desafio', i: 0, ok: 0, total: rondas.length, pts: 0, racha: 0, maxRacha: 0, errores: [], fin: false, res: null, S: { rondas, vidas: 3 } };
    ir({ v: 'juego', id: 'desafio' });
  }
  INI.desafio = () => {};
  PINTA.desafio = G => {
    const P = G.S.rondas[G.i];
    return { hud: `Pregunta ${G.i + 1}`, prog: Math.min(1, G.ok / Math.max(1, est.desafio || 20)),
      extra: `<span class="vidas" title="Vidas">${[0, 1, 2].map(k => ic('corazon', k < G.S.vidas ? 'on' : '')).join('')}</span>`, body: pintaPregunta(P.x, P) };
  };
  ACC.desafio = (a, ds) => {
    const P = G.S.rondas[G.i], x = P.x, multi = Array.isArray(x.r);
    if (a === 'g-sig' && P.resp) { if (G.S.vidas <= 0 || G.i + 1 >= G.S.rondas.length) return terminarDesafio(); G.i++; return pintar(); }
    if (P.resp) return;
    const fin = () => { if (!responder(x, P)) G.S.vidas--; pintar(); };
    if (a === 'g-op') { const k = +ds.k; if (multi) { P.marc = P.marc.includes(k) ? P.marc.filter(y => y !== k) : [...P.marc, k]; return pintar(); } P.marc = [k]; return fin(); }
    if (a === 'g-comp' && multi && P.marc.length) fin();
  };
  function terminarDesafio() {
    const record = G.ok > est.desafio, antes = nivel(est.xp).i;
    if (record) est.desafio = G.ok;
    est.xp += G.pts; guardar();
    G.fin = true; G.resumen = `${G.ok} ${G.ok === 1 ? 'respuesta bien' : 'respuestas bien'}${record ? '' : ` (tu récord es ${est.desafio})`}`;
    G.res = { e: record && G.ok >= 10 ? 3 : 0, xp: G.pts, record, subio: nivel(est.xp).i > antes ? nivel(est.xp).nombre : '' };
    pintar();
  }

  // Memotest
  INI.memoria = (G, j) => { G.S = { cartas: mezclar(j.pares.flatMap((p, i) => [{ i, l: 0 }, { i, l: 1 }])), abiertas: [], hechas: [], intentos: 0, bloq: false, ultimo: null }; G.total = j.pares.length; };
  PINTA.memoria = G => {
    const S = G.S, j = G.j;
    return { hud: `<span class="m-int">${S.intentos}</span> intentos · <span class="m-par">${S.hechas.length}</span> de ${j.pares.length} pares`, prog: S.hechas.length / j.pares.length, body: `
      <div class="memo" style="--n:${S.cartas.length}">${S.cartas.map((c, k) => `<button class="carta lado${c.l} ${S.hechas.includes(c.i) ? 'hecha' : ''} ${S.abiertas.includes(k) ? 'abierta' : ''}" data-a="g-m" data-k="${k}" aria-label="Carta ${k + 1}">
        <span class="cara dorso">${ic('quien')}</span><span class="cara frente">${conIco(j.pares[c.i][c.l])}</span></button>`).join('')}</div>
      <p class="m-ult">${S.ultimo != null ? `${ic('tilde')} <b>${conIco(j.pares[S.ultimo][0])}</b> ↔ ${conIco(j.pares[S.ultimo][1])}` : 'Dá vuelta dos cartas: si son pareja, quedan a la vista.'}</p>` };
  };
  ACC.memoria = (a, ds) => {
    const S = G.S, j = G.j;
    if (a !== 'g-m' || S.bloq) return;
    const k = +ds.k, c = S.cartas[k];
    if (S.abiertas.includes(k) || S.hechas.includes(c.i)) return;
    S.abiertas.push(k);
    const el = R.querySelector(`.carta[data-k="${k}"]`); if (el) el.classList.add('abierta');
    if (S.abiertas.length < 2) return;
    S.intentos++;
    const [a1, a2] = S.abiertas.map(x => S.cartas[x]);
    const hud = () => { const h = R.querySelector('.h-ronda'); if (h) h.innerHTML = `<span class="m-int">${S.intentos}</span> intentos · <span class="m-par">${S.hechas.length}</span> de ${j.pares.length} pares`; const b = R.querySelector('.h-barra i'); if (b) b.style.width = Math.round(100 * S.hechas.length / j.pares.length) + '%'; };
    if (a1.i === a2.i) {
      S.hechas.push(a1.i); S.ultimo = a1.i; acierto(10);
      S.abiertas.forEach(x => { const e = R.querySelector(`.carta[data-k="${x}"]`); if (e) e.classList.add('hecha'); });
      S.abiertas = []; hud();
      const u = R.querySelector('.m-ult'); if (u) u.innerHTML = `${ic('tilde')} <b>${conIco(j.pares[a1.i][0])}</b> ↔ ${conIco(j.pares[a1.i][1])}`;
      const pts = R.querySelector('.h-pts b'); if (pts) pts.textContent = G.pts;
      const ra = R.querySelector('.h-racha'); if (ra) { ra.lastChild.textContent = G.racha; ra.classList.toggle('on', G.racha >= 3); }
      flotar(G.flot); G.flot = null;
      if (S.hechas.length === j.pares.length) {
        const n = j.pares.length; G.ok = n; G.pct = Math.min(1, 1.5 * n / S.intentos); G.resumen = `${n} pares en ${S.intentos} intentos`;
        setTimeout(() => { if (G && G.S === S) terminar(); }, 900);
      }
    } else {
      G.racha = 0; S.bloq = true; hud();
      const ra = R.querySelector('.h-racha'); if (ra) { ra.lastChild.textContent = '0'; ra.classList.remove('on'); }
      setTimeout(() => {
        if (!G || G.S !== S) return;
        S.abiertas.forEach(x => { const e = R.querySelector(`.carta[data-k="${x}"]`); if (e) e.classList.remove('abierta'); });
        S.abiertas = []; S.bloq = false;
      }, 1000);
    }
  };

  // Completar
  INI.completar = (G, j) => {
    G.S = { rondas: mezclar(j.items).map(x => {
      const partes = x.t.split(/\[\[(.+?)\]\]/), huecos = partes.filter((_, k) => k % 2);
      return { x, partes, huecos, fichas: mezclar([...huecos, ...x.extra]), llenos: huecos.map(() => null), sel: 0, resp: false };
    }) };
    G.total = G.S.rondas.reduce((a, r) => a + r.huecos.length, 0);
  };
  PINTA.completar = G => {
    const P = G.S.rondas[G.i], ult = G.i + 1 === G.S.rondas.length, usados = P.llenos.filter(v => v != null);
    const bien = P.resp ? P.llenos.filter((f, h) => P.fichas[f] === P.huecos[h]).length : 0;
    let h = -1;
    const frase = P.partes.map((s, k) => {
      if (!(k % 2)) return conIco(s);
      h++; const f = P.llenos[h], st = P.resp ? (P.fichas[f] === P.huecos[h] ? 'ok' : 'mal') : '';
      return `<button class="hueco ${f != null ? 'lleno' : ''} ${!P.resp && P.sel === h ? 'sel' : ''} ${st}" data-a="g-h" data-h="${h}" ${P.resp ? 'disabled' : ''}>${f != null ? conIco(P.fichas[f]) : '&nbsp;'}</button>${st === 'mal' ? `<span class="corr">${conIco(P.huecos[h])}</span>` : ''}`;
    }).join('');
    return { hud: `Frase ${G.i + 1} de ${G.S.rondas.length}`, prog: (G.i + (P.resp ? 1 : 0)) / G.S.rondas.length, body: `
      <p class="frase">${frase}</p>
      ${P.resp ? '' : `<div class="o-pozo">${P.fichas.map((f, k) => `<button class="ficha ${usados.includes(k) ? 'usada' : ''}" data-a="g-f" data-k="${k}" ${usados.includes(k) ? 'disabled' : ''}>${conIco(f)}</button>`).join('')}</div>`}
      ${P.resp ? fb(bien === P.huecos.length, bien === P.huecos.length ? '¡Bien!' : 'Mirá lo que va en cada hueco (en verde, al lado).', P.x.ex, botonSig(ult))
      : `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${usados.length < P.huecos.length ? 'disabled' : ''}>Comprobar</button><span class="ayuda">Tocá un hueco y después la ficha. Para cambiarla, tocá el hueco.</span></div>`}` };
  };
  ACC.completar = (a, ds) => {
    const P = G.S.rondas[G.i];
    if (a === 'g-sig' && P.resp) return siguienteRonda();
    if (P.resp) return;
    if (a === 'g-h') { const h = +ds.h; if (P.llenos[h] != null) P.llenos[h] = null; P.sel = h; return pintar(); }
    if (a === 'g-f') {
      const k = +ds.k; if (P.llenos.includes(k)) return;
      let h = P.sel != null && P.llenos[P.sel] == null ? P.sel : P.llenos.indexOf(null); if (h < 0) return;
      P.llenos[h] = k; const sig = P.llenos.indexOf(null); P.sel = sig < 0 ? null : sig; return pintar();
    }
    if (a === 'g-comp' && !P.llenos.includes(null)) {
      P.resp = true;
      P.huecos.forEach((r, h) => P.fichas[P.llenos[h]] === r ? acierto(10) : fallo(null));
      if (P.huecos.some((r, h) => P.fichas[P.llenos[h]] !== r)) {
        let k = -1; const tuya = P.partes.map((s, i) => i % 2 ? `[${P.fichas[P.llenos[++k]]}]` : s).join(''); k = -1;
        G.errores.push({ q: P.partes.map((s, i) => i % 2 ? '___' : s).join(''), tu: tuya, bien: P.partes.map((s, i) => i % 2 ? `<b>${s}</b>` : s).join(''), ex: P.x.ex });
      }
      G.flot = null; pintar();
    }
  };

  // Mapa de relaciones
  INI.mapa = (G, j) => {
    const ocultos = j.nodos.filter(n => n[4]);
    G.S = { fichas: mezclar([...ocultos.map(n => n[1]), ...(j.extra || [])]), llenos: {}, sel: ocultos[0][0], resp: false };
    G.total = ocultos.length;
  };
  PINTA.mapa = G => {
    const S = G.S, j = G.j, W = j.ancho || 1000, H = j.alto || 500, ocultos = j.nodos.filter(n => n[4]), usados = Object.values(S.llenos);
    const puestos = usados.length;
    const nodo = ([id, txt, x, y, oc]) => {
      const f = S.llenos[id], st = S.resp && oc ? (S.fichas[f] === txt ? 'ok' : 'mal') : '';
      const dentro = oc ? (f != null ? conIco(S.fichas[f]) : '?') : conIco(txt);
      return `<div class="nodo ${oc ? 'oculto' : ''} ${oc && f != null ? 'lleno' : ''} ${!S.resp && S.sel === id ? 'sel' : ''} ${st}" data-n="${id}" style="left:${100 * x / W}%;top:${100 * y / H}%;width:${100 * (j.nodo_w || 150) / W}%">
        ${oc ? `<button data-a="g-n" data-id="${id}" ${S.resp ? 'disabled' : ''}>${dentro}</button>${st === 'mal' ? `<span class="corr">${conIco(txt)}</span>` : ''}` : `<span>${dentro}</span>`}</div>`;
    };
    const malos = S.resp ? ocultos.filter(n => S.fichas[S.llenos[n[0]]] !== n[1]).length : 0;
    return { hud: S.resp ? `${G.ok} de ${ocultos.length} bien` : `${puestos} de ${ocultos.length} completos`, prog: puestos / ocultos.length, body: `
      <p class="mapa-hint">Deslizá el mapa de costado para verlo entero.</p><div class="mapa-scroll"><div class="mapa" style="aspect-ratio:${W}/${H}"><svg class="m-aristas" aria-hidden="true"></svg>${j.nodos.map(nodo).join('')}</div></div>
      ${S.resp ? '' : `<div class="o-pozo">${S.fichas.map((f, k) => `<button class="ficha ${usados.includes(k) ? 'usada' : ''}" data-a="g-mf" data-k="${k}" ${usados.includes(k) ? 'disabled' : ''}>${conIco(f)}</button>`).join('')}</div>`}
      ${S.resp ? fb(!malos, malos ? `${malos === 1 ? 'Un cuadro quedó mal' : malos + ' cuadros quedaron mal'}: abajo de cada uno, lo que iba.` : '¡Mapa completo!', j.ex, botonSig(true))
      : `<div class="j-bot"><button class="btn prim" data-a="g-comp" ${puestos < ocultos.length ? 'disabled' : ''}>Comprobar</button><span class="ayuda">Tocá un cuadro con «?» y después la ficha. Sobran fichas.</span></div>`}` };
  };
  ACC.mapa = (a, ds) => {
    const S = G.S, j = G.j, ocultos = j.nodos.filter(n => n[4]);
    if (a === 'g-sig' && S.resp) return terminar();
    if (S.resp) return;
    if (a === 'g-n') { const id = ds.id; if (S.llenos[id] != null) delete S.llenos[id]; S.sel = id; return pintar(); }
    if (a === 'g-mf') {
      const k = +ds.k; if (Object.values(S.llenos).includes(k)) return;
      const id = S.sel && S.llenos[S.sel] == null ? S.sel : (ocultos.find(n => S.llenos[n[0]] == null) || [])[0]; if (!id) return;
      S.llenos[id] = k; const sig = ocultos.find(n => S.llenos[n[0]] == null); S.sel = sig ? sig[0] : null; return pintar();
    }
    if (a === 'g-comp' && Object.keys(S.llenos).length === ocultos.length) {
      S.resp = true;
      ocultos.forEach(n => S.fichas[S.llenos[n[0]]] === n[1] ? acierto(10) : fallo({ q: 'Cuadro del mapa', tu: S.fichas[S.llenos[n[0]]], bien: n[1], ex: '' }));
      G.flot = null; pintar();
    }
  };
  function dibujarMapa() {
    const M = R.querySelector('.mapa'); if (!M) return;
    const svg = M.querySelector('.m-aristas'), box = M.getBoundingClientRect(); if (!box.width) return;
    svg.setAttribute('viewBox', `0 0 ${box.width} ${box.height}`);
    const rect = id => { const n = M.querySelector(`[data-n="${id}"]`); const r = n.getBoundingClientRect(); return { x: r.left - box.left, y: r.top - box.top, w: r.width, h: r.height }; };
    const borde = (A, hx, hy) => { const cx = A.x + A.w / 2, cy = A.y + A.h / 2, dx = hx - cx, dy = hy - cy; const s = Math.min((A.w / 2 + 4) / Math.abs(dx || 1e-6), (A.h / 2 + 4) / Math.abs(dy || 1e-6)); return [cx + dx * s, cy + dy * s]; };
    let h = '<defs><marker id="dst-punta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="m-punta"/></marker></defs>', et = '';
    for (const [a, b, txt, t = 0.5] of G.j.aristas) {   // t: dónde va la etiqueta sobre la flecha (0 = el origen, 1 = la punta)
      const A = rect(a), B = rect(b);
      const [x1, y1] = borde(A, B.x + B.w / 2, B.y + B.h / 2), [x2, y2] = borde(B, A.x + A.w / 2, A.y + A.h / 2);
      h += `<line class="m-a" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" marker-end="url(#dst-punta)"/>`;
      et += `<text class="m-et" x="${x1 + (x2 - x1) * t}" y="${y1 + (y2 - y1) * t}" text-anchor="middle" dominant-baseline="middle">${esc(txt)}</text>`;
    }
    svg.innerHTML = h + et;
  }

  /* ---------- filminas: el reproductor ---------- */
  const pasoDe = x => typeof x === 'string' ? { d: x } : x;
  const slideF = () => F.d.slides[F.s];
  const pasoF = () => pasoDe(slideF().pasos[Math.max(0, F.p - 1)]);
  const claveF = () => F.s + ':' + F.p;
  const hechoF = () => !pasoF().espera || F.hechos.has(claveF());
  const durPaso = t => Math.max(2800, sinHtml(t).length * 62);
  const minutosDeck = d => Math.max(1, Math.round(d.slides.reduce((a, sl) => a + sl.pasos.reduce((b, x) => b + Math.max(3, sinHtml(pasoDe(x).d).length / 13) + (pasoDe(x).espera ? 12 : 0), 0), 0) / 60));
  const VOZ = { ok: typeof window !== 'undefined' && 'speechSynthesis' in window && typeof window.SpeechSynthesisUtterance !== 'undefined' };
  // Las voces del navegador: primero las naturales (las «Natural» u «Online» de Edge, las de Google, las «Premium» de Apple), después las de Argentina y Latinoamérica
  function puntajeVoz(v) {
    const n = v.name; let p = 0;
    if (/natural|neural/i.test(n)) p += 60;
    if (/premium|enhanced|mejorad/i.test(n)) p += 40;
    if (/google/i.test(n)) p += 30;
    if (/online/i.test(n)) p += 15;
    if (!v.localService) p += 5;
    p += /^es[-_]AR/i.test(v.lang) ? 14 : /^es[-_](419|US|MX|CO|CL|UY|PY|PE)/i.test(v.lang) ? 9 : /^es[-_]ES/i.test(v.lang) ? 4 : 0;
    return p;
  }
  const vocesEs = () => VOZ.ok ? speechSynthesis.getVoices().filter(v => /^es/i.test(v.lang)).sort((a, b) => puntajeVoz(b) - puntajeVoz(a) || a.name.localeCompare(b.name)) : [];
  const vozNatural = v => !!v && puntajeVoz(v) >= 30;
  function vozEs() {
    const vs = vocesEs();
    return vs.find(v => v.name === est.vozNombre) || vs[0] || null;
  }
  function llenarVoces() {
    const sel = R && R.querySelector('[data-voz-sel]'); if (!sel) return;
    const vs = vocesEs(), v = vozEs();
    sel.innerHTML = vs.length ? vs.map(x => `<option value="${esc(x.name)}" ${v && x.name === v.name ? 'selected' : ''}>${esc(x.name.replace(/^Microsoft |^Google /, ''))} · ${esc(x.lang)}${vozNatural(x) ? ' ★' : ''}</option>`).join('') : '<option>Cargando voces…</option>';
    const av = R.querySelector('.fpd-vozaviso');
    if (av) av.hidden = !vs.length || vs.some(vozNatural);
  }
  function decir(t) {
    return new Promise(res => {
      if (!VOZ.ok || !F || !F.voz) return res();
      try {
        speechSynthesis.cancel();
        const txt = sinHtml(t).replace(/[«»]/g, '').replace(/…/g, '.'), u = new SpeechSynthesisUtterance(txt), v = vozEs();
        u.lang = v ? v.lang : 'es-AR'; if (v) u.voice = v; u.rate = vozNatural(v) ? 1.07 : 1.02; u.pitch = 1;
        let listo = false; const fin = () => { if (!listo) { listo = true; res(); } };
        u.onend = fin; u.onerror = fin; setTimeout(fin, 3000 + txt.length * 110);
        speechSynthesis.speak(u);
      } catch (e) { res(); }
    });
  }
  function callar() { try { if (VOZ.ok) speechSynthesis.cancel(); } catch (e) { /* nada */ } }
  function pararFilmina() { if (F) { F.tok++; clearTimeout(F.t); } callar(); }
  function abrirDeck(id) {
    if (!FIL.decks[id]) { G = null; return ir({ v: 'inicio', aviso: id }); }
    pararFilmina();
    F = { id, d: FIL.decks[id], s: -1, p: 0, play: false, voz: !!est.voz && VOZ.ok, tok: 0, t: null, hechos: new Set(), sel: null, fin: false };
    G = null; ir({ v: 'filmina', d: id });
  }
  const vozBoton = () => VOZ.ok ? `<button class="fl-voz ${F.voz ? 'on' : ''}" data-a="fl-voz" aria-pressed="${F.voz}">${ic(F.voz ? 'voz' : 'mudo')}<span>${F.voz ? 'Con voz' : 'Sin voz'}</span></button>` : '';
  function vFilmina() {
    const d = F.d, p = PIL[F.id] || {}, n = d.slides.length, g = est.decks[F.id] || {}, ip = FIL.pilares.indexOf(p);
    if (F.fin) return `${migas(`<span class="aqui">${esc(d.titulo)}</span>`)}
      <div class="fpd c-${d.color}"><div class="fl-mega">¡Listo!</div><h2>Terminaste ${esc(d.titulo)}</h2><p>Ya lo viste entero. Si querés, fijalo con un juego o seguí con otro pilar.</p>
        <div class="fpd-bot"><button class="btn prim grande" data-a="inicio">${ic('atras')}Volver a los pilares</button><button class="btn grande" data-a="fl-empezar" data-play="1" data-desde="0">${ic('play')}Verlo otra vez</button></div></div>`;
    if (F.s < 0) return `${migas(`<span class="aqui">${esc(d.titulo)}</span>`)}
      <div class="fpd c-${d.color}">
        <span class="fpd-ico">${ic(d.ico)}</span><small>${ip >= 0 ? 'Pilar ' + (ip + 1) : 'Final'}</small>
        <h2>${esc(d.titulo)}</h2><p>${esc(d.desc)}</p>
        <span class="fpd-meta">${n} filminas · unos ${minutosDeck(d)} minutos</span>
        <div class="fpd-bot"><button class="btn prim grande" data-a="fl-empezar" data-play="1">${ic('play')}Mirar</button><button class="btn grande" data-a="fl-empezar" data-play="0">${ic('adelante')}A mi ritmo</button></div>
        ${vozBoton()}
        ${VOZ.ok ? `<div class="fpd-vozsel"><label>Voz <select data-voz-sel aria-label="Elegí la voz"><option>Cargando voces…</option></select></label><button class="linkb" data-a="fl-probar">Probar</button></div>
        <p class="fpd-vozaviso" hidden>Tu navegador solo tiene voces de robot. En <b>Microsoft Edge</b> (o en Chrome con las voces de Google) vas a tener voces naturales: elegí una con ★.</p>` : ''}
        <p class="fpd-ayuda">«Mirar» avanza solo y se frena cuando te toca hacer algo. «A mi ritmo»: tocá la filmina o la flecha para seguir.</p>
        ${g.s > 0 && !g.fin ? `<p class="fpd-seguir">Ibas por la filmina ${g.s + 1}. <button class="linkb" data-a="fl-empezar" data-play="0" data-desde="0">Empezar desde el principio</button></p>` : ''}
        <div class="fpd-lista">${d.slides.map((x, k) => `<button class="fpd-it ${g.fin || k <= (g.s ?? -1) ? 'visto' : ''}" data-a="fl-empezar" data-play="0" data-desde="${k}"><i>${k + 1}</i>${esc(x.t || d.titulo)}</button>`).join('')}</div>
      </div>`;
    const sl = slideF();
    return `<div class="fl c-${d.color}">
      <div class="fl-barra"><button class="miga" data-a="inicio">‹ Pilares</button><b>${esc(d.titulo)}</b><span class="fl-n">${F.s + 1} / ${n}</span><button class="fl-ic" data-a="fl-pantalla" title="Pantalla completa">${ic('pantalla')}</button></div>
      <div class="fl-prog">${d.slides.map((x, k) => `<button class="fl-seg ${k < F.s ? 'lleno' : k === F.s ? 'actual' : ''}" data-a="fl-ir" data-s="${k}" title="${esc(x.t || d.titulo)}" aria-label="Filmina ${k + 1}"><i></i></button>`).join('')}</div>
      <div class="fl-escena">${sl.t ? `<h2 class="fl-t">${esc(sl.t)}</h2>` : ''}<div class="fl-cuerpo">${sl.h()}</div></div>
      <div class="fl-sub"><span class="fl-sub-ico">${ic('mano')}</span><p class="fl-sub-t"></p></div>
      <div class="fl-ctrl">
        <button class="fl-b" data-a="fl-ant" title="Atrás (←)" aria-label="Atrás">${ic('atras')}</button>
        <button class="fl-b play" data-a="fl-play" title="Reproducir o pausar (P)" aria-label="Reproducir o pausar">${ic(F.play ? 'pausa' : 'play')}</button>
        <button class="fl-b sig" data-a="fl-sig" title="Siguiente (→)" aria-label="Siguiente">${ic('adelante')}</button>
        ${vozBoton()}
      </div>
    </div>`;
  }
  function animar(el) {
    const an = el.dataset.anim || 'fade', d = parseFloat(el.dataset.d || 0) * 1000;
    if (an === 'dibujar') {
      el.querySelectorAll('path.l, line').forEach(pa => { let L = 0; try { L = pa.getTotalLength(); } catch (e) { /* nada */ } if (L && pa.animate) pa.animate([{ strokeDasharray: L, strokeDashoffset: L }, { strokeDasharray: L, strokeDashoffset: 0 }], { duration: 800, delay: d, easing: 'ease-out', fill: 'backwards' }); });
      el.querySelectorAll('.p').forEach(h => { if (h.animate) h.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 250, delay: d + 700, fill: 'backwards' }); });
      return;
    }
    el.style.animationDelay = (d / 1000) + 's';
    el.classList.remove('an-' + an); void el.getBoundingClientRect(); el.classList.add('an-' + an);
  }
  function aplicarPaso(anim) {
    const E = R.querySelector('.fl-escena'); if (!E) return;
    const p = F.p;
    E.querySelectorAll('[data-p]').forEach(el => {
      const n = +el.dataset.p, h = el.dataset.hasta ? +el.dataset.hasta : 1e9, vis = n <= p && p <= h;
      if (vis && el.classList.contains('fl-oc')) { el.classList.remove('fl-oc'); if (anim && n === p) animar(el); }
      else if (!vis) el.classList.add('fl-oc');
      if (el.dataset.hasta) el.classList.toggle('fl-fuera', !vis);   // lo que se reemplaza en el mismo lugar no ocupa espacio mientras no está
    });
    E.querySelectorAll('[data-cl]').forEach(el => el.dataset.cl.split(/\s+/).forEach(x => { const [n, c] = x.split(':'); el.classList.toggle(c, p >= +n); }));
    const t = R.querySelector('.fl-sub-t');
    if (t) { t.innerHTML = conIco(p ? pasoF().d : ''); if (anim) { t.classList.remove('entra'); void t.offsetWidth; t.classList.add('entra'); } }
    estadoEspera();
    const seg = R.querySelector('.fl-seg.actual i'); if (seg) seg.style.width = Math.round(100 * p / slideF().pasos.length) + '%';
  }
  function estadoEspera() {
    const falta = F.p > 0 && !hechoF(), sub = R.querySelector('.fl-sub'), sig = R.querySelector('.fl-b.sig');
    if (sub) sub.classList.toggle('espera', falta);
    if (sig) sig.classList.toggle('bloq', falta);
  }
  function alPaso() {
    const tok = ++F.tok; clearTimeout(F.t);
    const ps = pasoF(), t0 = Date.now();
    const sigue = () => {
      if (tok !== F.tok || !F.play || V.v !== 'filmina' || !hechoF()) return;
      const falta = F.voz ? 650 : Math.max(700, durPaso(ps.d) - (Date.now() - t0));
      F.t = setTimeout(() => { if (tok === F.tok && F.play && V.v === 'filmina') siguiente(); }, falta);
    };
    if (F.voz) decir(ps.d).then(sigue); else { callar(); sigue(); }
  }
  function completarF() {
    if (F.hechos.has(claveF())) return;
    F.hechos.add(claveF()); estadoEspera();
    const tok = F.tok;
    if (F.play) { clearTimeout(F.t); F.t = setTimeout(() => { if (tok === F.tok && F.play && V.v === 'filmina') siguiente(); }, 1600); }
  }
  function siguiente() {
    if (!F || F.s < 0 || F.fin || V.v !== 'filmina') return;
    if (!hechoF()) { const s = R.querySelector('.fl-sub'); if (s) { s.classList.remove('sacudir'); void s.offsetWidth; s.classList.add('sacudir'); } return; }
    if (F.p < slideF().pasos.length) { F.p++; aplicarPaso(true); return alPaso(); }
    if (F.s + 1 < F.d.slides.length) return irSlide(F.s + 1);
    terminarDeck();
  }
  function irSlide(k) {
    F.s = k; F.p = 0; F.sel = null;
    const g = est.decks[F.id] || {}; g.s = Math.max(g.s ?? -1, k); est.decks[F.id] = g; guardar();
    pintar(); F.p = 1; aplicarPaso(true); alPaso();
    const f = R.querySelector('.fl'); if (f && !document.fullscreenElement && f.getBoundingClientRect().top < 0) f.scrollIntoView({ block: 'start' });
  }
  function anterior() {
    if (!F || F.s < 0) return;
    if (F.p > 1) F.p--; else if (F.s > 0) { F.s--; F.p = F.d.slides[F.s].pasos.length; } else return;
    F.tok++; clearTimeout(F.t); callar(); pintar(); if (F.play || F.voz) alPaso();
  }
  function terminarDeck() {
    const g = est.decks[F.id] || {};
    if (!g.fin) est.xp += 50;
    g.fin = true; g.s = F.d.slides.length - 1; est.decks[F.id] = g; guardar();
    pararFilmina(); F.play = false; F.fin = true; F.conf = false; pintar();
  }
  function togglePlay() {
    if (!F || F.s < 0) return;
    F.play = !F.play;
    const b = R.querySelector('.fl-b.play'); if (b) b.innerHTML = ic(F.play ? 'pausa' : 'play');
    if (F.play) { if (hechoF()) alPaso(); } else { F.tok++; clearTimeout(F.t); callar(); }
  }
  function toggleVoz() {
    F.voz = !F.voz; est.voz = F.voz; guardar();
    R.querySelectorAll('.fl-voz').forEach(b => { b.classList.toggle('on', F.voz); b.setAttribute('aria-pressed', F.voz); b.innerHTML = ic(F.voz ? 'voz' : 'mudo') + `<span>${F.voz ? 'Con voz' : 'Sin voz'}</span>`; });
    if (!F.voz) callar(); else if (F.s >= 0 && F.p > 0) alPaso();
  }
  function flotarEn(el, txt) { const s = document.createElement('span'); s.className = 'flota'; s.textContent = txt; el.appendChild(s); setTimeout(() => s.remove(), 1000); }
  function accionF(a, ds, el) {
    if (a === 'fl-volver') {
      const v = G && G.volver; G = null;
      if (!v || !FIL.decks[v.d]) return ir({ v: 'inicio' });
      if (!F || F.id !== v.d) F = { id: v.d, d: FIL.decks[v.d], s: v.s, p: v.p, play: false, voz: !!est.voz && VOZ.ok, tok: 0, t: null, hechos: new Set(), sel: null, fin: false };
      else Object.assign(F, { s: v.s, p: v.p, play: false, fin: false });
      return ir({ v: 'filmina', d: v.d });
    }
    if (!F) return;
    if (a === 'fl-empezar') {
      const g = est.decks[F.id] || {}, k = ds.desde != null ? +ds.desde : g.fin ? 0 : Math.max(0, g.s || 0);
      F.play = ds.play === '1'; F.fin = false; F.hechos = new Set();
      return irSlide(Math.min(k, F.d.slides.length - 1));
    }
    if (a === 'fl-voz') return toggleVoz();
    if (a === 'fl-probar') { const antes = F.voz; F.voz = true; decir('Hola. Así suena esta voz explicando UML: un lenguaje para dibujar el sistema.').then(() => { F.voz = antes; }); return; }
    if (F.s < 0 || F.fin) return;
    if (a === 'fl-sig') return siguiente();
    if (a === 'fl-ant') return anterior();
    if (a === 'fl-play') return togglePlay();
    if (a === 'fl-ir') { callar(); return irSlide(+ds.s); }
    if (a === 'fl-pantalla') { const f = R.querySelector('.fl'); try { if (document.fullscreenElement) document.exitFullscreen(); else if (f && f.requestFullscreen) f.requestFullscreen(); } catch (e) { /* nada */ } return; }
    const espera = F.p > 0 ? pasoF().espera : null;
    const visibles = sel => [...R.querySelectorAll('.fl-escena ' + sel)].filter(x => !x.closest('.fl-oc'));
    if (a === 'fl-voltear') {
      el.classList.toggle('vuelta'); el.dataset.vista = '1';
      if (espera === 'voltear' && visibles('.fl-carta').every(c => c.dataset.vista)) completarF();
      return;
    }
    if (a === 'fl-op') {
      const q = el.closest('.fl-preg'); if (!q || q.classList.contains('resp')) return;
      const k = +ds.k, ok = +q.dataset.ok;
      q.classList.add('resp', k === ok ? 'bien' : 'malr');
      q.querySelectorAll('.fl-op').forEach((b, i) => b.classList.add(i === ok ? 'ok' : i === k ? 'mal' : 'apagada'));
      if (k === ok) { est.xp += 10; guardar(); flotarEn(el, '+10'); }
      if (espera === 'pregunta') completarF();
      return;
    }
    if (a === 'fl-ficha') {
      R.querySelectorAll('.fl-ficha.sel').forEach(x => x.classList.remove('sel'));
      if (F.sel === el) { F.sel = null; return; }
      F.sel = el; el.classList.add('sel'); return;
    }
    if (a === 'fl-cajita') {
      const f = F.sel; if (!f || !f.isConnected) return;
      if (f.dataset.c === ds.c) {
        el.querySelector('.fl-dentro').appendChild(f); f.classList.remove('sel'); f.classList.add('puesta', 'an-pop'); f.disabled = true; F.sel = null;
        est.xp += 2; guardar();
        const poz = el.closest('.fl-clasif').querySelector('.fl-pozo');
        if (!poz.querySelector('.fl-ficha')) { poz.innerHTML = `<span class="fl-listo">${ic('tilde')}¡Todas en su lugar!</span>`; if (espera === 'clasif') completarF(); }
      } else { [el, f].forEach(x => { x.classList.remove('nop'); void x.offsetWidth; x.classList.add('nop'); }); }
      return;
    }
    if (a === 'fl-accion') {
      const fn = (slideF().acciones || {})[ds.acc]; if (fn) fn(el, R.querySelector('.fl-escena'));
      el.classList.add('hecho'); el.disabled = true;
      if (espera === 'accion' && visibles('.fl-accion').every(b => b.classList.contains('hecho'))) completarF();
      return;
    }
    if (a === 'fl-juego') { const v = { d: F.id, s: F.s, p: F.p }; pararFilmina(); F.play = false; return empezar(ds.id, v); }
  }

  /* ---------- efectos ---------- */
  function flotar(txt) {
    const h = R && R.querySelector('.h-pts'); if (!h || !txt) return;
    const s = document.createElement('span'); s.className = 'flota'; s.textContent = txt; h.appendChild(s);
    setTimeout(() => s.remove(), 1000);
  }
  function confeti(sel) {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const c = R.querySelector(sel || '.res'); if (!c) return;
    const cols = ['#e0a21f', '#0e7490', '#b23a6b', '#2f7d4f', '#6d4fc2', '#c2560c'];
    const cont = document.createElement('div'); cont.className = 'confeti';
    for (let k = 0; k < 48; k++) {
      const p = document.createElement('i');
      p.style.left = (Math.random() * 100) + '%'; p.style.background = cols[k % cols.length];
      p.style.animationDelay = (Math.random() * 0.5) + 's'; p.style.setProperty('--x', (Math.random() * 120 - 60) + 'px'); p.style.setProperty('--r', (Math.random() * 720 - 360) + 'deg');
      cont.appendChild(p);
    }
    c.appendChild(cont); setTimeout(() => cont.remove(), 2600);
  }

  /* ---------- teclado ---------- */
  function tecla(e) {
    if (!R || !R.isConnected || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target && e.target.matches && e.target.matches('input, textarea, select')) return;
    const k = e.key;
    if (V.v === 'filmina' && F) {
      if (F.fin) return;
      if (F.s < 0) { if (k === 'Enter') { e.preventDefault(); accionF('fl-empezar', { play: '1' }); } return; }
      if (k === 'ArrowRight' || k === ' ' || k === 'PageDown') { e.preventDefault(); return siguiente(); }
      if (k === 'ArrowLeft' || k === 'PageUp') { e.preventDefault(); return anterior(); }
      if (k === 'p' || k === 'P' || k === 'k') { e.preventDefault(); return togglePlay(); }
      return;
    }
    if (V.v === 'aprender') { if (k === 'ArrowRight') { e.preventDefault(); accion('tarj-sig'); } else if (k === 'ArrowLeft' && V.i > 0) { e.preventDefault(); accion('tarj-ant'); } return; }
    if (V.v !== 'juego' || !G || G.fin) return;
    const sig = R.querySelector('[data-a="g-sig"]');
    if (k === 'Enter' && sig) { e.preventDefault(); return accion('g-sig'); }
    if (G.tipo === 'vf' && G.S.corriendo && G.S.resp == null && /^[vVfF]$/.test(k)) { e.preventDefault(); return accion('g-vf', { v: /v/i.test(k) ? '1' : '0' }); }
    if (G.tipo === 'vf' && !G.S.corriendo && k === 'Enter') { e.preventDefault(); return accion('g-start'); }
    if (/^[1-6]$/.test(k) && ['quien', 'caso', 'desafio'].includes(G.tipo)) {
      const b = R.querySelectorAll('.op:not([disabled])')[+k - 1]; if (b) { e.preventDefault(); b.click(); }
    }
  }

  return { montar, _tecla: tecla, _comparar: comparar, _ico: Object.keys(ICO), _iconos: Object.keys(I), _dib: DIB, _fil: FIL };
})();
