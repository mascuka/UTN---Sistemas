/* Filminas de «Teoría jugando»: los 4 pilares del teórico del 1º parcial, como un video que se puede tocar.
   Cada filmina tiene un título, su contenido (h) y sus pasos. En cada paso aparece lo marcado con data-p = ese paso
   (con su animación), se muestra el subtítulo (d) y, si hay voz, se lee. Un paso con «espera» frena hasta que se hace
   lo que pide: voltear (dar vuelta todas las tarjetas), pregunta, clasif (mandar las fichas a su caja) o accion (tocar
   los botones). window.DST_FILMINAS(H) devuelve { pilares, final, decks }. */
window.DST_FILMINAS = function (H) {
  'use strict';
  const { ic, ICO } = H, D = H.D;

  /* ---------- piezas ---------- */
  const atr = o => `${o.d ? ` data-d="${o.d}"` : ''}${o.hasta ? ` data-hasta="${o.hasta}"` : ''}${o.cl ? ` data-cl="${o.cl}"` : ''}${o.st ? ` style="${o.st}"` : ''}`;
  // aparece en el paso n con una animación (fade, pop, izq, der, arriba, abajo, crecer, salir, dibujar)
  const P = (n, an, h, o = {}) => `<div class="fl-p fl-oc ${o.c || ''}" data-p="${n}" data-anim="${an}"${atr(o)}>${h}</div>`;
  const PS = (n, an, h, o = {}) => `<span class="fl-p fl-oc ${o.c || ''}" data-p="${n}" data-anim="${an}"${atr(o)}>${h}</span>`;
  const PG = (n, an, h, o = {}) => `<g class="fl-oc ${o.c || ''}" data-p="${n}" data-anim="${an}"${atr(o)}>${h}</g>`;
  const fila = (h, c = '') => `<div class="fl-fila ${c}">${h}</div>`;
  const col = (h, c = '') => `<div class="fl-col ${c}">${h}</div>`;
  const caja = (t, c = '', sub = '') => `<div class="fl-caja ${c}">${t}${sub ? `<small>${sub}</small>` : ''}</div>`;
  const chip = (t, c = '') => `<span class="fl-chip ${c}">${t}</span>`;
  const nota = (t, c = '') => `<div class="fl-nota ${c}">${ic(c === 'mal' ? 'alerta' : 'pista')}<span>${t}</span></div>`;
  const icoGrande = (k, t, c = '') => `<div class="fl-icog ${c}"><span>${ic(k)}</span><b>${t}</b></div>`;
  const clase = (n, o = {}) => `<div class="fl-clase ${o.c || ''}"><div class="fc-n">${o.est ? ICO[o.est] : ''}${o.este ? `<small>${o.este}</small>` : ''}<b>${n}</b></div>` +
    (o.at ? `<div class="fc-a">${o.at.map(a => `<span>${a}</span>`).join('')}</div>` : '') + (o.me ? `<div class="fc-m">${o.me.map(a => `<span>${a}</span>`).join('')}</div>` : '') + '</div>';
  function flecha(tipo, w = 120, et = '', c = 'c') {
    const y = 14, x0 = 3, x1 = w - 3, rombo = tipo === 'agr' || tipo === 'com', pun = tipo === 'dep' || tipo === 'rea', tri = tipo === 'gen' || tipo === 'rea';
    const a = rombo ? x0 + 22 : x0, b = tri ? x1 - 15 : x1;
    let s = `<path class="l ${c} g ${pun ? 'pun' : ''}" d="M${a} ${y}H${b}"/>`;
    if (rombo) s += `<path class="p ${tipo === 'com' ? 'rombol' : 'rombo'} ${c}" d="M${x0} ${y}l11 -7 11 7 -11 7z"/>`;
    if (tri) s += `<path class="p tri ${c}" d="M${x1} ${y}l-15 -8v16z"/>`;
    if (tipo === 'dep') s += `<path class="p abierta ${c}" d="M${x1 - 11} ${y - 7}L${x1} ${y}L${x1 - 11} ${y + 7}"/>`;
    return `<span class="fl-fl" style="--w:${w}px">${et ? `<small>${et}</small>` : ''}<svg class="dib" viewBox="0 0 ${w} 28" aria-hidden="true">${s}</svg></span>`;
  }
  const carta = (frente, dorso, ico = '') => `<button class="fl-carta" data-a="fl-voltear"><span class="fl-cara fr">${ico ? ic(ico) : ''}<b>${frente}</b><small>${ic('mano')}tocá</small></span><span class="fl-cara ds"><span class="fl-dorso">${dorso}</span></span></button>`;
  const preg = (q, ops, ok, ex) => `<div class="fl-preg" data-ok="${ok}"><p class="fl-q">${q}</p><div class="fl-ops">${ops.map((o, k) => `<button class="fl-op" data-a="fl-op" data-k="${k}">${o}</button>`).join('')}</div><p class="fl-ex">${ex}</p></div>`;
  const clasif = (cajas, items) => `<div class="fl-clasif"><div class="fl-pozo">${items.map(([t, c], k) => `<button class="fl-ficha" data-a="fl-ficha" data-k="${k}" data-c="${c}">${t}</button>`).join('')}</div>` +
    `<div class="fl-cajitas" style="--n:${cajas.length}">${cajas.map((t, c) => `<div class="fl-cajita" data-a="fl-cajita" data-c="${c}"><b>${t}</b><div class="fl-dentro"></div></div>`).join('')}</div></div>`;
  const juego = (id, t, tipo, sub) => `<button class="fl-juego" data-a="fl-juego" data-id="${id}"><span class="fj-ico">${ic(tipo)}</span><span><small>${sub}</small><b>${t}</b></span></button>`;
  const svg = (w, h, cuerpo, c = '') => `<svg class="dib fl-svg ${c}" viewBox="0 0 ${w} ${h}" aria-hidden="true">${cuerpo}</svg>`;
  const boton = (acc, t, ico = 'tacho') => `<button class="btn fl-accion" data-a="fl-accion" data-acc="${acc}">${ic(ico)}${t}</button>`;

  /* ---------- los pilares ---------- */
  const pilares = [
    { id: 'uml', titulo: 'UML 2.0', sub: 'El lenguaje para dibujar el sistema', color: 'azul', ico: 'uml', sueltos: ['uml'] },
    { id: 'grasp', titulo: 'GRASP', sub: 'Quién hace cada cosa', color: 'rosa', ico: 'grasp', sueltos: ['grasp'] },
    { id: 'pud', titulo: 'PUD y análisis', sub: 'El proceso y para qué se analiza', color: 'teal', ico: 'ciclo', sueltos: ['pud', 'modelo'] },
    { id: 'me', titulo: 'Máquina de estados', sub: 'La vida de un objeto', color: 'naranja', ico: 'estados', sueltos: ['me'] },
  ];
  const final = { id: 'final', titulo: 'Final: cómo se conecta todo', sub: 'Los cuatro pilares juntos, en un mismo caso', color: 'violeta', ico: 'mapa', sueltos: [] };

  /* ---------- UML 2.0 ---------- */
  const uml = {
    titulo: 'UML 2.0', color: 'azul', ico: 'uml',
    desc: 'Qué es UML, cómo se arma un modelo, las dos familias de diagramas, cuáles se usan en el análisis y las relaciones entre clases. Lo que más toman en el teórico.',
    slides: [
      { t: '', pasos: [
          'UML es un lenguaje gráfico: sirve para visualizar, especificar, construir y documentar un sistema.',
          'Ojo: UML no es un proceso. No dice qué hacer ni cuándo. Eso lo dice el PUD, que usa UML para dibujar sus modelos.'],
        h: () => col(
          P(1, 'pop', '<div class="fl-mega">UML</div><div class="fl-mega-sub">Lenguaje Unificado de Modelado</div>') +
          fila([['ojo', 'Visualizar'], ['doc', 'Especificar'], ['martillo', 'Construir'], ['libro', 'Documentar']].map(([k, t], i) => P(1, 'arriba', icoGrande(k, t), { d: 0.5 + i * 0.25 })).join('')) +
          P(2, 'arriba', fila(caja('PUD', 'c grande', 'el proceso: qué y cuándo') + flecha('dep', 110, 'usa') + caja('UML', 'grande', 'el lenguaje: cómo dibujar')))) },

      { t: 'Modelo, vista y diagrama', pasos: [
          'Un modelo es el sistema completo, visto desde un punto de vista. Por ejemplo, el modelo de análisis.',
          'Una vista muestra un aspecto de ese modelo: lo estático, cómo es; o lo dinámico, cómo se comporta.',
          'Y cada vista se dibuja con diagramas: clases para lo estático; secuencia o comunicación para lo dinámico.',
          'La misma clase, Préstamo, aparece en las dos vistas. Con los diagramas se arman vistas, y las vistas forman el modelo.',
          { d: 'Pregunta del parcial 2026. Elegí una.', espera: 'pregunta' }],
        h: () => P(1, 'crecer', `<div class="fl-modelo"><span class="fl-etq">MODELO · Modelo de análisis</span>${fila(
          P(2, 'izq', `<div class="fl-vista"><span class="fl-etq">VISTA estática</span>${P(3, 'pop', `<div class="fl-hoja"><small>Diagrama de clases</small>${caja('Préstamo')}</div>`, { cl: '4:brilla' })}</div>`) +
          P(2, 'der', `<div class="fl-vista"><span class="fl-etq">VISTA dinámica</span>${fila(P(3, 'pop', `<div class="fl-hoja"><small>Secuencia</small>${caja(':Préstamo', 'mono')}</div>`, { d: 0.2, cl: '4:brilla' }) + P(3, 'pop', `<div class="fl-hoja"><small>Comunicación</small>${caja(':Préstamo', 'mono')}</div>`, { d: 0.4, cl: '4:brilla' }))}</div>`), 'tope')}</div>`) +
          P(5, 'arriba', preg('Si un diagrama está incompleto, ¿el modelo deja de valer?', ['Sí: hay que rehacerlo', 'No: el modelo se completa iteración a iteración'], 1,
            'El modelo se completa de a poco. Y otra trampa: cada flujo de trabajo usa varios diagramas, no uno solo.')) },

      { t: '¿De qué está hecho UML?', pasos: [
          { d: 'UML tiene tres partes. Tocá cada una para darla vuelta.', espera: 'voltear' },
          'Trampa clásica: fases, iteraciones y flujos de trabajo no son de UML. Son del PUD.'],
        h: () => fila(
          P(1, 'pop', carta('Bloques de construcción', '<b>Elementos</b> (clase, caso de uso, estado…), <b>relaciones</b> y <b>diagramas</b>.', 'uml')) +
          P(1, 'pop', carta('Reglas', 'Cómo se combinan los bloques: <b>nombres, alcance, visibilidad, integridad</b> y <b>ejecución</b>.', 'doc'), { d: 0.2 }) +
          P(1, 'pop', carta('Mecanismos comunes', '<b>Especificaciones, adornos, divisiones comunes</b> y <b>mecanismos de extensibilidad</b>.', 'engranaje'), { d: 0.4 })) +
          P(2, 'arriba', nota('<b>Fases, iteraciones y workflows</b> no son parte de UML: son del PUD.', 'mal')) },

      { t: 'Estereotipos: tipos nuevos', pasos: [
          'UML se puede extender. Un estereotipo crea un tipo nuevo de elemento a partir de uno que ya existe.',
          'Así nacen las tres clases del análisis: interfaz, control y entidad. Se escriben entre comillas angulares, o con su ícono.',
          'Los mecanismos de extensibilidad son tres: estereotipos, valores etiquetados y restricciones.'],
        h: () => col(P(1, 'pop', caja('Clase', 'grande')) +
          fila([['bnd', '«boundary»', 'interfaz'], ['ctl', '«control»', 'control'], ['ent', '«entity»', 'entidad']].map(([k, t, s], i) => P(2, 'salir', `<div class="fl-est">${ICO[k]}<b>${t}</b><small>${s}</small></div>`, { d: i * 0.2 })).join('')) +
          P(3, 'arriba', fila(chip('«estereotipo»') + chip('{etiqueta = valor}') + chip('{restricción}')))) },

      { t: 'Dos familias de diagramas', pasos: [
          'Los diagramas de UML 2.0 se dividen en dos familias: estructura, que es la foto, y comportamiento, que es la película.',
          'Estructura: clases, objetos, componentes, despliegue, paquetes y estructura compuesta.',
          'Comportamiento: casos de uso, actividad y máquina de estados.',
          'Y adentro de comportamiento hay un subgrupo: los de interacción. Secuencia, comunicación, tiempos y visión global.'],
        h: () => fila(
          P(1, 'izq', `<div class="fl-familia"><div class="ff-cab">${ic('camara')}<b>Estructura</b><small>la foto: cómo es</small></div><div class="ff-chips">${['Clases', 'Objetos', 'Componentes', 'Despliegue', 'Paquetes', 'Estructura compuesta'].map((t, i) => PS(2, 'pop', chip(t), { d: i * 0.15 })).join('')}</div></div>`) +
          P(1, 'der', `<div class="fl-familia"><div class="ff-cab">${ic('pelicula')}<b>Comportamiento</b><small>la película: qué hace</small></div><div class="ff-chips">${['Casos de uso', 'Actividad', 'Máquina de estados'].map((t, i) => PS(3, 'pop', chip(t), { d: i * 0.15 })).join('')}</div>` +
            P(4, 'crecer', `<div class="fl-subfam"><b>Interacción</b><div class="ff-chips">${['Secuencia', 'Comunicación', 'Tiempos', 'Visión global'].map((t, i) => PS(4, 'pop', chip(t, 'c'), { d: 0.3 + i * 0.15 })).join('')}</div></div>`) + '</div>', { d: 0.2 }), 'tope') },

      { t: 'Tu turno: ¿de qué familia es?', pasos: [
          { d: 'Tocá un diagrama y después su familia. Los de interacción van en su propia caja.', espera: 'clasif' },
          'Eso. Acordate: actividad es de comportamiento, pero no de interacción.'],
        h: () => P(1, 'arriba', clasif(['Estructura', 'Comportamiento', 'Interacción'],
          [['Clases', 0], ['Máquina de estados', 1], ['Secuencia', 2], ['Despliegue', 0], ['Actividad', 1], ['Comunicación', 2], ['Paquetes', 0], ['Casos de uso', 1]])) },

      { t: 'Secuencia y comunicación', pasos: [
          'Secuencia: los mensajes entre objetos, en orden, de arriba hacia abajo. Lo que importa es el tiempo.',
          'Comunicación: los mismos mensajes, pero se ven los enlaces entre los objetos, y van numerados: uno, uno punto uno, uno punto dos.',
          'Los dos muestran objetos, no clases: fijate los dos puntos delante del nombre.',
          { d: '¿Cuál destaca el orden en el tiempo?', espera: 'pregunta' }],
        h: () => fila(
          P(1, 'izq', `<div class="fl-panel"><b class="fl-pt">Secuencia</b>${svg(330, 226,
            D.vida(60, 8, ':Pantalla', 220, { w: 92 }) + D.vida(172, 8, ':Gestor', 220, { w: 84 }) + D.vida(278, 8, ':Cuota', 220, { w: 78 }) +
            PG(1, 'fade', D.msg(60, 172, 80, 'opcion()'), { d: 0.5 }) + PG(1, 'fade', D.msg(172, 278, 122, 'buscar()'), { d: 1.4 }) + PG(1, 'fade', D.msg(172, 278, 164, 'getMonto()'), { d: 2.3 }) +
            PG(1, 'dibujar', D.F(14, 60, 14, 214, { c: 'c' }), { d: 0.3 }) + `<text class="ts c" transform="translate(8 140) rotate(-90)" text-anchor="middle">tiempo</text>`)}</div>`) +
          P(2, 'der', `<div class="fl-panel"><b class="fl-pt">Comunicación</b>${svg(300, 226,
            D.camino('M108 56H190M230 72V160', 'l') + D.caja(16, 40, 92, 32, ':Pantalla', 'b', 'tb', 6) + D.caja(190, 40, 84, 32, ':Gestor', 'b', 'tb', 6) + D.caja(194, 160, 78, 32, ':Cuota', 'b', 'tb', 6) +
            PG(2, 'fade', D.F(118, 34, 180, 34, { c: 'c' }) + D.T(149, 20, '1: opcion()', 'tm c'), { d: 0.5 }) +
            PG(2, 'fade', D.F(246, 82, 246, 150, { c: 'c' }) + D.T(222, 102, '1.1: buscar()', 'tm c', 'end') + D.T(222, 126, '1.2: getMonto()', 'tm c', 'end'), { d: 1.3 }))}</div>`)) +
          P(3, 'arriba', fila(chip(':Cuota', 'c mono') + `<span class="fl-txt">es un objeto (una instancia), no la clase</span>`)) +
          P(4, 'arriba', preg('¿Cuál destaca el orden temporal de los mensajes?', ['Secuencia', 'Comunicación'], 0, 'Comunicación destaca los enlaces entre los objetos (la organización).'), { hasta: 4 }) },

      { t: '¿Cuáles se usan en el análisis?', pasos: [
          'No todos los diagramas sirven en el análisis.',
          'Componentes, despliegue y estructura compuesta describen la solución física: son de diseño e implementación.',
          'En el análisis se usan clases, secuencia o comunicación, máquina de estados y paquetes.'],
        h: () => P(1, 'fade', `<div class="fl-grilla">${[['Clases', 'si'], ['Objetos', ''], ['Paquetes', 'si'], ['Componentes', 'no'], ['Despliegue', 'no'], ['Estructura compuesta', 'no'],
          ['Casos de uso', ''], ['Actividad', ''], ['Máquina de estados', 'si'], ['Secuencia', 'si'], ['Comunicación', 'si']]
          .map(([t, u], i) => PS(1, 'pop', caja(t, 'chico'), { d: i * 0.08, cl: u === 'no' ? '2:tachado' : u === 'si' ? '3:brilla' : '3:apagado' })).join('')}</div>`) +
          P(2, 'arriba', nota('Componentes, despliegue y estructura compuesta: <b>la solución física</b> (diseño e implementación).', 'mal'), { hasta: 2 }) +
          P(3, 'arriba', nota('Vista estática: <b>clases</b>. Vista dinámica: <b>secuencia o comunicación</b>. Más <b>máquina de estados</b> y <b>paquetes</b>.')) },

      { t: 'Las relaciones entre clases', pasos: [
          '¿Cómo se relacionan dos clases? Hay cinco relaciones, y una más para las interfaces.',
          'Dependencia, asociación, agregación, composición, generalización y realización. Vamos de a una.'],
        h: () => col(P(1, 'pop', fila(caja('Clase A', 'grande') + `<span class="fl-signo">?</span>` + caja('Clase B', 'grande'))) +
          `<div class="fl-rels">${[['dep', 'Dependencia'], ['aso', 'Asociación'], ['agr', 'Agregación'], ['com', 'Composición'], ['gen', 'Generalización'], ['rea', 'Realización']]
            .map(([k, t], i) => P(2, 'izq', `${flecha(k, 120)}<b>${t}</b>`, { d: i * 0.35, c: 'fl-rel' })).join('')}</div>`) },

      { t: 'Dependencia: «la usa un ratito»', pasos: [
          'Dependencia: una clase usa a otra un ratito. Por ejemplo, cuando la recibe como parámetro en un método.',
          'Se dibuja con una flecha punteada. Si Fecha cambia, puede afectar al gestor, pero no quedan enlazados.'],
        h: () => col(P(1, 'pop', fila(clase('GestorX', { est: 'ctl', me: ['calcularMora(f: Fecha)'] }) + `<span class="fl-viaje">${flecha('dep', 150, 'usa')}<i class="fl-token"></i></span>` + clase('Fecha', { at: ['día', 'mes', 'año'] })))) +
          P(2, 'arriba', nota('No la guarda como atributo: <b>la usa y la suelta</b>. Flecha <b>punteada</b> con punta abierta.')) },

      { t: 'Asociación: «la conoce siempre»', pasos: [
          'Asociación: un enlace estable. Un préstamo siempre conoce a sus cuotas.',
          'En cada punta va la multiplicidad: un préstamo tiene una o muchas cuotas.'],
        h: () => col(fila(P(1, 'izq', clase('Préstamo', { est: 'ent', at: ['monto', 'fecha'] })) + P(1, 'dibujar', flecha('aso', 150, 'tiene'), { d: 0.4 }) +
          P(1, 'der', `<div class="fl-pila">${clase('Cuota', { est: 'ent', at: ['número', 'vencimiento'] })}${PS(2, 'abajo', '<i></i><i></i>', { c: 'fl-sombras' })}</div>`, { d: 0.2 })) +
          P(2, 'pop', fila(chip('1', 'c') + `<span class="fl-txt">préstamo</span>` + `<span class="fl-txt">tiene</span>` + chip('1..*', 'c') + `<span class="fl-txt">cuotas</span>`))) },

      { t: 'Agregación o composición', pasos: [
          { d: 'Las dos son todo y parte. La diferencia se ve cuando borrás el todo. Tocá los dos botones.', espera: 'accion' },
          'Agregación, rombo vacío: la parte sobrevive. Composición, rombo lleno: la parte muere con el todo.'],
        h: () => fila(
          P(1, 'izq', `<div class="fl-todo" data-tipo="agr"><b class="fl-pt">Agregación</b>${fila(caja('Equipo', 'todo grande') + flecha('agr', 90) + `<div class="fl-partes">${caja('Jugador', 'parte')}${caja('Jugador', 'parte')}${caja('Jugador', 'parte')}</div>`)}${boton('agr', 'Borrar el Equipo')}${P(2, 'pop', nota('La parte <b>sobrevive</b>: rombo vacío. Equipo ◇— Jugador'))}</div>`) +
          P(1, 'der', `<div class="fl-todo" data-tipo="com"><b class="fl-pt">Composición</b>${fila(caja('Factura', 'todo grande') + flecha('com', 90) + `<div class="fl-partes">${caja('Detalle', 'parte')}${caja('Detalle', 'parte')}${caja('Detalle', 'parte')}</div>`)}${boton('com', 'Borrar la Factura')}${P(2, 'pop', nota('La parte <b>muere con el todo</b>: rombo lleno. Factura ◆— Detalle', 'mal'))}</div>`, { d: 0.2 }), 'tope'),
        acciones: {
          agr: (el, E) => { const t = el.closest('.fl-todo'); t.classList.add('borrado'); },
          com: (el, E) => { const t = el.closest('.fl-todo'); t.classList.add('borrado'); },
        } },

      { t: 'Generalización y realización', pasos: [
          'Generalización: la relación «es un». El hijo hereda todo lo del padre. Triángulo vacío apuntando al padre.',
          'Realización: una interfaz promete un contrato y una clase lo cumple. Es la flecha punteada con triángulo.'],
        h: () => fila(
          P(1, 'izq', `<div class="fl-panel"><b class="fl-pt">Generalización · «es un»</b>${col(clase('Préstamo', { c: 'c', at: ['monto', 'fecha'] }) + `<span class="fl-vert">${flecha('gen', 70)}</span>` +
            fila(clase('PréstamoPersonal', { at: [PS(1, 'fade', '<i>monto, fecha</i>', { d: 1, c: 'fl-hereda' }), 'garante'] }) + clase('PréstamoHipotecario', { at: [PS(1, 'fade', '<i>monto, fecha</i>', { d: 1.3, c: 'fl-hereda' }), 'inmueble'] })))}</div>`) +
          P(2, 'der', `<div class="fl-panel"><b class="fl-pt">Realización · promete y cumple</b>${col(clase('Notificador', { este: '«interface»', c: 'c', me: ['avisar()'] }) + `<span class="fl-vert">${flecha('rea', 70)}</span>` + clase('ServicioMail', { me: ['avisar()'] }))}</div>`), 'tope') },

      { t: 'Jugá: ¿qué relación es?', pasos: [
          { d: 'Primera: Factura y DetalleFactura.', espera: 'pregunta' },
          { d: 'Segunda: el gestor y la Fecha que recibe.', espera: 'pregunta' },
          { d: 'Tercera: Equipo y Jugador.', espera: 'pregunta' },
          'Tres de tres. Las relaciones ya son tuyas.'],
        h: () => P(1, 'arriba', preg('El detalle no existe sin su factura y pertenece a una sola.', [flecha('agr', 70) + ' Agregación', flecha('com', 70) + ' Composición', flecha('aso', 70) + ' Asociación'], 1, 'Vive y muere con el todo: composición.'), { hasta: 1 }) +
          P(2, 'arriba', preg('El gestor recibe una Fecha por parámetro y la usa en un método.', [flecha('aso', 70) + ' Asociación', flecha('dep', 70) + ' Dependencia', flecha('com', 70) + ' Composición'], 1, 'La usa y la suelta: dependencia.'), { hasta: 2 }) +
          P(3, 'arriba', preg('El jugador puede existir sin el equipo y cambiarse de equipo.', [flecha('com', 70) + ' Composición', flecha('gen', 70) + ' Generalización', flecha('agr', 70) + ' Agregación'], 2, 'Todo y parte, pero la parte vive sola: agregación.'), { hasta: 3 }) +
          P(4, 'pop', `<div class="fl-mega chico">3 / 3</div>`) + P(4, 'arriba', fila([['com', 'Composición'], ['dep', 'Dependencia'], ['agr', 'Agregación']].map(([k, t]) => `<span class="fl-rel">${flecha(k, 80)}<b>${t}</b></span>`).join('')), { d: 0.3 }) },

      { t: 'Lo que te van a preguntar', pasos: [{ d: 'El resumen para el parcial. Dalas vuelta.', espera: 'voltear' }],
        h: () => `<div class="fl-cartas">${[
          ['Modelo, vista y diagrama', 'Con diagramas se arman <b>vistas</b>, y las vistas forman el <b>modelo</b>. Un diagrama incompleto no lo invalida.', 'uml'],
          ['Estructura y comportamiento', 'La <b>foto</b>: clases, objetos, componentes, despliegue, paquetes. La <b>película</b>: casos de uso, actividad, máquina de estados.', 'camara'],
          ['Interacción', 'Subgrupo de comportamiento: <b>secuencia, comunicación, tiempos, visión global</b>. Actividad no es de interacción.', 'pelicula'],
          ['No van en el análisis', '<b>Componentes, despliegue</b> y <b>estructura compuesta</b>: la solución física.', 'prohibido'],
          ['Agregación o composición', 'Rombo vacío: la parte <b>sobrevive</b>. Rombo lleno: <b>muere</b> con el todo.', 'enlace'],
          ['Estereotipo', 'Mecanismo de extensibilidad: un tipo nuevo, como <b>«boundary», «control», «entity»</b>.', 'engranaje']]
          .map(([f, d, k], i) => P(1, 'pop', carta(f, d, k), { d: i * 0.12 })).join('')}</div>` },

      { t: '¿Lo fijamos jugando?', pasos: ['Terminaste UML. Si querés, fijalo con un juego cortito; si no, seguí con otro pilar.'],
        h: () => `<div class="fl-juegos">${[['uml-unir', 'Cada relación con su flecha', 'unir', 'Unir con flechas'], ['uml-clasif', '¿Estructura, comportamiento o interacción?', 'clasificar', 'Clasificar'],
          ['uml-caso', '¿Qué relación es?', 'caso', 'Casos'], ['uml-vf', 'Contrarreloj de UML', 'vf', 'Verdadero o falso'], ['uml-mapa', 'El mapa de los diagramas', 'mapa', 'Mapa'], ['uml-memoria', 'Memotest de UML', 'memoria', 'Memotest']]
          .map(([id, t, k, s], i) => P(1, 'pop', juego(id, t, k, s), { d: i * 0.1 })).join('')}</div>` },
    ],
  };

  return { pilares, final, decks: { uml } };
};
