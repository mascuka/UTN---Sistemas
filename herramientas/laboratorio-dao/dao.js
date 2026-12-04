/* El parcial de DAO resuelto desde cero: con el enunciado, el CSV y el archivo de tests arma todo el programa en Python
   (la clase base, las subclases con su cálculo, la clase que guarda la colección con sus métodos y el main que lee el
   CSV). Los nombres (módulos, clases, constructores, métodos y atributos) los fija el test; las reglas salen del
   enunciado y los tipos de cada dato, del CSV. Antes de entregar, prueba el modelo contra cada assert del test (sin
   Python) y, si una regla admite más de una lectura, se queda con la que cumple.
   Uso: Dao.resolver({ enunciado, csvs: { 'x.csv': texto }, tests: { 'test_x.py': texto } })
        → { archivos: { 'ruta.py': código }, avisos: [], comprobacion: { ok, total, fallan: [] }, modelo } */
(function (raiz, fabrica) {
  if (typeof module === 'object' && module.exports) module.exports = fabrica(require('./test-lee.js'));
  else raiz.Dao = fabrica(raiz.TestLee);
})(typeof self !== 'undefined' ? self : this, function (TestLee) {
  'use strict';
  const sinTildes = s => String(s).normalize('NFD').replace(/[̀-ͯ]/g, '');
  const bajo = s => sinTildes(s).toLowerCase();
  const capital = s => s ? s[0].toUpperCase() + s.slice(1) : s;
  const palabrasDe = n => String(n).replace(/([a-z])([0-9])/g, '$1 $2').replace(/([a-z])([A-Z])/g, '$1 $2').replace(/([0-9])([A-Z][a-z])/g, '$1 $2').replace(/([A-Z])([A-Z][a-z])/g, '$1 $2').replace(/_/g, ' ').toLowerCase().split(/\s+/).filter(Boolean).map(bajo);
  const snake = s => bajo(s).replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '');
  const singular = w => w.replace(/(?<=[^aeiou])es$/, '').replace(/(?<=[aeiou])s$/, '').replace(/(?<=[bcdfgkmpt])s$/, '');
  // (las palabras que terminan como no termina ninguna española llevan solo «s»: pallet → pallets, robot → robots)
  const plural = w => /[aeiou]$/.test(w) ? w + 's' : /[bcfgkpt]$/.test(w) ? w + 's' : /z$/.test(w) ? w.slice(0, -1) + 'ces' : w + 'es';
  // el singular para nombrar una clase («aves» → ave, «clientes» → cliente, «camiones» → camion, «lapices» → lapiz)
  const singularNombre = w => /(?:ss|us|is)$/.test(w) ? w : /[bcdfgkpt][lr]es$/.test(w) ? w.slice(0, -1) : /[lnrdjy]es$/.test(w) ? w.slice(0, -2) : /[aeiou]ces$/.test(w) ? w.slice(0, -3) + 'z' : /s$/.test(w) ? w.slice(0, -1) : w;
  // la misma palabra en singular o plural: «noches» y «noche», «clientes» y «cliente» (singular saca el «es» entero)
  const mismaPal = (a, b) => { const x = singular(a), y = singular(b); return x === y || a === b + 's' || b === a + 's' || Math.min(x.length, y.length) >= 4 && x.replace(/e$/, '') === y.replace(/e$/, ''); };
  const num = s => Number(String(s).replace(/\$/g, '').replace(/[._](?=\d{3}\b)/g, '').replace(',', '.'));
  const NUMRE = '\\$?\\s*(\\d+(?:[.,_]\\d{3})*(?:[.,]\\d+)?)';
  const ORDINALES = { primer: 1, primero: 1, segundo: 2, tercer: 3, tercero: 3, cuarto: 4, quinto: 5, sexto: 6, septimo: 7, octavo: 8, noveno: 9, decimo: 10 };
  // el nombre de un dato a partir de cómo se dice: «una cantidad de butacas» → butacas, «el nombre del cliente» → cliente,
  // «un límite de compra» → limite_compra, «un peso máximo en kg» → peso_maximo
  const nombreDato = p => {
    const x = bajo(p).replace(/^(?:y\s+)?(?:admite|acepta|soporta|permite|tiene)\s+(?:hasta\s+)?/, '').replace(/^(?:un|una|el|la|los|las)\s+/, '')
      .replace(/\s+(?:en|medid[oa]s?\s+en)\s+(?:kg|kilos|pesos|litros|metros|m2|toneladas|horas|minutos)\b.*$/, '').replace(/^(?:cantidad|numero|total)(?:\s+(?:fij[oa]|maxim[oa]|total|limitad[oa]))?\s+de\s+(?=[a-z]{4,})/, '').replace(/^nombre\s+del?\s+/, '').trim();
    return snake(x.split(/\s+/).filter(w => w && !['de', 'del', 'la', 'el', 'los', 'las', 'en'].includes(w)).slice(0, 2).join(' '));
  };
  const datosDelContenedor = (tb, cw) => {
    const fr = (tb.match(new RegExp('(?:^|[.\\n:])\\s*(?:cada|el|la|un|una)\\s+' + cw + '(?:s|es)?\\s+(?:tiene|posee|cuenta\\s+con|lleva|se\\s+identifica\\s+con)\\s+([^.\\n]+)')) || [])[1];
    if (!fr) return [];
    return fr.split(/,\s*|\s+y\s+(?=(?:un|una|el|la|los|las|admite|acepta|soporta|permite)\b)|\s+(?=admite\b|acepta\b|soporta\b|permite\b)/).map(x => x.trim()).filter(Boolean).map(nombreDato).filter(Boolean);
  };
  const VACIAS = new Set('de del la el los las un una que en con por para a al se le les su sus y o es son lo cuyo cuya cual'.split(' '));
  // palabras del enunciado que nombran a un dato con otro nombre
  const SINONIMOS = { duracion: ['horas', 'parada', 'duracion', 'tiempo'], ganancia: ['resultado', 'ganancia'], rentable: ['indice', 'rentabilidad', 'rentable'], rentabilidad: ['indice', 'rentabilidad'],
    recaudacion: ['importe', 'recaudado', 'recaudacion'], recaudado: ['importe', 'recaudado'], gastos: ['gasto'], gasto: ['gasto'], caro: ['gasto', 'importe', 'costo', 'total'], caros: ['gasto', 'importe', 'costo', 'total'],
    alquileres: ['alquiler'], dormitorio: ['dormitorios', 'habitaciones'], dormitorios: ['dormitorios', 'habitaciones'], habitaciones: ['habitaciones', 'dormitorios'], nombre: ['nombre', 'propietario', 'operario', 'conductor', 'cliente'],
    importe: ['importe', 'alquiler', 'monto', 'precio', 'costo'], tecnico: ['tecnico'], pileta: ['pileta'], cantidad: ['cantidad'],
    kg: ['peso', 'kilos', 'kg'], kilo: ['peso', 'kilos'], kilos: ['peso', 'kilos'], km: ['distancia', 'kilometros', 'km'], kilometro: ['distancia', 'kilometros'], kilometros: ['distancia', 'kilometros'],
    hora: ['horas', 'duracion'], horas: ['horas', 'duracion'], minuto: ['minutos', 'duracion'], minutos: ['minutos', 'duracion'], dia: ['dias', 'duracion'], dias: ['dias', 'duracion'],
    ano: ['edad', 'antiguedad', 'anos'], anos: ['edad', 'antiguedad', 'anos'], edad: ['edad', 'anos'] };

  // ───────── El texto del enunciado
  function limpiar(t) {
    return String(t || '').replace(/\r/g, '').replace(/```[a-z]*\n?/g, '\n').replace(/\*\*([^*\n]+)\*\*/g, '$1').replace(/(^|[^\w*])\*([^*\n]+)\*(?![\w*])/g, '$1$2')
      .replace(/`([^`\n]+)`/g, '$1').replace(/^#+\s*/gm, '').replace(/[ \t]+([.,;:)])/g, '$1').replace(/ /g, ' ').replace(/×/g, ' × ')
      // la viñeta principal de un PDF: «●» o la «l» que deja la fuente de símbolos («l Subir una carga…»)
      .replace(/^[ \t]*(?:[●▪■◆]|l(?=\s+[A-ZÁÉÍÓÚÑ¿]))[ \t]+/gm, '● ');
  }
  // los ítems numerados del texto («1. Algo: …», «2. Otro»), también los que vienen en la misma línea, y los que van
  // con letras («a) El total facturado», «b. La cantidad…»)
  function items(t) {
    const out = [];
    const ls = t.split('\n');
    const nro = x => /^\d+$/.test(x) ? Number(x) : x.charCodeAt(0) - 96;
    for (let i = 0; i < ls.length; i++) {
      const l = ls[i].trim();
      if (/^(\d+)[.)-]\s+\S/.test(l) || /^\(?([a-h])[.)]\s+[A-ZÁÉÍÓÚ¿]/.test(l)) {
        const partes = l.split(/\s+(?=\d+[.)]\s+[A-ZÁÉÍÓÚ¿])/);
        for (const p of partes) { const m = p.match(/^\(?(\d+|[a-h])[.)-]?\)?\s+(.*)$/); if (m) out.push({ n: nro(m[1]), texto: m[2].trim(), linea: i }); }
        // la continuación en la línea siguiente (si no es otro ítem ni una línea en blanco)
        while (ls[i + 1] && ls[i + 1].trim() && !/^(\d+)[.)-]\s/.test(ls[i + 1].trim()) && !/^\(?[a-h][.)]\s/.test(ls[i + 1].trim()) && !/^[-*•●]\s/.test(ls[i + 1].trim()) && /^\s{2,}|^[a-záéíóú(]/.test(ls[i + 1])) { out[out.length - 1].texto += ' ' + ls[i + 1].trim(); i++; }
      }
    }
    return out;
  }
  // grupos de ítems seguidos (1, 2, 3…): la estructura del CSV y los métodos pedidos son listas distintas
  function listas(its) {
    const gs = [];
    for (const it of its) { const g = gs[gs.length - 1]; if (g && it.n === g[g.length - 1].n + 1 && it.linea - g[g.length - 1].linea <= 3) g.push(it); else gs.push([it]); }
    return gs;
  }
  // cada viñeta («- Equipaje Común: …») es una oración aparte, aunque no termine en punto
  const oraciones = t => t.split(/\n\s*\n|\n(?=[ \t]*[-*•●][ \t])/).flatMap(p => p.replace(/\n/g, ' ').split(/(?<=[.;!?])\s+/)).map(s => s.trim()).filter(Boolean);


  // ───────── Sin test: un test mínimo armado con el enunciado y el CSV (las clases, con cuántos datos se construyen, la
  // base, los métodos que se piden y, si hay un contenedor, sus requerimientos). No tiene asserts de valores: solo le
  // dice al motor qué clases y qué métodos hay; las cuentas salen del enunciado, como siempre.
  function testDesdeEnunciado(enunciado, csvs) {
    const texto = limpiar(enunciado), tb = bajo(texto), ors = oraciones(texto);
    const Cl = w => sinTildes(w).split(/[^A-Za-z0-9]+/).filter(Boolean).map(x => capital(x.toLowerCase())).join('');
    const info = Object.entries(csvs || {}).map(([n, t]) => {
      const ls = String(t).replace(/^﻿/, '').replace(/\r/g, '').split('\n').filter(l => l.trim());
      const sp = (ls[0] || '').includes(';') && !(ls[0] || '').includes(',') ? ';' : ',';
      const pr = ls.length ? ls[0].split(sp).map(x => x.trim()) : [];
      const enc = pr.length > 1 && pr.every(x => /^[A-Za-z_][\w ]*$/.test(x)) && !pr.every(x => /^(true|false|si|no)$/i.test(x));
      return { n, enc, cab: enc ? pr : [], filas: (enc ? ls.slice(1) : ls).map(l => l.split(sp).map(x => x.trim())) };
    });
    // 1) el contrato, si lo trae: «Casa(codigo, propietario, …) — redefine alquiler()», «Inmobiliaria() — ofrece: agregar(inmueble) …»
    const contrato = [];
    let act = null;
    for (const l of texto.split('\n')) {
      if (!l.trim()) { act = null; continue; }
      const c = l.match(/\b([A-Z][A-Za-z0-9_]*)\(([a-z_][\w]*(?:\s*,\s*[a-z_][\w]*)*)?\)/);
      if (c) { act = { n: c[1], params: (c[2] || '').split(',').map(x => x.trim()).filter(Boolean), linea: bajo(l), metodos: [] }; contrato.push(act); }
      if (act) for (const m of l.matchAll(/\b([a-z_][a-z0-9_]*)\(([^)]*)\)/g)) if (!act.metodos.some(x => x.n === m[1])) act.metodos.push({ n: m[1], params: m[2].split(',').map(x => x.trim()).filter(Boolean) });
    }
    // los códigos de tipo: «Tipo 1 = común; tipo 2 = express», «1 para casas y 2 para departamentos»
    const etiquetas = {};
    const segunda = {};
    for (const m of texto.matchAll(/(\d+)\s*(?:=|:|para|->|→)\s*(?:los\s+|las\s+|el\s+|la\s+|un\s+|una\s+)?[“"«]?([A-Za-záéíóúñ]+)(?:[ \t]+(?:de\s+|del\s+)?([A-Za-záéíóúñ]{3,}))?/g)) if (!(m[1] in etiquetas) && !/^(el|la|cada|que|los|las|si)$/i.test(m[2])) { etiquetas[m[1]] = bajo(m[2]); if (m[3]) segunda[m[1]] = bajo(m[3]); }
    // («tipo 1: reparación estándar», «tipo 2: reparación urgente»: si todos empiezan igual, lo que los distingue es lo que sigue)
    { const ks = Object.keys(etiquetas); if (ks.length >= 2 && ks.every(k => etiquetas[k] === etiquetas[ks[0]]) && ks.every(k => segunda[k]) && new Set(ks.map(k => segunda[k])).size === ks.length) for (const k of ks) etiquetas[k] = segunda[k]; }
    // «tipo (1 físico, 2 digital, 3 suscripción)»
    for (const p of texto.matchAll(/\btipo\s*\(([^)]*)\)/gi)) for (const m of p[1].matchAll(/(?:^|,\s*|\s+(?:y|o)\s+)(\d+|[A-Z]{1,2})\s*[=:]?\s+([A-Za-záéíóúñ]{2,}(?:\s+y\s+[a-záéíóúñ]{3,}|\s+[a-záéíóúñ]{3,})?)/g)) if (!(m[1] in etiquetas)) etiquetas[m[1]] = bajo(m[2]);
    const principal = info.find(i => tb.includes(bajo(i.n)) && i.cab.some(h => /^(tipo|categoria|clase|modalidad|rubro)$/i.test(bajo(h)))) || info.find(i => tb.includes(bajo(i.n))) || info[0];
    const iTipo = principal ? Math.max(0, principal.cab.findIndex(h => /^(tipo|categoria|clase|modalidad|rubro)$/i.test(bajo(h)))) : 0;
    // códigos con letras o palabras: «S para simple, D para doble y U para suite», o la columna ya dice «general», «3d», «vip»
    const valsT = principal ? [...new Set(principal.filas.map(f => f[iTipo]).filter(Boolean))] : [];
    if (Object.keys(etiquetas).length < 2 && valsT.length >= 2 && valsT.length <= 8 && valsT.some(v => !/^\d+$/.test(v)) && valsT.every(v => /^[A-Za-z0-9]{1,12}$/.test(v)))
    {
      const dice = Object.fromEntries(valsT.map(v => [v, (texto.match(new RegExp('(?:^|[^A-Za-z0-9])' + v + '\\s*(?:=|:|para|->|→|\\()\\s*(?:los\\s+|las\\s+|el\\s+|la\\s+|un\\s+|una\\s+)?[“"«]?([A-Za-záéíóúñ]+)')) || [])[1]]));
      const conNombre = principal.cab.some(h => /^(tipo|categoria|clase|modalidad|rubro)$/i.test(bajo(h)));
      if (conNombre || valsT.filter(v => dice[v]).length >= 2) for (const v of valsT) etiquetas[v] = bajo(dice[v] || v);
    }
    const conTipo = principal && Object.keys(etiquetas).length >= 2 && principal.filas.every(f => f[iTipo] == null || f[iTipo] in etiquetas || f[iTipo] === '');
    const nones = k => Array.from({ length: k }, () => 'None').join(', ');
    // el método que cada objeto calcula a su manera: «Calcular el importe final de cada envío según su tipo», «El peso de un
    // packing es…», «Envío común: el importe final es igual al costo base»
    const calculo = () => {
      const its = items(texto).map(x => bajo(x.texto));
      // («la edad promedio de los jugadores de cada equipo» agrupa por un dato: no es la cuenta de cada uno)
      const colsCsv = info.flatMap(i => i.cab).map(h => bajo(h));
      const poli = its.find(t => { const m = t.match(/\bde\s+cada\s+([a-z]+)/); return /segun\s+su\s+tipo|polimorfismo/.test(t) || !!m && !colsCsv.some(h => mismaPal(h, m[1])); });
      const limpio = t => t.replace(/^(?:calcular|calcule|informar|informe|mostrar|muestre|obtener|determinar)\s+/, '').replace(/^(?:el|la|los|las)\s+/, '')
        .split(/\s+(?:de\s+cada|segun|mediante|aplicando|usando|con)\b|\s*\(|[.:]/)[0].trim();
      if (poli && limpio(poli)) return [snake(limpio(poli))];
      // la cuenta que cada tipo hace a su manera es la que se dice nombrando un tipo («En un vuelo de cabotaje, el precio del
      // pasaje es…»); la que se dice para todos y usa esa («La recaudación de un vuelo es el precio del pasaje por…») va también
      const labs = (Object.keys(etiquetas).length ? Object.values(etiquetas) : info.length > 1 ? info.map(i => singularNombre(bajo(i.n.replace(/\.csv$/i, '')))) : []).filter(l => l && l.length >= 3);
      const nombre = x => snake(x.split(/\s+/).filter(w => !VACIAS.has(w)).join(' '));
      const porTipo = [], comunes = [];
      for (const o of ors.map(bajo)) {
        const m = o.match(/(?:^|[:,]\s*|\.\s+)(?:[-*•●]\s*)?(?:el|la)\s+([a-z]+(?:\s+(?:del?\s+)?[a-z]+)?)\s+(?:de\s+(?:un|una|cada)\s+(?:[a-z0-9]+\s+){1,4}?)?(?:es|cuesta|vale|sale)\b/);
        if (!m || /^(tipo|codigo|nombre|numero)$/.test(m[1])) continue;
        (labs.some(l => new RegExp('\\b' + l.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(o)) ? porTipo : comunes).push({ n: nombre(m[1]), o });
      }
      // «Los días de internación son los días entre la fecha de ingreso y la fecha de egreso»: un método de todos
      // «Un parcial está aprobado si la nota es 6 o más»: lo que cada tipo decide a su manera (esta_aprobado)
      const bools = [...new Set(ors.map(bajo).map(o => { const m = o.match(/^(?:[-*•●]\s*)?(?:un|una|el|la|cada)\s+([a-z]+(?:\s+[a-z]+){0,2}?)\s+(esta|es)\s+([a-z]+)\s+(?:si|cuando|solo\s+si)\b/);
        return m && labs.some(l => m[1].includes(l) || l.includes(m[1])) && !/^(un|una|de|el|la|mas|menos)$/.test(m[3]) ? snake(m[2] + ' ' + m[3]) : null; }).filter(Boolean))];
      // («Los días de atraso son…» → dias_atraso; «Los minutos de estadía son los minutos entre la hora…» → minutos_estadia)
      const fechas = [...new Set(ors.map(bajo).map(o => (o.match(/\b(?:los|el|la|las)\s+([a-z]+(?:\s+de\s+[a-z]+)?)\s+(?:son|es)\s+(?:los\s+|las\s+|la\s+cantidad\s+de\s+)?(?:dias|minutos|horas)\s+(?:que\s+(?:hay|pasan)\s+)?(?:transcurrid[oa]s\s+)?entre\b/) || [])[1]).filter(Boolean).map(x => snake(x.split(' ').filter(w => !VACIAS.has(w)).join(' '))))];
      if (porTipo.length) {
        const p0 = porTipo[0].n, ws = p0.split('_');
        return [...new Set([p0].concat(comunes.filter(c => c.n !== p0 && ws.every(w => c.o.includes(w))).map(c => c.n), fechas, bools))];
      }
      if (bools.length) return [...new Set(bools.concat(fechas))];
      const conFechas = r => [...new Set(r.concat(fechas))];
      // («El precio de venta de un medicamento de venta libre es…» → precio_venta)
      const f = tb.match(/\b(?:el|la)\s+([a-z]+(?:\s+(?:de\s+)?[a-z]+)?)\s+de\s+(?:un|una|cada)\s+(?:[a-z0-9]+\s+){1,4}?(?:es|cuesta|vale|sale)\b/);
      if (f) return conFechas([snake(f[1].split(/\s+/).filter(w => !VACIAS.has(w)).join(' '))]);
      const g = tb.match(/:\s*(?:el|la)\s+([a-z]+(?:\s+[a-z]+)?)\s+(?:es|son)\b/) || tb.match(/:\s*(?:paga|cobra|abona|cuesta|vale)\s+(?:el|la|los|las)\s+([a-z]+)/);
      return conFechas([g ? snake(g[1]) : 'importe']);
    };
    let base = null, subs = [], colector = null, ctorCol = [], metCol = [], metEnt = [];
    // el contenedor (con cualquier forma de CSV): «Subir una carga al camión», «Vender una entrada en la sala»
    const buscarContenedor = b0 => {
      const bw = b0 ? singular(b0) : '[a-z]+';
      const mc0 = [...tb.matchAll(new RegExp('\\b([a-z]+(?:ar|er|ir))\\s+(?:un|una)\\s+' + bw + '\\s+(?:al|del|en\\s+el|a\\s+la|a\\s+el|de\\s+la|en\\s+la)\\s+([a-z]+)', 'g'))].find(m => TestLee.AGREGA.test(m[1]) || TestLee.QUITA.test(m[1]));
      const cont = mc0 ? mc0[2] : null;
      if (cont && base) {
        const lista = plural(snake(b0)), medida = metEnt[0];
        colector = { n: Cl(cont), lista };
        // sus datos: «cada camión puede llevar hasta una carga máxima medida en kg»
        const dato = (tb.match(new RegExp('cada\\s+' + cont + '\\s+[a-z ]{0,30}?hasta\\s+(?:un|una)\\s+([a-z]+\\s+[a-z]+)')) || [])[1];
        const ident = (tb.match(new RegExp('cada\\s+' + cont + '\\s+(?:tiene|posee|cuenta\\s+con|se\\s+identifica\\s+con|lleva)\\s+(?:un|una)\\s+([a-z]+)')) || [])[1];
        const dd = datosDelContenedor(tb, cont);
        ctorCol = dd.length ? dd : (ident && !(dato && snake(dato).startsWith(ident)) ? [ident] : []).concat(dato ? [snake(dato)] : []);
        colector.texto = ident && ctorCol[0] === ident && !/^(numero|nro)$/.test(ident) ? 0 : -1;
        // cada requerimiento en viñeta, con un nombre: verbo + lo que nombra
        const vin = [];
        let deEstado = false, hdr = null;
        for (const l of texto.split('\n')) {
          const m = l.trim().match(/^([-*•●])\s+(.*)$/);
          if (!m) continue;
          const v = bajo(m[2]), ind = l.match(/^\s*/)[0].length;
          // los cambios de estado son las viñetas de abajo de «Cambiar el estado …:» (más adentro, o con otra viñeta)
          const debajo = hdr && (ind > hdr.ind || m[1] !== hdr.v);
          if (m[1] === '●' || /:\s*$/.test(v)) { deEstado = /\bestado\b/.test(v) && /:\s*$/.test(v); hdr = deEstado ? { ind, v: m[1] } : null; }
          else if (deEstado && debajo && v.split(' ').length <= 9) { vin.push({ v, estado: true }); continue; }
          else deEstado = false;
          vin.push({ v, estado: false });
        }
        const pon = (n, ps) => { if (!metCol.some(x => x.n === n)) metCol.push({ n, params: ps }); };
        for (const { v, estado } of vin) {
          let m;
          // «Termina la función y pasa a limpieza» → termina_funcion; «Vuelve a estar en venta» → vuelve_venta; «Se cierra» → se_cierra
          if (estado) {
            const ws = v.replace(/^(?:esta|o|y)\s+/, '').split(/,\s*(?=solo|solamente|unicamente|siempre|si\b|cuando|mientras)/)[0].replace(/[,.]/g, ' ').split(/\s+/).filter(Boolean);
            const cw = ws.filter(w => !VACIAS.has(w) && !/^(estar|pasa|pasar|queda|quedar)$/.test(w));
            pon(snake(cw.length >= 2 ? cw.slice(0, 2).join(' ') : ws.join(' ')), []); continue;
          }
          if ((m = v.match(/^([a-z]+(?:ar|er|ir))\s+(?:un|una)\s+([a-z]+)\s+por\s+(?:su|el|la)\s+([a-z]+)/)) && TestLee.QUITA.test(m[1])) pon(`${m[1]}_${snake(m[2])}`, ['"x"']);
          else if ((m = v.match(/^([a-z]+(?:ar|er|ir))\s+(?:un|una)\s+([a-z]+)/)) && (TestLee.AGREGA.test(m[1]) || TestLee.QUITA.test(m[1]))) pon(`${m[1]}_${snake(m[2])}`, [snake(m[2])]);
          else if ((m = v.match(/^saber\s+si\s+(?:un|una|el|la)?\s*([a-z]+)\s+(?:esta|es)\s+([a-z ]+?)(?:,|\s+que\b|:|$)/))) pon(snake((mismaPal(m[1], cont) ? '' : m[1] + ' ') + m[2]), []);
          else if (/^vaciar\b/.test(v)) pon('vaciar', []);
          else if ((m = v.match(/^([a-z]+(?:ar|er|ir))\s+(?:el|la|al)\s+(siguiente|proxim[oa])\b/))) pon(`${m[1]}_siguiente`, []);
          else if ((m = v.match(/^([a-z]+(?:ar|er|ir))\s+(?:los|las|todos\s+los|todas\s+las)\s+([a-z]+)\s+de\s+(?:un|una|el|la)\s+([a-z]+)/)) && TestLee.QUITA.test(m[1])) pon(`${m[1]}_${snake(m[2])}`, ['"x"']);
          else if ((m = v.match(/^([a-z]+(?:ar|er|ir))\s+([a-z]+)\b[^:]*:\s*(?:se\s+)?(?:suma|agrega|resta|descuenta|aumenta)\w*\s/))) pon(`${m[1]}_${snake(m[2])}`, ['1']);
          else if ((m = v.match(/^(?:conocer|obtener|saber|informar|devolver)\s+(?:cual\s+es\s+)?(?:el|la)\s+([a-z]+)\s+(mas\s+[a-z]+|de\s+mayor\s+[a-z]+|de\s+menor\s+[a-z]+)/))) pon(snake(m[1] + ' ' + m[2].replace(/^de\s+/, '')), []);
          else if (/^(conocer|saber|obtener|informar|calcular)\b.*\b(?:total|cantidad)\s+de\s+/.test(v)) {
            pon(`cantidad_${lista}`, []);
            if (medida && new RegExp('\\bsu\\s+' + medida.split('_')[0]).test(v)) pon(`${medida}_${lista}`, []);
            // lo que se pide además: «… y la recaudación de la sala», «… y el total del pedido»
            for (const p of v.split(/\s+y\s+/).slice(1)) {
              const m2 = p.match(/^(?:la|el|su)\s+([a-z]+)(\s+total)?/), w = m2 && m2[1];
              if (!w || w === 'cantidad') continue;
              // «… y el peso total del ascensor»: la suma de lo que mide cada cosa
              const cw0 = snake(cont).split('_'), ws0 = p.split(/,|\s+que\s+/)[0].split(/[\s.;:]+/).filter(x => x && !VACIAS.has(x) && !cw0.some(c => mismaPal(c, x)));
              const otras = medida ? ws0.filter(x => !medida.split('_').some(mw => mismaPal(mw, x)) && x !== 'total') : [];
              if (medida && w === medida.split('_')[0] && !otras.length) { if (!new RegExp('\\bsu\\s+' + w).test(v)) pon(m2[2] ? `${w}_total` : `${medida}_${lista}`, []); }
              else { const cw = snake(cont).split('_'); const ws = p.split(/,|\s+que\s+/)[0].split(/[\s.;:]+/).filter(x => x && !VACIAS.has(x) && !cw.some(c => mismaPal(c, x))); pon(snake(ws.slice(0, 3).join(' ')) || w, []); }
            }
          }
          else if (/\blistado\b|\blista\s+de\b|\bdetalle\b/.test(v)) pon(`${/\bdetalle\b/.test(v) ? 'detalle' : 'listado'}_${lista}`, []);
        }
      }
        };
    if (contrato.length >= 2) {
      const esCol = c => /contiene|coleccion|guarda|almacena|ofrece/.test(c.linea) || c.metodos.some(m => /^(agregar|add|cargar|registrar|subir)/.test(m.n) && m.params.length);
      colector = contrato.find(esCol) || null;
      const resto = contrato.filter(c => c !== colector);
      base = resto.find(c => /clase\s+base|abstract/.test(c.linea)) || resto.find(c => resto.every(o => o === c || c.params.every((p, i) => o.params[i] === p))) || null;
      subs = resto.filter(c => c !== base).map(c => ({ n: c.n, k: c.params.length, metodos: c.metodos.map(m => m.n) }));
      metEnt = [...new Set((base ? base.metodos.map(m => m.n) : []).concat(...subs.map(x => x.metodos)).filter(m => !/^__/.test(m)))];
      if (colector) { ctorCol = colector.params; metCol = colector.metodos.filter(m => m.n !== colector.n); }
      base = base ? base.n : null;
    } else if (conTipo) {
      // 2) un CSV con la columna tipo: la base («tipos de envíos», «Envío común: …», «De cada sucursal») y una subclase por tipo
      const labs = Object.values(etiquetas).map(e => singular(e));
      const antes = labs.map(l => (tb.match(new RegExp('\\b([a-z]{4,})\\s+' + l + '\\b')) || [])[1]).filter(w => w && !VACIAS.has(w) && !/^(tipo|para|cada|como|mismo|misma)$/.test(w));
      const tipos = (tb.match(/\btipos?\s+de\s+([a-z]+)/) || [])[1], cada = (tb.match(/\bde\s+cada\s+([a-z]+)/) || [])[1];
      // la base: «habitación simple / habitación doble», o lo que tiene los datos («De cada reserva se conoce…»), o «tipos de envíos»
      const conoce = (tb.match(/\bde\s+(?:cada|tod[oa]s\s+l[oa]s)\s+([a-z]{3,})\s+se\s+(?:conoce|conocen|registra|registran|sabe|saben|guarda|informa|tiene)\b/) || [])[1];
      const b0 = antes.length === labs.length && antes.every(w => mismaPal(w, antes[0])) ? antes[0] : conoce || tipos || cada || singular(bajo(principal.n.replace(/\.csv$/i, '')));
      base = Cl(singularNombre(b0));
      const pegado = antes.length === labs.length;
      const k = Math.max(0, principal.cab.length || Math.max(...principal.filas.map(f => f.length))) - 1;
      const est = listas(items(texto)).find(g => Math.abs(g.length - (k + 1)) <= 1 && g.some(x => /^(tipo|categoria|clase|modalidad|rubro)\b/.test(bajo(x.texto)) || /\b\d+\s*(?:=|:|para)\s*[a-z]/.test(bajo(x.texto))));
      const soloPara = principal.cab.map(h => { const m = tb.match(new RegExp('\\b' + bajo(h).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*\\(([^)]*)\\)'));
        const q = m && m[1].match(/\b(?:solo|solamente|unicamente)\s+(?:para|en|de)\s+(?:los|las|el|la)?\s*([a-z ]+?)\s*(?:[;,.)]|$)/); return q ? q[1] : null; });
      const kDe = e => !est ? k - soloPara.filter(q => q && !q.split(/\s+/).some(w => w.length > 3 && singular(e).split(/\s+/).some(x => mismaPal(x, w) || mismaPal(x, singular(w))))).length : est.filter(x => !/^(tipo|categoria|clase|modalidad|rubro)\b/.test(bajo(x.texto)) && !/\b\d+\s*(?:=|:|para)\s*[a-z]/.test(bajo(x.texto))).filter(x => {
        const ps = [...bajo(x.texto).matchAll(/si\s+es\s+(?:un|una)?\s*([a-z ]+?),\s*([^;]*)/g)];
        if (!ps.length) return true;
        const p = ps.find(q => q[1].includes(singular(e)) || singular(e).includes(q[1].trim().split(' ').pop()));
        return p && !/^\s*(?:0|-|vaci[oa]|nada|no\s+(?:se\s+usa|aplica|corresponde|tiene))\s*\.?$/.test(p[2]);
      }).length;
      // (un nombre de clase no puede empezar con un número: «3d» → Entrada3d)
      const ClE = e => e.split(/\s+/).filter(w => !VACIAS.has(w)).map(w => Cl(singularNombre(w))).join('');
      subs = Object.entries(etiquetas).map(([cod, e]) => ({ n: pegado || /^\d/.test(e) ? base + ClE(e) : ClE(e), k: kDe(e), cod }));
      metEnt = calculo();
      buscarContenedor(b0);
    } else if (info.length > 1) {
      // 3) un CSV por clase (cajas.csv, packing.csv, bidones.csv): «donde la carga puede ser un packing, una caja suelta, o un bidón»
      const b0 = (tb.match(/\b(?:la|el|una|un|cada)\s+([a-z]{4,})\s+puede\s+ser\s+(?:un|una)\b/) || tb.match(/\btipos?\s+de\s+([a-z]+)/) || [])[1] || (tb.match(/\bde\s+(?:cada|tod[oa]s\s+l[oa]s)\s+([a-z]{3,})\s+se\s+(?:conoce|conocen|registra|registran|sabe|saben|guarda|informa|tiene)\b/) || [])[1];
      // «producto suelto» en el texto: la clase es ProductoSuelto (si no, el nombre del CSV: cajas.csv → Caja)
      subs = info.map(i => { const w = singularNombre(bajo(i.n.replace(/\.csv$/i, ''))); return { n: b0 && new RegExp('\\b' + singular(b0) + '\\s+' + w).test(tb) ? Cl(singularNombre(b0)) + Cl(w) : Cl(w), k: i.cab.length || (i.filas[0] || []).length }; });
      base = b0 ? Cl(singularNombre(b0)) : null;
      metEnt = calculo();
      buscarContenedor(b0);
    }
    const acciones = [];
    for (const l of texto.split('\n')) {
      const m = bajo(l.trim()).match(/^(?:[-*•●]|\d+[.)])?\s*([a-z]+(?:ar|er|ir))\s+(?:una?|el|la)\s+(cantidad|monto|importe|valor|suma)\b[^:]*:\s*(?:se\s+)?(?:descuenta|resta|quita|saca|disminuye|reduce|suma|agrega|aumenta|incrementa|acumula|deposita|extrae)/);
      if (m && !acciones.includes(m[1])) acciones.push(m[1]);
    }
    if (!subs.length) return null;
    // el test: cada subclase construida (sus datos sin valores: los tipos salen del CSV), que es de la base, y sus métodos
    const ls = ['import pytest', '', `from solucion import ${[base, ...subs.map(x => x.n), colector && colector.n].filter(Boolean).join(', ')}`, '', '', 'def test_desde_el_enunciado():'];
    const adentro = [];
    if (conTipo && principal) for (const x of info) {
      if (x === principal || !x.cab.length) continue;
      const j = principal.cab.findIndex((h, jj) => jj !== iTipo && x.cab.some(h2 => mismaPal(bajo(h2), bajo(h))));
      if (j < 0) continue;
      adentro.push({ n: Cl(singularNombre(bajo(x.n.replace(/\.csv$/i, '')))), k: x.cab.length, pos: j - (j > iTipo ? 1 : 0) });
    }
    adentro.forEach((a, i) => ls.push(`    a${i} = ${a.n}(${nones(a.k)})`));
    if (adentro.length) ls[2] = ls[2] + ', ' + adentro.map(a => a.n).join(', ');
    subs.forEach((x, i) => {
      const as = Array.from({ length: x.k }, (_, j) => { const a = adentro.findIndex(a => a.pos === j); return a >= 0 ? `a${a}` : 'None'; });
      ls.push(`    x${i} = ${x.n}(${as.join(', ')})`);
      if (base) ls.push(`    assert isinstance(x${i}, ${base})`);
      for (const m of metEnt) ls.push(`    x${i}.${m}()`);
      for (const a of acciones) ls.push(`    x${i}.${a}(1)`);
    });
    if (colector) {
      const ej = ctorCol.map((p, i) => /^(numero|nro)$/.test(p) ? '1' : /^(butacas|plazas|lugares|asientos|cupos?|camas|cantidad|capacidad_personas|vacantes)/.test(p) ? '10'
        : /^(cliente|titular|dueno|propietario|responsable)$/.test(p) ? JSON.stringify(capital(p) + ' 1')
        : i === colector.texto || /nombre|razon|patente|descripcion|denominacion|titulo|codigo|identific|matricula|id$/.test(p) ? JSON.stringify(colector.n.slice(0, 3).toUpperCase() + '-001') : '100.0');
      ls.push(`    c = ${colector.n}(${ej.join(', ')})`, ...ctorCol.map((p, i) => `    assert c.${p} == ${ej[i]}`));
      if (colector.lista) ls.push(`    assert c.${colector.lista} == []`);
      for (const m of metCol) ls.push(`    c.${m.n}(${m.params.map(p => /^(?:\d+|".*")$/.test(p) ? p : 'x0').join(', ')})`);
    }
    return { 'test_desde_el_enunciado.py': ls.join('\n') + '\n' };
  }

  // ───────── Resolver
  function resolver({ enunciado, csvs, tests, carpetaCsv, sinTest, ejemploAuto }) {
    const avisos = [];
    // sin test (o si se pide así): el test mínimo sale del enunciado y del CSV
    if (sinTest || !Object.keys(tests || {}).length) {
      const t = testDesdeEnunciado(enunciado, csvs);
      if (!t) return { archivos: {}, avisos: ['Sin test no pude saber qué clases armar: el enunciado no dice los tipos (como «Tipo 1 = común; tipo 2 = express») ni trae el contrato de las clases.'], resultados: null, comprobacion: { ok: 0, total: 0, fallan: [] }, sinTest: true };
      const r = resolver({ enunciado, csvs, tests: t, carpetaCsv, ejemploAuto: true });
      r.sinTest = true;
      r.avisos = ['Armado sin test: los nombres de las clases y de los métodos salen del enunciado. Si el parcial trae un test, cargalo: manda lo que pide el test.']
        .concat(r.avisos.filter(a => !/^El test no prueba|^El test busca|^El modelo no cumple/.test(a)));
      if (r.resultados) r.resultados.forEach(x => { x.sinTest = false; });
      r.comprobacion = { ok: 0, total: 0, fallan: [] };
      return r;
    }
    const T = TestLee.analizar(tests || {});
    for (const e of T.errores) avisos.push('Del test: ' + e);
    const texto = limpiar(enunciado);
    const tb = bajo(texto);
    const its = items(texto), grupos = listas(its);
    const ors = oraciones(texto);

    // ── las clases que usa el test
    const nombres = Object.keys(T.clases);
    const esColector = n => { const c = T.clases[n]; return T.objetos.some(o => o.clase === n && (o.agregados.length || o.tuvo)) || !!c.agrega || Object.keys(c.metodos).some(m => TestLee.AGREGA.test(m) && !/^(cargar|sumar)$/.test(m) && c.metodos[m].llamadas.some(l => l.args.some(x => x && x.k !== 'num' && x.k !== 'str' && x.k !== 'bool'))); };
    const colectorN = nombres.find(esColector) || null;
    const entidades = nombres.filter(n => n !== colectorN);
    // la base: la del isinstance, la que se importa y no se construye, o la del «Tipo de X»
    let baseN = [...new Set(entidades.flatMap(n => [...T.clases[n].bases]))].find(b => b !== colectorN) || entidades.find(n => !T.clases[n].ctores.length) || null;
    const tipoDe = (texto.match(/^\s*\d+[.)]\s*tipo\s+de\s+([a-záéíóúñ]+)/im) || texto.match(/\btipo\s+de\s+(?!la\b|el\b|los\b|las\b|un\b|una\b|cobro\b)([a-záéíóúñ]+)/i) || [])[1];
    if (!baseN) { const m = texto.match(/\b([A-Z][A-Za-z0-9_]*)\([^)]*\)\s*[—–-]\s*clase\s+base/); if (m && !nombres.includes(m[1])) baseN = m[1]; }
    if (!baseN) {
      const pref = entidades.length > 1 ? palabrasDe(entidades[0]).filter((w, i) => entidades.every(n => palabrasDe(n)[i] === w)) : [];
      baseN = pref.length ? pref.map(capital).join('') : tipoDe ? capital(singular(bajo(tipoDe))) : 'Entidad';
    }
    const componentes = entidades.filter(n => n !== baseN && !T.clases[n].bases.has(baseN) && T.objetos.some(o => o.clase !== n && o.args.some(a => a && a.k === 'obj' && a.clase === n)));
    const subsN = entidades.filter(n => n !== baseN && T.clases[n].ctores.length && !componentes.includes(n));
    const baseConcreta = !!(T.clases[baseN] && T.clases[baseN].ctores.length) && !T.raises.some(r => r.v && r.v.k === 'obj' && r.v.clase === baseN) && subsN.length > 0;
    if (baseConcreta) subsN.unshift(baseN);
    // las palabras de los nombres de las clases (no sirven para elegir un dato: «Número de socio» no es «lo de los socios»)
    const deLasClases = new Set([baseN, ...subsN, ...componentes].flatMap(n => palabrasDe(n)).flatMap(x => [x, singular(x), plural(singular(x))]));
    if (!subsN.length) avisos.push('El test no construye ninguna clase: no sé qué clases armar.');
    const modDe = n => (T.clases[n] && T.clases[n].mod) || null;
    const unArchivo = (() => { const ms = [...new Set(Object.values(T.imports))]; return ms.length === 1 && nombres.length > 1 ? ms[0] : null; })();

    // ── el contrato, si el enunciado lo trae: «Clase(a, b, c)» y lo que dice cada línea
    const contrato = {};
    for (const l of texto.split('\n')) {
      for (const m of l.matchAll(/\b([A-Z][A-Za-z0-9_]*)\(([a-z_][\w]*(?:\s*,\s*[a-z_][\w]*)*)?\)/g)) {
        if (!(m[1] in contrato) && (nombres.includes(m[1]) || m[1] === baseN)) contrato[m[1]] = { params: (m[2] || '').split(',').map(x => x.trim()).filter(Boolean), linea: l };
      }
    }

    // ── el CSV: encabezado, separador y valores de cada columna
    const csvNombres = Object.keys(csvs || {});
    const conTipoCol = n => {
      const h = bajo(String(csvs[n] || '').replace(/^\uFEFF/, '').split(/\r?\n/)[0] || '');
      if (/(?:^|[,;])\s*(?:tipo|categoria|clase|modalidad|rubro)\s*(?:[,;]|$)/.test(h)) return true;
      return new RegExp(n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '`?\\s*(?:\\((?:sin|con)[^)]*\\)\\s*)?(?::\\s*|\\()\\s*(?:tipo|categoria)\\b', 'i').test(texto);
    };
    const csvPrincipal = csvNombres.find(n => texto.includes(n) && conTipoCol(n)) || csvNombres.find(n => texto.includes(n)) || csvNombres[0] || null;
    const csvT = csvPrincipal ? csvs[csvPrincipal].replace(/^﻿/, '').replace(/\r/g, '') : '';
    const lineasCsv = csvT.split('\n').filter(l => l.trim());
    const sep = (lineasCsv[0] || '').includes(';') && !(lineasCsv[0] || '').includes(',') ? ';' : ',';
    const primera = lineasCsv.length ? lineasCsv[0].split(sep).map(x => x.trim()) : [];
    const conEncabezado = primera.length > 1 && primera.every(x => /^[A-Za-z_][\w ]*$/.test(x)) && !primera.every(x => /^(true|false|si|no)$/i.test(x));
    const filas = (conEncabezado ? lineasCsv.slice(1) : lineasCsv).map(l => l.split(sep).map(x => x.trim()));
    const nCols = Math.max(0, ...filas.map(f => f.length));
    const columna = i => filas.map(f => f[i]).filter(x => x != null && x !== '');
    const tipoCol = (vs, etiqueta) => {
      const e = bajo(etiqueta || '');
      if (/\b1\b[^.;]*\bsi\b[^.;]*\b0\b|true|false|booleano/.test(e) && !/cantidad|importe/.test(e)) return 'bool';
      if (vs.length && vs.every(v => /^(true|false|si|sí|no|s|n)$/i.test(v)) && vs.some(v => /^(true|si|sí|s)$/i.test(v))) return 'bool';
      if (/float|decimal|importe|monto|precio|facturaci/.test(e) && vs.every(v => /^-?\d+(\.\d+)?$/.test(v))) return 'float';
      if (vs.length && vs.every(v => /^-?\d+$/.test(v))) return 'int';
      if (vs.length && vs.every(v => /^-?\d+(\.\d+)?$/.test(v))) return 'float';
      return 'str';
    };

    const infoCsv = {};
    for (const n of csvNombres) {
      const t = csvs[n].replace(/^\uFEFF/, '').replace(/\r/g, ''), ls = t.split('\n').filter(l => l.trim());
      const sp = (ls[0] || '').includes(';') && !(ls[0] || '').includes(',') ? ';' : ',';
      const pr = ls.length ? ls[0].split(sp).map(x => x.trim()) : [];
      const enc = pr.length > 1 && pr.every(x => /^[A-Za-z_][\w ]*$/.test(x)) && !pr.every(x => /^(true|false|si|no)$/i.test(x));
      infoCsv[n] = { n, sep: sp, primera: pr, conEncabezado: enc, filas: (enc ? ls.slice(1) : ls).map(l => l.split(sp).map(x => x.trim())), texto: t };
    }
    // un CSV sin títulos cuyas columnas dice el enunciado: «perros.csv (nombre, dueño, peso, raza)», «gatos.csv: nombre, dueño, peso»
    for (const x of Object.values(infoCsv)) {
      if (x.conEncabezado) continue;
      const nx = x.n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      // («nacionales.csv» no es el final de «internacionales.csv»)
      const m = texto.match(new RegExp('(?<![A-Za-z0-9_])' + nx + '`?\\s*(?:\\((?:sin|con)\\s+(?:l[ií]nea\\s+de\\s+)?t[ií]tulos\\)\\s*)?(?::\\s*([^.\\n]+)|\\(([^)]+)\\))'));
      // (lo que va entre paréntesis adentro de la lista es una aclaración: «tipo (C cabotaje, I internacional)»)
      const cols = m ? (m[1] || m[2]).replace(/\([^)]*\)/g, ' ').split(/\s*[,;]\s*|\s+y\s+/).map(c => snake(bajo(c.trim()).replace(/^(?:el|la|los|las)\s+/, ''))).filter(Boolean) : null;
      if (cols && cols.length === Math.max(0, ...x.filas.map(f => f.length)) && cols.every(c => /^[a-z][a-z0-9_]*$/.test(c))) { x.primera = cols; x.descripta = true; }
    }
    // ── la estructura del CSV que describe el enunciado (o su encabezado)
    let estructura = null;
    const conCodigos = x => /^(tipo|categoria|clase|modalidad|rubro)\b/.test(bajo(x)) || /\b\d+\s*(?:=|:|para)\s*(?:los\s+|las\s+|el\s+|la\s+)?[a-z]{3,}/.test(bajo(x));
    const gEst = grupos.find(g => g.length >= 3 && g.some(x => conCodigos(x.texto)) && g.length >= nCols - 1);
    if (gEst) estructura = gEst.map(x => x.texto);
    else {
      const f = texto.match(/formato\s*:\s*([a-z_][\w]*(?:\s*,\s*[a-z_][\w]*){2,})/i);
      if (f) estructura = f[1].split(/\s*,\s*/);
      else if (conEncabezado) estructura = primera.slice();
    }
    if (!estructura && csvPrincipal && infoCsv[csvPrincipal] && infoCsv[csvPrincipal].descripta) estructura = infoCsv[csvPrincipal].primera.slice();
    if (!estructura) { estructura = []; avisos.push('No encontré en el enunciado cómo es cada línea del CSV.'); }
    const iTipo = Math.max(0, estructura.findIndex(conCodigos));
    // «1 para casas y 2 para departamentos», «Tipo 1=urbano; 2=interurbano», «1 para hiper, 2 para super y 3 para mini»
    const etiquetasTipo = {};
    const fuenteTipo = (estructura[iTipo] || '') + ' ' + texto;
    // («tipo 1: reparación estándar», «tipo 2: reparación urgente»: la palabra que distingue es la que sigue a la de la base)
    const deLaBaseW = w => !!baseN && palabrasDe(baseN).some(b => mismaPal(b, bajo(w)) || bajo(w) === b);
    for (const m of fuenteTipo.matchAll(/(\d+)\s*(?:=|:|para|->|→)\s*(?:los\s+|las\s+|el\s+|la\s+|un\s+|una\s+)?[“"«]?([A-Za-záéíóúñ]+)(?:[ \t]+(?:de\s+|del\s+)?([A-Za-záéíóúñ]{3,}))?/g)) if (!(m[1] in etiquetasTipo) && !/^(el|la|cada|que|los|las|si)$/i.test(m[2])) etiquetasTipo[m[1]] = bajo(deLaBaseW(m[2]) && m[3] ? m[3] : m[2]);
    { const ks = Object.keys(etiquetasTipo); if (ks.length >= 2 && ks.every(k => etiquetasTipo[k] === etiquetasTipo[ks[0]])) for (const m of fuenteTipo.matchAll(/(\d+)\s*(?:=|:|para|->|→)\s*(?:los\s+|las\s+|el\s+|la\s+|un\s+|una\s+)?[“"«]?[A-Za-záéíóúñ]+[ \t]+(?:de\s+|del\s+)?([A-Za-záéíóúñ]{3,})/g)) if (ks.includes(m[1]) && etiquetasTipo[m[1]] === etiquetasTipo[ks[0]] && bajo(m[2]) !== etiquetasTipo[ks[0]]) etiquetasTipo[m[1]] = bajo(m[2]); }
    for (const p of fuenteTipo.matchAll(/\btipo\s*\(([^)]*)\)/gi)) for (const m of p[1].matchAll(/(?:^|,\s*|\s+(?:y|o)\s+)(\d+|[A-Z]{1,2})\s*[=:]?\s+([A-Za-záéíóúñ]{2,}(?:\s+y\s+[a-záéíóúñ]{3,}|\s+[a-záéíóúñ]{3,})?)/g)) if (!(m[1] in etiquetasTipo) && (/^\d/.test(m[1]) || columna(iTipo).includes(m[1]))) etiquetasTipo[m[1]] = bajo(m[2]);
    // códigos con letras o palabras: «S para simple, D para doble y U para suite», o la columna ya dice «general», «3d», «vip»
    const valsTipo = [...new Set(columna(iTipo))];
    if (Object.keys(etiquetasTipo).length < 2 && valsTipo.length >= 2 && valsTipo.length <= 8 && valsTipo.some(v => !/^\d+$/.test(v))) {
      const dice = valsTipo.filter(v => new RegExp('(?:^|[^A-Za-z0-9])' + v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*(?:=|:|para|->|→|\\()\\s*[“"«]?[A-Za-záéíóúñ]').test(fuenteTipo)).length;
      if (conCodigos(estructura[iTipo] || '') && (dice >= 2 || /^(tipo|categoria|clase|modalidad|rubro)\b/.test(bajo(estructura[iTipo] || '')))) for (const v of valsTipo) {
        const m = fuenteTipo.match(new RegExp('(?:^|[^A-Za-z0-9])' + v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*(?:=|:|para|->|→|\\()\\s*(?:los\\s+|las\\s+|el\\s+|la\\s+|un\\s+|una\\s+)?[“"«]?([A-Za-záéíóúñ]+)'));
        etiquetasTipo[v] = bajo(m ? m[1] : v);
      }
    }
    // qué subclase es cada tipo
    const tipoDeSub = {};
    for (const [k, et] of Object.entries(etiquetasTipo)) {
      const ews = et.split(/\s+/).filter(w => w && !VACIAS.has(w));
      const cand = subsN.filter(n => palabrasDe(n).some(w => w === et || singular(et) === w || et.startsWith(w) && w.length >= 4 || w.startsWith(singular(et)) && singular(et).length >= 4)
        || ews.length >= 1 && et.includes(' ') && ews.every(e => palabrasDe(n).some(w => mismaPal(w, e))));
      const exacto = cand.find(n => palabrasDe(n).includes(et) || palabrasDe(n).includes(singular(et)));
      const n = exacto || cand[0];
      if (n && !Object.values(tipoDeSub).includes(n)) tipoDeSub[k] = n;
    }
    const valorTipoDe = n => Object.keys(tipoDeSub).find(k => tipoDeSub[k] === n);
    const colTipo = iTipo > 0 && columna(iTipo).every(v => v in tipoDeSub) ? iTipo : 0;
    const etiquetaDe = n => { const k = valorTipoDe(n); return k ? etiquetasTipo[k] : bajo(palabrasDe(n).slice(-1)[0]); };

    const mismoValor = (x, y) => x && y && (x === y || (x.k !== 'obj' && y.k !== 'obj' && x.k === y.k && x.v === y.v));
    function nombresDelTest(n) {
      const votos = [];
      for (const a of T.asserts) {
        const sa = a.a;
        if (!(sa.k === 'sym' && sa.op === 'attr' && sa.obj && sa.obj.k === 'obj' && sa.obj.clase === n) || !['==', 'is'].includes(a.op)) continue;
        const b = a.b.k === 'approx' ? a.b.v : a.b;
        let pos = sa.obj.args.map((x, i) => mismoValor(x, b) ? i : -1).filter(i => i >= 0);
        // 4.0 y 4 valen lo mismo, pero si el test escribe uno con decimales y el otro no, son datos distintos
        if (pos.length > 1 && b.k === 'num') { const p2 = pos.filter(i => !!sa.obj.args[i].real === !!b.real); if (p2.length === 1) pos = p2; }
        if (pos.length === 1) { const v = votos[pos[0]] || (votos[pos[0]] = {}); v[sa.n] = (v[sa.n] || 0) + 1; }
      }
      return Array.from(votos, v => v ? Object.entries(v).sort((x, y) => y[1] - x[1])[0][0] : null);
    }
    // el valor por defecto de un parámetro que a veces no se pasa: el que espera el test («.habitual is False») o el vacío del tipo
    function porDefecto(n, j, nombre, tipo) {
      const sin = T.objetos.filter(o => o.clase === n && o.args.length <= j);
      if (!sin.length) return undefined;
      for (const a of T.asserts) if (a.a.k === 'sym' && a.a.op === 'attr' && a.a.n === nombre && sin.includes(a.a.obj) && ['==', 'is'].includes(a.op)) return a.b;
      return tipo === 'bool' ? { k: 'bool', v: false } : tipo === 'str' ? { k: 'str', v: '' } : tipo === 'obj' ? { k: 'none' } : { k: 'num', v: 0 };
    }
    // cada clase con su CSV, si hay uno por clase: por el nombre del archivo y por las columnas
    const csvDe = {};
    const variosCsv = Object.values(infoCsv).filter(x => x.conEncabezado || x.descripta).length > 1 && (!estructura.some(x => /^tipo\b/i.test(x)) || componentes.length > 0);
    // las subclases salen todas del CSV con la columna del tipo (cada una, de sus renglones)
    const delTipo = variosCsv && csvPrincipal && Object.keys(tipoDeSub).length >= 2 && subsN.every(n => Object.values(tipoDeSub).includes(n));
    if (delTipo) for (const n of subsN) csvDe[n] = csvPrincipal;
    if (variosCsv) {
      const clasesCsv = delTipo ? componentes.slice() : subsN.concat(componentes);
      const puntos = (n, info) => {
        const fw = bajo(info.n.replace(/\.csv$/i, '')).split(/[^a-z0-9]+/).filter(Boolean), cw = palabrasDe(n);
        let p = cw.filter(w => fw.some(x => mismaPal(x, w))).length * 3 - fw.filter(w => !cw.some(x => mismaPal(x, w))).length;
        const nt = nombresDelTest(n).filter(Boolean).map(x => palabrasDe(x).filter(w => !VACIAS.has(w)));
        const hw = info.primera.map(h => bajo(h).split(/[^a-z0-9]+/));
        p += nt.filter(ws => hw.some(h => ws.every(w => h.includes(w)))).length;
        return p;
      };
      const libres = Object.values(infoCsv).filter(x => (x.conEncabezado || x.descripta) && !(delTipo && x.n === csvPrincipal));
      for (const n of clasesCsv.slice().sort((a, b) => Math.max(...libres.map(i => puntos(b, i))) - Math.max(...libres.map(i => puntos(a, i))))) {
        const mejor = libres.map(i => [i, puntos(n, i)]).sort((a, b) => b[1] - a[1])[0];
        if (mejor && mejor[1] > 0) { csvDe[n] = mejor[0].n; libres.splice(libres.indexOf(mejor[0]), 1); }
      }
    }
    // ── los campos de cada clase: cuántos (el test), cómo se llaman (contrato, encabezado o enunciado) y de qué tipo
    const muestra = n => (T.clases[n] && T.clases[n].ctores[0]) ? T.clases[n].ctores[0].args : [];
    const aridad = n => { const cs = T.clases[n] ? T.clases[n].ctores : []; return cs.length ? Math.max(...cs.map(c => c.args.length + Object.keys(c.kws).length)) : 0; };
    // columnas del CSV para cada subclase: las comunes y las propias («Si es una casa, …; si es un departamento, …»)
    const colsDe = {};   // sub → [{ i (columna del CSV), etiqueta }]
    for (const n of subsN.concat(componentes)) colsDe[n] = csvDe[n] ? infoCsv[csvDe[n]].primera.map((h, i) => ({ i, etiqueta: h, csv: csvDe[n] })).filter(x => !(delTipo && subsN.includes(n) && x.i === colTipo)) : [];
    if (!variosCsv) estructura.forEach((e, i) => {
      if (i === iTipo) return;
      const partes = e.split(/;\s*(?=si\s)/i);
      if (/^si\s+es\b/i.test(e) || partes.length > 1) {
        for (const p of partes) {
          const m = p.match(/^si\s+es\s+(?:un|una)?\s*([a-záéíóúñ ]+?),\s*(.*)$/i);
          if (!m) continue;
          const quien = bajo(m[1]).trim();
          const n = subsN.find(x => { const et = etiquetaDe(x); return quien.includes(singular(et)) || palabrasDe(x).some(w => w.length >= 4 && quien.includes(singular(w))); });
          if (n && !/^\s*(?:0|-|vaci[oa]|nada|no\s+(?:se\s+usa|aplica|corresponde|tiene))\s*\.?$/.test(bajo(m[2]))) colsDe[n].push({ i, etiqueta: m[2] });
        }
      } else for (const n of subsN) colsDe[n].push({ i, etiqueta: e });
    });
    // un nombre de campo a partir de cómo lo describe el enunciado
    const nombreDeEtiqueta = e => {
      if (/^[a-z_][\w]*$/.test(e)) return e;
      let x = bajo(e).split(/:|\(|\bsi\b(?!\s+es\b)|,|\buna?\s+numero\b|\bnumero\s+de\s+tipo\b/)[0].trim();
      x = x.replace(/^(la|el|los|las|un|una)\s+/, '');
      const pre = (x.match(/^(nombre|numero|codigo)\s+(?:de|del|de\s+la)\s+([a-z]+)$/) || []);
      if (pre[1] && [baseN, ...entidades].some(n => palabrasDe(n).some(w => mismaPal(w, pre[2])))) return pre[1];
      x = x.replace(/\b(cantidad\s+de|nombre\s+del?|importe\s+(?:de\s+)?(?:los|las|el|la)?|total\s+(?:de\s+)?|numero\s+(?:de\s+)?)\s*/g, '').replace(/\b(que|cobro|cobró|abono|pagado)\b.*$/, '').trim();
      const ws = x.split(/\s+/).filter(w => w && !VACIAS.has(w));
      const n0 = snake(ws.slice(0, 2).join(' '));
      return /^[a-z]/.test(n0) ? n0 : 'dato';
    };
    for (const o of ors) {
      const m = bajo(o).match(/^(?:el|la)\s+([a-z_]+)\s+es\s+(.+?)\.?$/);
      const i = m ? estructura.findIndex(e => bajo(e) === m[1] || snake(bajo(e)) === m[1]) : -1;
      if (i < 0) continue;
      for (const p of m[2].split(/,\s*|\s+y\s+(?=(?:el|la|los|las|un|una)\s)/)) {
        const q = p.match(/^(.+?)\s+si\s+(?:es|son)\s+(?:un|una|el|la|los|las)?\s*([a-z ]+)$/);
        const n = q && subsN.find(x => { const et = etiquetaDe(x); return q[2].includes(singular(et)) || palabrasDe(x).some(w => w.length >= 4 && q[2].includes(singular(w))); });
        const c = n && colsDe[n].find(x => x.i === i);
        if (c) { c.etiqueta = q[1]; c.porSub = true; }
      }
    }
    // el nombre de un dato sin su unidad («la duración en segundos» → duracion)
    const sinUnidad = e => String(e).replace(/\s+en\s+(?:segundos|minutos|horas|dias|kg|kilos|gramos|litros|metros|km|kilometros|mb|gb|kb|pesos)\b.*$/i, '');
    const campos = {};   // clase → [{ n, tipo, col }]
    for (const n of subsN.concat(componentes)) {
      const k = aridad(n), cols = colsDe[n];
      let ns = contrato[n] ? contrato[n].params.slice() : null;
      const delTest = nombresDelTest(n);
      if (!ns && cols.length === k && cols.every(c => c.csv)) ns = cols.map(c => c.etiqueta);
      if (!ns && conEncabezado && cols.length === k) ns = cols.map(c => c.porSub ? nombreDeEtiqueta(sinUnidad(c.etiqueta)) : primera[c.i]);
      if (!ns) ns = cols.map(c => nombreDeEtiqueta(c.etiqueta));
      if (ns.length !== k) { if (ns.length > k) ns = ns.slice(0, k); else while (ns.length < k) ns.push('dato' + (ns.length + 1)); }
      if (!contrato[n]) delTest.forEach((x, j) => { if (x && j < k) ns[j] = x; });
      // si un nombre quedó repetido, el que no vino del test se renombra
      ns = ns.map((x, j) => ns.indexOf(x) !== j && !delTest[j] ? x + '_' + (j + 1) : x);
      // qué columna del CSV es cada parámetro: por nombre; si no, en orden; y se mira que los valores del test se parezcan
      const asign = ns.map(() => null), libres = cols.slice();
      ns.forEach((p, j) => {
        const pw = palabrasDe(p);
        const pw2 = pw.filter(w => !VACIAS.has(w));
        const c = libres.find(c => { const ew = bajo(c.etiqueta).split(/[^a-z0-9]+/); return pw2.every(w => ew.some(x => x === w || mismaPal(x, w) || (SINONIMOS[x] || []).includes(w))); }) || libres.find(c => conEncabezado && primera[c.i] === p);
        if (c) { asign[j] = c; libres.splice(libres.indexOf(c), 1); }
      });
      const args = muestra(n);
      // un objeto que se pasa adentro (el paciente de la atención) no es una columna
      ns.forEach((p, j) => { if (!asign[j] && libres.length && !(args[j] && args[j].k === 'obj')) asign[j] = libres.shift(); });
      campos[n] = ns.map((p, j) => {
        const cod = Object.keys(tipoDeSub).find(k => tipoDeSub[k] === n);
        const c = asign[j], vs = c ? (c.csv ? infoCsv[c.csv].filas.map(f => f[c.i]).filter(x => x != null && x !== '') : cod != null ? filas.filter(f => (f[colTipo] || '').trim() === cod).map(f => f[c.i]).filter(x => x != null && x !== '') : columna(c.i)) : [];
        if (args[j] && args[j].k === 'obj') { const p2 = delTest[j] || contrato[n] ? p : snake(args[j].clase); return { n: p2, tipo: 'obj', clase: args[j].clase, col: null, etiqueta: p2, defecto: porDefecto(n, j, p2, 'obj') }; }
        let tipo = c ? tipoCol(vs, c.etiqueta) : 'str';
        const a = args[j];
        if (a && a.k === 'bool') tipo = 'bool';
        else if (a && a.k === 'str' && tipo !== 'str') tipo = 'str';
        if (tipo === 'int' && /float|importe|monto|precio|facturaci|\$/.test(bajo(c ? c.etiqueta : ''))) tipo = 'float';
        if (a && a.k === 'num' && a.real && tipo === 'int') tipo = 'float';
        return { n: p, tipo, col: c ? c.i : null, csv: c ? c.csv : null, etiqueta: c ? c.etiqueta : p, defecto: porDefecto(n, j, p, tipo) };
      });
    }
    // la base se queda con los campos que comparten todas las subclases (en el mismo lugar y con el mismo nombre)
    const comunes = [];
    if (subsN.length) {
      const c0 = campos[subsN[0]];
      for (let j = 0; j < c0.length; j++) if (subsN.every(n => campos[n][j] && campos[n][j].n === c0[j].n)) comunes.push(c0[j]); else break;
    }
    if (contrato[baseN]) { const k = contrato[baseN].params.length; comunes.splice(k); }
    else if (T.clases[baseN] && T.clases[baseN].ctores.length) { const k = Math.max(...T.clases[baseN].ctores.map(c => c.args.length)); if (k < comunes.length) comunes.splice(k); }
    campos[baseN] = comunes;
    const propios = n => campos[n].slice(comunes.length);
    const todosCampos = n => campos[n] || [];

    // ── los valores posibles de un dato («el síntoma que prevalece (1: “corazon”, 2: “pulmon”, 3: “otras”)») y lo que no
    // puede valer («el cupón de descuento debe ser 0 o positivo»): de quién es el dato, por el nombre
    const clasesConDatos = [baseN, ...componentes, ...subsN];
    function duenio(frase, soloTipo) {
      let mejor = null;
      for (const n of clasesConDatos) {
        const c = campoDe(frase, n, soloTipo);
        if (!c) continue;
        const p = puntosCampo(frase, c);
        if (!mejor || p > mejor.p) mejor = { n: comunes.includes(c) ? baseN : n, c, p };
      }
      return mejor && mejor.p >= 2 ? mejor : null;
    }
    const etiquetas = {};      // clase → { campo: { '1': 'corazon', … } }
    const validaciones = {};   // clase → [{ campo, valores | minimo, exc }]
    const raisesDe = n => T.raises.filter(r => r.v && r.v.k === 'obj' && (r.v.clase === n || (n === baseN && subsN.includes(r.v.clase))));
    for (const m of texto.matchAll(/\(([^()]*?\d+\s*[:=]\s*[“"«][^()]*?)\)/g)) {
      const vals = {};
      for (const x of m[1].matchAll(/(\d+)\s*[:=]\s*[“"«]([^”"»]+)[”"»]/g)) vals[x[1]] = x[2].trim();
      if (Object.keys(vals).length < 2) continue;
      const antes = texto.slice(Math.max(0, m.index - 150), m.index).split(/[.;:]\s|\n/).pop();
      const d = duenio(antes, ['int']);
      if (!d) continue;
      (etiquetas[d.n] || (etiquetas[d.n] = {}))[d.c.n] = vals;
      d.c.etiquetas = vals;
      if (d.n === baseN) for (const sb of subsN) for (const c of campos[sb]) if (c.n === d.c.n) c.etiquetas = vals;
      // si el test espera un error con un valor que no es de la lista, el constructor lo rechaza
      const j = (campos[d.n] || []).indexOf(d.c);
      const malos = raisesDe(d.n).filter(r => { const a = r.v.args[j]; return a && !(a.k === 'num' && String(a.v) in vals); });
      if (malos.length) (validaciones[d.n] || (validaciones[d.n] = [])).push({ campo: d.c.n, valores: Object.keys(vals).map(Number), exc: malos[0].exc || 'ValueError' });
    }
    for (const o of ors) {
      const b = bajo(o), exc = (o.match(/\b(ValueError|TypeError|Exception|[A-Z][A-Za-z]*Error)\b/) || [])[1] || 'ValueError';
      const m = b.match(/\b(?:el|la|los|las)\s+([a-z ]+?)\s+(?:debe|deben)\s+ser\s+(?:0|cero)\s+o\s+positiv|\b(?:el|la|los|las)\s+([a-z ]+?)\s+no\s+(?:puede|pueden)\s+ser\s+negativ/);
      // «El precio de lista tiene que ser mayor a cero», «la cantidad debe ser positiva»: estrictamente
      const e = !m && b.match(/\b(?:el|la|los|las)\s+([a-z ]+?)\s+(?:debe|deben|tiene\s+que|tienen\s+que|ha\s+de)\s+ser\s+(?:mayor\s+(?:a|que)\s+(?:0|cero)|positiv[oa]s?)\b/);
      const v = !m && !e && b.match(/\b(?:el|la|los|las)\s+([a-z ]+?)\s+no\s+(?:puede|pueden|debe|deben)\s+(?:estar|ser)\s+vaci[oa]s?\b/);
      const fr = m ? m[1] || m[2] : e ? e[1] : v ? v[1] : null;
      if (!fr) continue;
      const d = duenio(fr, v ? ['str'] : ['int', 'float']);
      if (d && !(validaciones[d.n] || []).some(x => x.campo === d.c.n)) (validaciones[d.n] || (validaciones[d.n] = [])).push(v ? { campo: d.c.n, vacio: true, exc } : { campo: d.c.n, minimo: 0, estricto: !!e, exc });
    }

    // ── los métodos de las entidades y sus reglas
    const metodosEnt = {};   // clase → { nombre: [candidatos IR] }
    const metodosTest = n => Object.keys((T.clases[n] || { metodos: {} }).metodos);
    const colMet = colectorN ? Object.keys(T.clases[colectorN].metodos) : [];
    const nombresMet = [...new Set(subsN.flatMap(metodosTest).concat([...(T.metodosSueltos || [])].filter(m => !colMet.includes(m))))];
    // las oraciones que hablan de cada subclase (y el contrato de esa clase)
    const formasDe = n => { const et = etiquetaDe(n); const fs = new Set([et, singular(et), plural(singular(et))]); for (const w of palabrasDe(n)) if (w.length >= 4 && w !== bajo(baseN)) { fs.add(w); fs.add(plural(w)); } return [...fs].filter(Boolean); };
    const hablaDe = (o, n) => formasDe(n).some(f => new RegExp('(^|[^a-z])' + f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![a-z])').test(bajo(o)) || new RegExp('(^|[^a-z])' + f + '[a-z]*', '').test(bajo(o)) && f.length >= 4 && new RegExp('(^|[^a-z])' + f).test(bajo(o)));
    let deOtraCosa = null;
    const distintivas = n => {
      if (!deOtraCosa) deOtraCosa = new Set(nombresMet.concat(...[baseN, ...subsN].map(x => (campos[x] || []).map(c => c.n))).flatMap(palabrasDe).filter(w => !VACIAS.has(w)));
      const fs = formasDe(n).filter(fm => fm.split(' ').some(w => !VACIAS.has(w) && !deOtraCosa.has(w)));
      return fs.length ? fs : formasDe(n);
    };
    const hablaDeDist = (o, n) => distintivas(n).some(f => new RegExp('(^|[^a-z])' + f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(s|es)?(?![a-z])').test(bajo(o)));
    const fraseDe = n => {
      const out = [];
      // (una descripción de columna, «Categoría: 1 para libre y 2 para full»; un nombre de columna suelto, «electrodomestico», no)
      const delCsv = o => estructura.some(e => e.length > 12 && /\s/.test(e.trim()) && (bajo(o).includes(bajo(e).slice(0, 40)) || bajo(e).includes(bajo(o).slice(0, 30)))) || /\bsi\s+es\s+(?:un|una|de)\b|\bun\s+(?:numero\s+)?\d+\s+si\b|\bnumero\s+de\s+tipo\b|\b1\s+si\b.*\b0\s+si\b/.test(bajo(o));
      for (const o of ors) {
        if (delCsv(o)) continue;
        // una oración puede hablar de varias subclases: se parte en cláusulas («…; en los de modalidad Mini se resta…»)
        const cls = o.split(/;\s*|\.\s+(?=[A-ZÁÉÍÓÚ])/);
        for (const c of cls) {
          const suj = (bajo(c).match(/^(?:[-*•●]\s*)?(.{3,60}?)\s+(?:es|son|cuesta|cuestan|vale|valen|paga|pagan|cobra|cobran|abona|abonan|se\s+calcula)\b/) || [])[1];
          const d0 = suj ? subsN.filter(x => hablaDe(suj, x)) : [], d1 = d0.filter(x => hablaDeDist(suj, x));
          const dueños = d1.length ? d1 : d0;
          if (dueños.length === 1) { if (dueños[0] === n) out.push(c); continue; }
          // «Alquiler premium: el mismo importe que el estándar…» empieza nombrando a esta subclase: es suya aunque nombre a otra
          const cabeza = c.includes(':') ? c.split(':')[0] : null;
          if (cabeza && hablaDe(cabeza, n) && !subsN.some(x => x !== n && hablaDe(cabeza, x) && etiquetaDe(x).length > etiquetaDe(n).length)) { out.push(c); continue; }
          if (cabeza && cabeza.length < 40 && !hablaDe(cabeza, n) && subsN.some(x => x !== n && hablaDe(cabeza, x))) continue;
          if (hablaDe(c, n) && !subsN.some(x => x !== n && hablaDe(c, x) && !formasDe(n).some(f => formasDe(x).includes(f)) && etiquetaDe(x).length > etiquetaDe(n).length && bajo(c).includes(etiquetaDe(x)))) out.push(c);
        }
      }
      // un párrafo que arranca nombrando a una sola subclase (y no es una lista) habla de ella entero
      const estricto = (o, x) => formasDe(x).some(f => new RegExp('(^|[^a-z])' + f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(s|es)?(?![a-z])').test(bajo(o)));
      for (const par of texto.split(/\n\s*\n/)) {
        if ((par.match(/^\s*(?:[-*•●]|\d+[.)])\s/gm) || []).length > 1) continue;
        const os2 = oraciones(par);
        if (os2.length < 2 || delCsv(os2[0]) || !estricto(os2[0], n) || subsN.some(x => x !== n && os2.some(o => estricto(o, x)))) continue;
        for (const o of os2.slice(1)) if (!out.includes(o) && !delCsv(o)) out.push(o);
      }
      // en una viñeta, las oraciones que siguen a la que nombra la subclase también son suyas, si no nombran otra
      // («- Suite: el importe es …, con un recargo del 25%. Si la estadía es de 7 noches o más, se hace un descuento…»)
      for (const bl0 of texto.split(/\n(?=[ \t]*[-*•●][ \t])/)) {
        const os3 = oraciones(bl0.split(/\n\s*\n/)[0]);
        if (os3.length < 2 || !out.some(c => os3[0].includes(c) || c.includes(os3[0]))) continue;
        for (const o of os3.slice(1)) if (!out.includes(o) && !delCsv(o) && !subsN.some(x => x !== n && hablaDe(o, x))) out.push(o);
      }
      if (contrato[n]) out.push(contrato[n].linea.replace(/^.*?\)\s*[—–-]\s*/, ''));
      return out;
    };
    // a qué campo se refiere una palabra o frase del enunciado
    function puntosCampo(frase, c) {
      const fw = bajo(frase).split(/[^a-z0-9]+/).filter(w => w && !VACIAS.has(w));
      const cw = palabrasDe(c.n).concat(bajo(c.etiqueta || '').split(/[^a-z0-9]+/).filter(w => w.length > 3 && !VACIAS.has(w) && !deLasClases.has(w) && !palabrasDe(c.n).includes(w)));
      let p = 0;
      for (const w of fw) for (const x of cw) { if (x === w || mismaPal(x, w)) p += 2; else if ((SINONIMOS[w] || []).includes(x) || (SINONIMOS[x] || []).includes(w)) p += 1; else if (w.length >= 5 && x.length >= 5 && (x.startsWith(w.slice(0, 5)) || w.startsWith(x.slice(0, 5)))) p += 1; }
      return p;
    }
    function campoDe(frase, n, soloTipo) {
      const cs = todosCampos(n).filter(c => !soloTipo || soloTipo.includes(c.tipo));
      let mejor = null, pm = 0;
      for (const c of cs) { const p = puntosCampo(frase, c); if (p > pm) { pm = p; mejor = c; } }
      return mejor;
    }
    // ── IR: { t:'campo'|'num'|'bin'|'met'|'si'|'cmp'|'no'|'super'|'cadena' }
    const C = (n) => ({ t: 'campo', n }), N = v => ({ t: 'num', v }), B = (op, a, b) => ({ t: 'bin', op, a, b });
    const MET = n => ({ t: 'met', n }), SI = (c, a, b) => ({ t: 'si', c, a, b }), CMP = (op, a, b) => ({ t: 'cmp', op, a, b });
    // el dato que nombra una frase de una fórmula: «peso de cada caja» → peso_por_caja, «cantidad de cajas» → cantidad
    // (la primera palabra pesa más: «cantidad de cajas» es la cantidad, no el peso por caja)
    // (la palabra del método que se calcula no decide: en «el peso de un packing es … + peso de la estructura», el dato es
    // la estructura, no el peso)
    function campoFormula(txt, sub, metodo) {
      const ws = bajo(txt).split(/[^a-z0-9_]+/).filter(w => w && !VACIAS.has(w) && !/^(su|sus|cada|total|valor|dato)$/.test(w));
      const mw = palabrasDe(metodo || ''), otras = ws.filter(w => !mw.some(x => x === w || mismaPal(x, w)));
      let mejor = null, pm = 0;
      for (const c of todosCampos(sub).filter(c => c.tipo === 'int' || c.tipo === 'float')) {
        let p = puntosCampo(ws.join(' '), c) + 2 * puntosCampo(otras.join(' '), c);
        p -= palabrasDe(c.n).filter(x => !VACIAS.has(x) && !ws.some(w => w === x || mismaPal(w, x))).length;
        const c0 = palabrasDe(c.n)[0];
        if (ws[0] && otras[0] === ws[0] && (ws[0] === c0 || mismaPal(ws[0], c0))) p += 2;
        if (p > pm) { pm = p; mejor = c; }
      }
      return pm >= 2 ? mejor : null;
    }
    // «(peso de cada caja × cantidad de cajas) + peso de la estructura», «su capacidad en litros por la densidad»,
    // «el precio dividido la cantidad»: la cuenta con sus paréntesis y el orden de las operaciones
    function expresion(txt, sub, metodo) {
      let t = ' ' + bajo(txt).replace(/\s+/g, ' ') + ' ';
      // los datos que llevan «por» en el nombre («peso por caja») se protegen antes de partir
      const guard = [];
      for (const c of todosCampos(sub)) {
        const ws = palabrasDe(c.n), frs = [ws.join(' ')].concat(ws.length === 2 ? [`${ws[0]} por ${ws[1]}`, `${ws[0]} por cada ${ws[1]}`] : []);
        for (const fr of frs) if (/\bpor\b/.test(fr) && t.includes(' ' + fr)) { t = t.split(fr).join(` §${guard.length}§ `); guard.push(c); }
      }
      // un paréntesis sin cuentas adentro es una aclaración («(o sea, cuántos kg pesa un litro)»)
      t = t.replace(/\(([^()]*)\)/g, (x, d) => /[×*+\/]|\bx\b|\bpor\b|\bmas\b|\bmenos\b|dividid/.test(d) ? ` ( ${d} ) ` : ' ');
      const toks = [];
      const re = /\(|\)|×|\*|\+|\/|\s-\s|\bmultiplicad[oa]s?\s+por\b|\bdividid[oa]s?\s+(?:por|en|entre)\b|\bdividid[oa]s?\b|\bsobre\b|\bpor\b|\bx\b|\bmas\b|\bmenos\b|\bsumad[oa]s?\s+a\b|\brestad[oa]s?\s+a\b/g;
      let k = 0, m;
      const resto = x => { if (x.trim()) toks.push({ txt: x.trim() }); };
      while ((m = re.exec(t))) {
        resto(t.slice(k, m.index)); k = m.index + m[0].length;
        const o = m[0].trim();
        toks.push({ op: o === '(' || o === ')' ? o : /^(×|\*|x|por|multiplic)/.test(o) ? '*' : /^(\/|dividid|sobre)/.test(o) ? '/' : /^(\+|mas|sumad)/.test(o) ? '+' : '-' });
      }
      resto(t.slice(k));
      if (!toks.some(x => x.op && x.op !== '(' && x.op !== ')')) return null;
      let i = 0;
      const operando = x0 => {
        const g = x0.match(/§(\d+)§/); if (g) return C(guard[+g[1]].n);
        const x = x0.replace(/^(?:el|la|los|las|un|una)\s+/, '');
        // «el 1% del valor del vehículo»: un porcentaje de un dato
        const pd = x.match(new RegExp('^' + NUMRE + '\\s*%\\s+(?:del?|sobre)\\s+(.+)$'));
        if (pd) { const c = campoFormula(pd[2], sub, metodo); if (c) return B('*', N(num(pd[1]) / 100), C(c.n)); }
        const nm = x.match(new RegExp('^' + NUMRE + '\\s*(%)?')); if (nm) return N(nm[2] ? num(nm[1]) / 100 : num(nm[1]));
        const xw = x.split(/\s+/), cf = campoFormula(x, sub, metodo);
        const mt = nombresMet.find(mm => mm !== metodo && !/^(es|esta|tiene|puede)_/.test(mm) && palabrasDe(mm).filter(w => !VACIAS.has(w)).every(w => xw.some(y => mismaPal(y, w)))
          && (palabrasDe(mm).filter(w => !VACIAS.has(w)).length >= 2 || !cf));
        if (mt) return MET(mt);
        const c = cf; if (c) return C(c.n);
        // «una cuota fija de $8.000», «un cargo de $500»: un monto
        const mm = x.match(/(?:^|\s)(\$\s*\d+(?:[.,_]\d{3})*(?:[.,]\d+)?)/);
        return mm ? N(num(mm[1])) : null;
      };
      const factor = () => {
        const x = toks[i];
        if (!x) return null;
        if (x.op === '(') { i++; const e = suma(); if (!toks[i] || toks[i].op !== ')') return null; i++; return e; }
        if (x.op) return null;
        i++; return operando(x.txt);
      };
      const producto = () => { let e = factor(); while (e && toks[i] && (toks[i].op === '*' || toks[i].op === '/')) { const op = toks[i++].op, j = i, b = factor(); e = b ? B(op, e, b) : op === '*' && e.t === 'num' && i === j + 1 && toks[j] && toks[j].txt && /^(?:el|la|los|las|su|sus)\s/.test(toks[j].txt) ? e : null; } return e; };
      const suma = () => { let e = producto(); while (e && toks[i] && (toks[i].op === '+' || toks[i].op === '-')) { const op = toks[i++].op, b = producto(); e = b ? B(op, e, b) : null; } return e; };
      const e = suma();
      return e && i === toks.length && e.t === 'bin' ? e : null;
    }
    // lo que sigue a la cuenta son ajustes (un porcentaje, una condición): «…, con un recargo del 25%. Si son 7 noches o más…»
    // los métodos que son plata: «paga…», «cuesta…» los calculan aunque no se nombren
    const PLATA = /importe|precio|costo|cuota|tarifa|monto|pago|cobro|alquiler|multa|consulta|total|valor|abono|factura/;
    const conAjustes = t => { const cab = t.split(/,(?!\d)|;|\.\s/)[0]; return /%|\bsi\b|\bcuando\b|descuento|recargo/.test(t.slice(cab.length)); };
    function formulaDe(sub, metodo) {
      const mw = palabrasDe(metodo).filter(w => !VACIAS.has(w));
      const deLaBase = o => palabrasDe(baseN).some(w => new RegExp('\\b(?:un|una|cada|el|la)\\s+' + w + '\\b').test(bajo(o))) && !subsN.some(x => x !== baseN && hablaDe(o, x));
      for (const o0 of [...new Set(fraseDe(sub).concat(ors.filter(o => hablaDe(o, sub) || deLaBase(o))))]) {
        const o = bajo(o0).replace(/\s+/g, ' ').replace(/^[-*•●]\s*/, '');
        const m = o.match(/\b(?:el|la)\s+([a-z ]+?)\s+de\s+(?:un|una|cada|el|la|los|las)\s+([a-z0-9 ]+?)\s+(?:es|son|equivale\s+a|se\s+calcula\s+como|resulta\s+de)\s+(?:igual\s+a\s+)?(.+?)\.?$/);
        if (!m || !mw.every(w => m[1].split(' ').some(x => x === w || mismaPal(x, w)))) continue;
        if (!formasDe(sub).some(fm => m[2].split(' ').some(x => x === fm || mismaPal(x, fm))) && !(palabrasDe(baseN).some(w => m[2].split(' ').some(x => mismaPal(x, w))) && !subsN.some(x => hablaDe(m[2], x)))) continue;
        if (conAjustes(m[3])) continue;
        const e = expresion(m[3], sub, metodo);
        if (e) return e;
      }
      // «Las motos pagan una cuota fija de $8.000 más el 2% del valor», «La consulta de un perro cuesta $6.000 más $150 por cada kilo»
      for (const o0 of fraseDe(sub)) {
        const o = bajo(o0).replace(/\s+/g, ' ');
        const m = o.match(/^(.*?)\b(?:paga|pagan|cobra|cobran|cuesta|cuestan|abona|abonan|vale|valen)\s+(.+?)\.?$/);
        if (!m || !(mw.every(w => o.split(/[^a-z]+/).some(x => mismaPal(x, w))) || PLATA.test(mw.join(' '))) || conAjustes(m[2])) continue;
        const e = expresion(m[2], sub, metodo);
        if (e) return e;
      }
      // «Tipo: el importe es …», en una frase que ya habla de esa subclase
      for (const o0 of fraseDe(sub)) {
        const o = bajo(o0).replace(/\s+/g, ' ');
        const m = o.match(/(?:^|[:,]\s*)(?:[-*•●]\s*)?(?:el|la)\s+([a-z ]+?)\s+(?:es|son|equivale\s+a|se\s+calcula\s+como)\s+(?!igual\b)(.+?)\.?$/);
        if (!m || !mw.every(w => m[1].split(' ').some(x => x === w || mismaPal(x, w)))) continue;
        if (conAjustes(m[2])) continue;
        const e = expresion(m[2], sub, metodo);
        if (e) return e;
      }
      return null;
    }
    // el formato de las fechas de un dato: «2026-03-01» o «01/03/2026» (en el test o en el CSV)
    const formatoFecha = (sub, c) => {
      const vs = (T.clases[sub] ? T.clases[sub].ctores : []).map(k => k.args[(campos[sub] || []).indexOf(c)]).filter(a => a && a.k === 'str').map(a => a.v)
        .concat(c.col != null ? (c.csv ? infoCsv[c.csv].filas.map(f => f[c.col]) : columna(c.col)) : []).filter(Boolean);
      return vs.length && vs.every(v => /^\d{4}-\d{2}-\d{2}$/.test(v)) ? 'iso' : vs.length && vs.every(v => /^\d{1,2}\/\d{1,2}\/\d{4}$/.test(v)) ? 'dmy'
        : vs.length && vs.every(v => /^\d{1,2}:\d{2}$/.test(v)) ? 'hm' : null;
    };
    // un número que se dice para cada tipo: «Un libro se presta por 14 días, una revista por 7 días y una película por 3 días»
    const numeroDelTipo = (sub, unidad) => {
      const l = singular(etiquetaDe(sub) || '').split(' ').pop();
      if (!l || l.length < 3) return null;
      const er = x => x.replace(/[^a-z0-9]/g, '');   // (escRe todavía no existe acá)
      const m = tb.match(new RegExp('\\b' + er(l) + '[a-z]*\\b(?:\\s+[a-z]+){0,3}?\\s+(?:por|de|hasta|durante|en)\\s+' + NUMRE + '\\s+' + er(unidad.slice(0, 3)) + '[a-z]*'));
      return m ? num(m[1]) : null;
    };
    function fechasEntre(metodo, sub) {
      const mw = palabrasDe(metodo).filter(w => !VACIAS.has(w)), os = ors.map(bajo);
      for (const [io, o] of os.entries()) {
        // («Los minutos de estadía son los minutos entre la hora de entrada y la hora de salida», con horas 10:45)
        const m = o.match(/\b(?:los|el|la|las)?\s*([a-z ]+?)\s+(?:son|es)\s+(?:los\s+|las\s+|la\s+cantidad\s+de\s+)?(dias|minutos|horas)\s+(?:que\s+(?:hay|pasan)\s+)?(?:transcurrid[oa]s\s+)?entre\s+(?:la|el)\s+([a-z ]+?)\s+y\s+(?:la|el)\s+([a-z ]+?)(?=[.,;]|$)/);
        if (!m || !mw.every(w => m[1].split(' ').some(x => mismaPal(x, w)) || m[2] === singular(w) + 's' || mismaPal(m[2], w))) continue;
        const a = campoDe(m[3], sub, ['str']), b = campoDe(m[4], sub, ['str']);
        if (!a || !b || a === b) continue;
        const fmt = formatoFecha(sub, a) || formatoFecha(sub, b);
        if (!fmt || (fmt === 'hm') !== (m[2] !== 'dias')) continue;
        let ir = { t: 'dias', desde: a.n, hasta: b.n, fmt, unidad: m[2] };
        // «…, menos los días del préstamo» (un dato, o un número que se dice para cada tipo); «si da negativo, son 0»
        // (lo que sigue puede estar en la oración de después: «…, menos los días del préstamo; si da negativo, son 0.»)
        const resto = o.slice(m.index + m[0].length) + (/^si\s+(?:da|es|queda|resulta)\s+negativ/.test(os[io + 1] || '') ? ' ' + os[io + 1] : '');
        const me = resto.match(/^\s*,?\s*menos\s+(?:los|las|el|la)\s+([a-z ]+?)(?=[.,;]|$)/);
        if (me) {
          const c = campoDe(me[1], sub, ['int', 'float']), k = c && puntosCampo(me[1], c) >= 2 ? C(c.n) : (v => v != null ? N(v) : null)(numeroDelTipo(sub, me[1].split(' ')[0]));
          if (!k) continue;
          ir = B('-', ir, k);
        }
        if (/\bsi\s+(?:da|es|queda|resulta)\s+negativ[oa]s?\s*,?\s*(?:son|es|da|queda|vale|se\s+toma\s+como)\s+(?:0|cero)\b|\bnunca\s+(?:es|son|puede\s+ser)\s+negativ/.test(resto)) ir = { t: 'tope', fn: 'max', a: ir, v: N(0) };
        return ir;
      }
      return null;
    }
    // en qué unidad está un dato: «la duración en segundos», «La duración de la llamada está en segundos»
    const CONV = { segundo: { minuto: 60, hora: 3600 }, minuto: { hora: 60 }, gramo: { kilo: 1000, kg: 1000, kilogramo: 1000 }, kb: { mb: 1024 }, mb: { gb: 1024 }, metro: { kilometro: 1000, km: 1000 }, centimetro: { metro: 100 } };
    const unidadDe = c => {
      const u = (bajo(c.etiqueta || '').match(/\ben\s+(segundos?|minutos?|horas?|gramos?|kb|mb|metros?|centimetros?)\b/) || [])[1];
      if (u) return singular(u);
      const ws = palabrasDe(c.n).join('\\s+');
      const m = tb.match(new RegExp('\\b' + ws + '\\b[^.]{0,40}?\\b(?:esta|estan|se\\s+mide|se\\s+miden|viene|vienen|figura)\\s+(?:expresad[oa]s?\\s+)?en\\s+(segundos?|minutos?|horas?|gramos?|kb|mb|metros?|centimetros?)\\b'));
      return m ? singular(m[1]) : null;
    };
    function numerico(n, metodo, sub) {
      const fe = fechasEntre(metodo, sub);
      if (fe) return [fe];
      // las reglas que el enunciado da para esa subclase, traducidas a una cuenta (puede haber más de una lectura)
      const fr = fraseDe(sub).map(bajo);
      const cands = [];
      const fo = formulaDe(sub, metodo);
      if (fo) cands.push(fo);
      const conBase = () => { const c = todosCampos(sub).find(c => /base/.test(c.n)) || todosCampos(sub).find(c => /base/.test(bajo(c.etiqueta || ''))); return c ? C(c.n) : null; };
      const ps0 = pasosDe(sub, metodo), ps = ps0 && ps0.pasos.length ? ps0 : null, sola = ps0 && !ps0.pasos.length ? ps0.inicio : null;
      if (ps && fo && JSON.stringify(ps.inicio) === JSON.stringify(fo)) cands.unshift(ps);
      else if (ps) cands.push(ps);
      let inicio = null, sumas = [], factor = null, deOtra = null, factorAntes = false;
      const posSumas = [];
      for (const f0 of fr) {
        const f = f0.replace(/\s+/g, ' ');
        // «A × B», «A * B», «A x B»
        const pr = f.match(/([a-z_ ]+?)\s*(?:×|\*|\bx\b)\s*([a-z_ ]+?)(?:[.,;]|$|\s+(?:y|mas|\+))/);
        if (pr) { const a = campoDe(pr[1], sub, ['int', 'float']), b = campoDe(pr[2], sub, ['int', 'float']); if (a && b && a !== b) inicio = B('*', C(a.n), C(b.n)); }
        // «A + B» (el contrato: «redefine gasto_total() como repuestos + insumos»)
        const sm = f.match(/como\s+([a-z_]+(?:\s*[+-]\s*[a-z_]+)+)/);
        if (sm) { const ps = sm[1].split(/\s*([+-])\s*/); let e = null; for (let k = 0; k < ps.length; k += 2) { const c = campoDe(ps[k], sub, ['int', 'float']); if (!c) { e = null; break; } e = e ? B(ps[k - 1], e, C(c.n)) : C(c.n); } if (e) inicio = e; }
        // «mismo importe +10%»: la cuenta de la otra subclase
        const elDe = f.match(/\b(?:es|son|cuesta|vale)\s+(?:el|la|lo)\s+(?:de|que\s+(?:paga|cuesta))\s+(?:un|una|el|la)\s+([a-z0-9]+(?:\s+[a-z0-9]+)?)/);
        // «se calcula igual que el de uno nacional», «paga lo mismo que un auto», «se cobra como el de una revista»
        const elDe2 = !elDe && f.match(/\b(?:se\s+calcula|se\s+obtiene|se\s+cobra|es|son|paga[n]?|cobra[n]?|cuesta[n]?|vale[n]?)\s+(?:igual\s+que|como|lo\s+mismo\s+que)\s+(?:(?:el|la|lo)\s+(?:de\s+)?)?(?:un|una|uno|el|la)\s+([a-z0-9]+(?:\s+[a-z0-9]+)?)/);
        const propias = x => palabrasDe(x).filter(w => !palabrasDe(baseN || '').some(b => mismaPal(b, w)));
        const otraDe = elDe && subsN.find(x => x !== sub && formasDe(x).some(fm => elDe[1].split(' ').some(w => mismaPal(w, fm))))
          || elDe2 && (subsN.find(x => x !== sub && propias(x).some(p => elDe2[1].split(' ').some(w => mismaPal(w, p)))) || subsN.find(x => x !== sub && formasDe(x).some(fm => elDe2[1].split(' ').some(w => mismaPal(w, fm)))));
        if (otraDe) deOtra = otraDe;
        else if (/\b(?:mismo|misma)\b[^.;]*?\bque\b|\bigual\s+que\b/.test(f) || /\b(?:mismo|misma)\b/.test(f) && /%|recargo|adicional|descuento|\+|\bmas\b/.test(f)) {
          // «mismo importe que el equipaje común»: la subclase que nombra; si no nombra, la que dice cómo se calcula
          const nombrada = subsN.find(x => x !== sub && new RegExp('(?:mismo|misma|igual)\\s+[a-z ]{0,30}?que\\s+(?:el|la|los|las)?\\s*[a-z ]*?' + etiquetaDe(x)).test(f));
          const otra = nombrada || subsN.find(x => x !== sub && fr.length && fraseDe(x).some(o => /×|\*|\+|equivalente|igual\s+a/.test(bajo(o))));
          if (otra) deOtra = otra;
        }
        // «la mitad de la de un libro», «el doble que un auto», «el triple», «un tercio», «un cuarto»
        const prop = f.match(/\b(la\s+mitad|el\s+doble|el\s+triple|un\s+tercio|la\s+tercera\s+parte|un\s+cuarto|la\s+cuarta\s+parte)\b(.*)$/);
        if (prop) {
          const x = subsN.find(y => y !== sub && new RegExp('\\b' + singular(etiquetaDe(y))).test(prop[2]));
          if (x) { deOtra = x; factor = /mitad/.test(prop[1]) ? 0.5 : /doble/.test(prop[1]) ? 2 : /triple/.test(prop[1]) ? 3 : /tercio|tercera/.test(prop[1]) ? 1 / 3 : 0.25; }
        }
        // «más el 5% del valor del material»: un porcentaje de un dato, que se suma (o se resta)
        let pDato = false;
        for (const m of f.matchAll(/(mas|menos|\+|-)?\s*(?:el|un)\s+(\d+(?:[.,]\d+)?)\s*%\s+del?\s+(?:la\s+|el\s+|los\s+|las\s+)?([a-z ]+?)(?=[,.;]|$|\s+y\s)/g)) {
          const c = campoDe(m[3], sub, ['int', 'float']);
          if (!c || puntosCampo(m[3], c) < 2) continue;
          pDato = true;
          const t = B('*', N(num(m[2]) / 100), C(c.n));
          sumas.push(/menos|-/.test(m[1] || '') ? { t: 'resta', e: t } : t);
        }
        // «es equivalente a la facturación»
        const eq = f.match(/(?:equivalente|igual)\s+(?:al|a)\s+(?:(?:la|el|los|las)\s+)?([a-z_ ]+)/);
        if (eq && !inicio) { const c = campoDe(eq[1], sub, ['int', 'float']); if (c) inicio = C(c.n); }
        // «$30.000 por cada dormitorio»
        for (const m of f.matchAll(new RegExp(NUMRE + '\\s+por\\s+(cada\\s+)?([a-z]+)((?:\\s+del?\\s+[a-z]+)?)', 'g'))) {
          if (!m[2] && !SINONIMOS[m[3]]) continue;   // «por cada X», o una unidad conocida (kg, km, hora…)
          const c = campoDe(m[3], sub, ['int', 'float']); if (c) { sumas.push(B('*', N(num(m[1])), C(c.n))); continue; }
          // «$1.000 por cada día de atraso»: lo que cuenta otro método (dias_atraso)
          const ws = (m[3] + m[4]).split(' ').filter(w => w && !VACIAS.has(w));
          const mt = ws.length >= 2 && nombresMet.find(mm => mm !== metodo && !/^(es|esta|tiene|puede)$/.test(palabrasDe(mm)[0]) && palabrasDe(mm).filter(w => !VACIAS.has(w)).every(w => ws.some(x => mismaPal(x, w))));
          // («$80.000 por día», con los días que cuenta dias_internacion())
          const mu = !mt && nombresMet.find(mm => mm !== metodo && singular(palabrasDe(mm)[0] || '') === singular(m[3]) && !/^(es|esta|tiene|puede)$/.test(palabrasDe(mm)[0]));
          if (mt) sumas.push(B('*', N(num(m[1])), MET(mt)));
          else if (mu) sumas.push(B('*', N(num(m[1])), MET(mu)));
        }
        // «más $15.000 de limpieza», «más $3.000 de envío»: un monto fijo que se suma (o se resta)
        for (const m of f.matchAll(new RegExp('\\b(mas|menos)\\s+(?:un\\s+(?:monto\\s+|cargo\\s+)?(?:fijo\\s+)?de\\s+)?' + NUMRE + '(?!\\s*%)(?![\\d.,])(?!\\s*(?:por|si)\\b)(?!\\s+[a-z]+\\s+por\\b)', 'g'))) {
          if (!/\$/.test(m[0]) && !/^\s*de\s+[a-z]/.test(f.slice(m.index + m[0].length))) continue;   // «$…», o «20 kg de la tarima»
          sumas.push(m[1] === 'menos' ? { t: 'resta', e: N(num(m[2])) } : N(num(m[2])));
        }
        // «$100.000 si posee pileta», «en $20.000 si se encuentran en un piso inferior al tercero»
        for (const m of f.matchAll(new RegExp(NUMRE + '\\s+si\\s+(?:se\\s+encuentran?\\s+en\\s+(?:un|una|el|la)?\\s*|posee[n]?\\s+|tiene[n]?\\s+|es\\s+|cuenta[n]?\\s+con\\s+)?([a-z ]+?)(?:\\s+(inferior|menor|superior|mayor)(?:es)?\\s+(?:al?|que)\\s+(?:el\\s+|la\\s+)?([a-z0-9]+))?(?=[,.;]|\\s+y\\s|$)', 'g'))) {
          const v = num(m[1]);
          if (m[3]) { const c = campoDe(m[2], sub, ['int', 'float']); const lim = ORDINALES[m[4]] != null ? ORDINALES[m[4]] : num(m[4]); if (c && !isNaN(lim)) sumas.push(SI(CMP(/inferior|menor/.test(m[3]) ? '<' : '>', C(c.n), N(lim)), N(v), N(0))); }
          else { const c = campoDe(m[2], sub, ['bool']), cd = !c && condicion('tiene ' + m[2], sub); if (c) sumas.push(SI(C(c.n), N(v), N(0))); else if (cd) sumas.push(SI(cd, N(v), N(0))); }
        }
        // «se les incorpora el importe de las expensas», «se suma el total ganado en concepto de alquileres», «se resta el alquiler»
        for (const m of f.matchAll(/se\s+(?:le[s]?\s+)?(incorpora|suma|agrega|adiciona|anade|resta|descuenta)[n]?\s+(?:el|la|los|las)?\s*([a-z ]+?)(?=[,.;]|\s+y\s|$)/g)) {
          if (/\d/.test(m[2])) continue;
          const c = campoDe(m[2].replace(/\b(importe|total|ganado|en|concepto|abonado|pagado|monto)\b/g, ' '), sub, ['int', 'float']) || campoDe(m[2], sub, ['int', 'float']);
          if (c && !(inicio && JSON.stringify(inicio).includes('"' + c.n + '"'))) sumas.push(/resta|descuenta/.test(m[1]) ? { t: 'resta', e: C(c.n) } : C(c.n));
        }
        // «más el seguro de viaje de cada pasajero», «menos el anticipo»: un dato que se suma o se resta (por cada otro, si lo dice)
        for (const m of f.matchAll(/\b(mas|menos)\s+(?:el|la|los|las|su|sus)\s+([a-z][a-z ]*?)(?:\s+(?:de|por)\s+cada\s+([a-z]+))?(?=[,.;]|$|\s+y\s|\s+si\s)/g)) {
          const c = campoDe(m[2], sub, ['int', 'float']);
          if (!c || puntosCampo(m[2], c) < 2 || inicio && JSON.stringify(inicio).includes('"' + c.n + '"')) continue;
          const k = m[3] ? campoDe(m[3], sub, ['int', 'float']) : null;
          if (m[3] && (!k || k === c)) continue;
          const t = k ? B('*', C(c.n), C(k.n)) : C(c.n);
          if (sumas.some(x => JSON.stringify(x.e || x) === JSON.stringify(t))) continue;
          sumas.push(m[1] === 'menos' ? { t: 'resta', e: t } : t);
          posSumas.push(m.index);
        }
        // porcentajes: «+10%», «un 20% más», «recargo del 25%», «descuento del 10%», «más un impuesto del 30%», «más un 50%»
        const pc = f.match(/\+\s*(\d+(?:[.,]\d+)?)\s*%|(\d+(?:[.,]\d+)?)\s*%\s+mas|(?:recargo|impuesto|interes|iva|tasa|adicional)\s+(?:del?\s+)?(\d+(?:[.,]\d+)?)\s*%|incrementa\w*\s+(?:en\s+)?(?:un\s+)?(\d+(?:[.,]\d+)?)\s*%|\bmas\s+(?:un|el)\s+(\d+(?:[.,]\d+)?)\s*%(?!\s+(?:del?|sobre)\s)/);
        // (si después del porcentaje se suma otra cosa, el porcentaje es solo de lo de antes: «…, más un impuesto del 30%, más el seguro…»)
        if (pc && posSumas.length && posSumas.every(p => p > pc.index)) factorAntes = true;
        const dc = f.match(/descuento\s+(?:del?\s+)?(\d+(?:[.,]\d+)?)\s*%|-\s*(\d+(?:[.,]\d+)?)\s*%|(\d+(?:[.,]\d+)?)\s*%\s+menos/);
        // «se le agrega un 30%», «se le suma un 15 %», «se cobra un 20% adicional» (si no habla de descuento)
        const ag = !pc && !dc && !/descuento|\bmenos\b|\bresta/.test(f) && f.match(/(?:agrega|suma|aplica|cobra|adiciona|carga|aumenta)\w*\s+(?:un\s+|el\s+|del?\s+)?(\d+(?:[.,]\d+)?)\s*%/);
        if (pDato || prop) { /* el porcentaje es de un dato o la cuenta es una proporción: no es un recargo de todo */ }
        else if (pc) factor = 1 + num(pc.slice(1).find(Boolean)) / 100;
        else if (dc) factor = 1 - num(dc.slice(1).find(Boolean)) / 100;
        else if (ag) factor = 1 + num(ag[1]) / 100;
        // «al costo base se le agrega…»: la cuenta parte de ese dato
        const al = f.match(/\bal?\s+(?:(?:la|el)\s+)?([a-z_ ]+?)\s+se\s+le[s]?\s+(?:agrega|suma|aplica|incrementa|aumenta|cobra|adiciona|descuenta|resta)/);
        if (al && !inicio) { const c = campoDe(al[1], sub, ['int', 'float']); if (c) inicio = C(c.n); }
      }
      if (!inicio && deOtra) inicio = { t: 'otra', sub: deOtra, metodo };
      if (!inicio && factor != null) inicio = conBase();   // «un 30% más» sin decir de qué: del dato base
      if (!inicio && sumas.length) inicio = conBase();
      if (!inicio && sumas.length) {
        // «es equivalente a la facturación» en otra subclase: ese es el valor de partida («se suma …», «se resta …»)
        for (const x of subsN) if (x !== sub) for (const o of fraseDe(x).map(bajo)) { const eq = o.match(/(?:equivalente|igual)\s+(?:al|a)\s+(?:(?:la|el|los|las)\s+)?([a-z_ ]+)/); if (eq) { const c = campoDe(eq[1], sub, ['int', 'float']); if (c && !inicio) inicio = C(c.n); } }
      }
      if (!inicio && /importe\s+base|alquiler\s+base|precio\s+base|a\s+partir\s+de/.test(fr.join(' '))) inicio = conBase();
      let e = inicio;
      if (e && factor != null && factorAntes && sumas.length) {
        let e2 = B('*', e, N(Math.round(factor * 1e6) / 1e6));
        for (const s of sumas) e2 = s.t === 'resta' ? B('-', e2, s.e) : B('+', e2, s);
        cands.push(e2);
      }
      for (const s of sumas) { if (!e) { e = s.t === 'resta' ? B('-', N(0), s.e) : s; continue; } e = s.t === 'resta' ? B('-', e, s.e) : B('+', e, s); }
      if (e && factor != null) e = B('*', e, N(Math.round(factor * 1e6) / 1e6));
      if (e) cands.push(e);
      // otra lectura: el total por todo concepto (todos los importes de la clase sumados)
      const plata = todosCampos(sub).filter(c => c.tipo !== 'str' && c.tipo !== 'bool' && /importe|monto|costo|precio|repuesto|insumo|tecnico|gasto|abon|cobr|pag/.test(bajo(c.n + ' ' + c.etiqueta)));
      if (plata.length >= 2) cands.push(plata.slice(1).reduce((a, c) => B('+', a, C(c.n)), C(plata[0].n)));
      // «De cada caja suelta se informa el peso»: el método devuelve el dato que se llama igual
      const mismo = todosCampos(sub).find(c => c.n === metodo && (c.tipo === 'int' || c.tipo === 'float'));
      if (!cands.length && mismo) cands.push(C(mismo.n));
      if (sola && !cands.some(c => JSON.stringify(c) === JSON.stringify(sola))) cands.push(sola);
      // «$12 por minuto o fracción» (con la duración en segundos), «$5 por cada 160 caracteres o fracción del texto»: hacia arriba
      for (const f0 of fr) {
        const m = f0.replace(/\s+/g, ' ').match(new RegExp(NUMRE + '\\s+por\\s+(?:cada\\s+)?(?:(\\d+(?:[.,]\\d+)?)\\s+)?([a-z]+)\\s+o\\s+fraccion(?:\\s+del?\\s+(?:la\\s+|el\\s+)?([a-z ]+?))?(?=[.,;]|$)'));
        if (!m) continue;
        const precio = num(m[1]), k = m[2] ? num(m[2]) : 1, uni = singular(m[3]);
        let base = null, factor = 1;
        const cd = m[4] ? campoDe(m[4], sub) : null;
        if (cd) base = cd.tipo === 'str' ? { t: 'len', n: cd.n } : C(cd.n);
        if (!base && /^(?:caracter|letra|palabra)/.test(uni)) { const c = todosCampos(sub).find(c => c.tipo === 'str' && /texto|mensaje|contenido|cuerpo|descripcion/.test(c.n)); if (c) base = { t: 'len', n: c.n }; }
        if (!base) for (const c of todosCampos(sub).filter(c => c.tipo === 'int' || c.tipo === 'float')) {
          const ori = unidadDe(c);
          const fct = ori && CONV[ori] && CONV[ori][uni];
          if (ori && (mismaPal(ori, uni) || fct)) { base = C(c.n); factor = fct || 1; break; }
        }
        // («$1.500 por hora o fracción», con los minutos de estadía que calcula minutos())
        if (!base) for (const mm of nombresMet) {
          const u0 = singular(palabrasDe(mm)[0] || ''), fct = CONV[u0] && CONV[u0][uni];
          if (mm !== metodo && (u0 === uni || fct)) { base = MET(mm); factor = fct || 1; break; }
        }
        if (base) cands.unshift(B('*', N(precio), { t: 'ceil', a: B('/', base, N(k * factor)) }));
      }
      // «… y nunca es menor a 0», «como mínimo $1.000», «nunca supera los 100 puntos»: la cuenta con un piso o un techo
      const tx = fraseDe(sub).map(bajo).join(' ; ');
      const piso = tx.match(new RegExp('\\b(?:nunca\\s+(?:es|puede\\s+ser|da|queda)\\s+menor\\s+(?:a|que)|como\\s+minimo(?:\\s+es)?|no\\s+puede\\s+ser\\s+menor\\s+(?:a|que)|con\\s+un\\s+(?:minimo|piso)\\s+de)\\s+(?:' + NUMRE + '|cero)'));
      const techo = tx.match(new RegExp('\\b(?:nunca\\s+(?:es|puede\\s+ser|da)\\s+mayor\\s+(?:a|que)|nunca\\s+supera(?:\\s+(?:los|las|el|la))?|como\\s+maximo(?:\\s+es)?|no\\s+puede\\s+superar(?:\\s+(?:los|las|el|la))?)\\s+' + NUMRE));
      const topar = e => { let x = e; if (piso) x = { t: 'tope', fn: 'max', a: x, v: N(piso[1] != null ? num(piso[1]) : 0) }; if (techo) x = { t: 'tope', fn: 'min', a: x, v: N(num(techo[1])) }; return x; };
      if (piso || techo) return cands.map(topar);
      return cands;
    }
    // el dato que se mide en esa unidad: «meses» → cantidad, si la cuenta dice «la cantidad de meses»
    const deUnidad = (u, sub) => {
      for (const o of fraseDe(sub).map(bajo)) for (const m of o.matchAll(new RegExp('\\b([a-z]+(?:\\s+[a-z]+)?)\\s+de\\s+(?:los\\s+|las\\s+)?' + u + '\\b', 'g'))) {
        const c = campoDe(m[1], sub, ['int', 'float']); if (c && puntosCampo(m[1], c) >= 2) return c;
      }
      for (const m of tb.matchAll(new RegExp('\\b([a-z]+(?:\\s+[a-z]+)?)\\s*\\((?:las\\s+|los\\s+|en\\s+)?' + u.replace(/s$/, '') + '[a-z]*\\b', 'g'))) {
        const c = campoDe(m[1], sub, ['int', 'float']); if (c && puntosCampo(m[1], c) >= 2) return c;
      }
      return null;
    };
    function condicion(t, sub) {
      {
        const q = t.match(/^\s*(?:si\s+)?(?:el|la|los|las|su)?\s*([a-z ]+?)\s+(?:es|sea|son|sean|es\s+igual\s+a|=)\s+(?:un|una|el|la)?\s*[“"«']?([a-z0-9][a-z0-9 ]*?)[”"»']?\s*$/);
        const c = q && campoDe(q[1], sub, ['str']);
        if (c && puntosCampo(q[1], c) >= 2) {
          // con las mayúsculas del CSV (o del texto): «Ventilador»
          const vs = (c.col != null ? (c.csv && infoCsv[c.csv] ? infoCsv[c.csv].filas.map(f => f[c.col]) : columna(c.col)) : []).filter(Boolean);
          const delTexto = (texto.match(new RegExp('[“"«\']([^”"»\']+)[”"»\']', 'g')) || []).map(x => x.slice(1, -1));
          const v = vs.find(x => bajo(x) === q[2]) || delTexto.find(x => bajo(x) === q[2]);
          if (v) return CMP('==', C(c.n), { t: 'txt', v });
        }
      }
      const al = t.match(/^\s*(?:si\s+)?(?:tiene|tuvo|hay|hubo|registra|registro|presenta)\s+(?:algun[oa]?\s+|al\s+menos\s+un[oa]?\s+)?([a-z ]+?)\s*$/);
      if (al) {
        const ws = al[1].split(' ').filter(w => !VACIAS.has(w));
        const met = nombresMet.find(mm => !/^(es|esta|tiene|puede)$/.test(palabrasDe(mm)[0]) && palabrasDe(mm).filter(w => !VACIAS.has(w)).some(w => ws.some(x => mismaPal(x, w) && x.length >= 4)) && ws.every(x => palabrasDe(mm).some(w => mismaPal(x, w))));
        const c = !met ? campoDe(al[1], sub, ['int', 'float']) : null;
        if (met) return CMP('>', MET(met), N(0));
        if (c && puntosCampo(al[1], c) >= 2) return CMP('>', C(c.n), N(0));
      }
      const am = t.match(new RegExp('^(.*?)\\b(al\\s+menos|como\\s+minimo|como\\s+maximo|hasta)\\s+' + NUMRE));
      if (am) { const c = campoDe(am[1] || t, sub, ['int', 'float']); if (c) return CMP(/maximo|hasta/.test(am[2]) ? '<=' : '>=', C(c.n), N(num(am[3]))); }
      const m0 = t.match(new RegExp('(?:de\\s+)?' + NUMRE + '\\s*([a-z]+)?\\s+o\\s+(mas|menos)\\b'));
      if (m0) { const c = campoDe(m0[2] || t, sub, ['int', 'float']) || (m0[2] ? deUnidad(m0[2], sub) : null); if (c) return CMP(m0[3] === 'mas' ? '>=' : '<=', C(c.n), N(num(m0[1]))); }
      const m1 = t.match(new RegExp('(mas|menos)\\s+de\\s+' + NUMRE + '\\s*([a-z]+(?:\\s+[a-z]+)?)?'));
      if (m1) { const c = campoDe(m1[3] || t, sub, ['int', 'float']); if (c) return CMP(m1[1] === 'mas' ? '>' : '<', C(c.n), N(num(m1[2]))); }
      const m2 = t.match(new RegExp('([a-z ]+?)\\s+(?:es\\s+|sea\\s+)?(mayor|menor|superior|inferior)(?:es)?\\s+(o\\s+igual\\s+)?(?:a|al|que)\\s+' + NUMRE));
      if (m2) { const c = campoDe(m2[1], sub, ['int', 'float']); if (c) return CMP((/mayor|superior/.test(m2[2]) ? '>' : '<') + (m2[3] ? '=' : ''), C(c.n), N(num(m2[4]))); }
      let m = t.match(/(?:el|la|los|las)?\s*([a-z ]+?)\s+(?:sea|es|sean|son)\s+igual(?:es)?\s+(?:a|que)\s+(\d+)/);
      if (m) { const c = campoDe(m[1], sub, ['int', 'float', 'str']); if (c) return CMP('==', C(c.n), N(num(m[2]))); }
      m = t.match(/([a-z]+)\s+(?:sea|es|este|esta)\s+[“"«]?([a-z]+)/);
      if (m) {
        const own = campoDe(m[2], sub, ['bool']); if (own) return C(own.n);
        for (const c of todosCampos(sub).filter(c => c.tipo === 'obj')) { const b = campoDe(m[2], c.clase, ['bool']); if (b) return { t: 'de', obj: c.n, n: b.n }; }
      }
      return null;
    }
    function pasosDe(sub, metodo) {
      let inicio = null, deFormula = false;
      const pasos = [];
      const mw = palabrasDe(metodo || '').filter(w => !VACIAS.has(w));
      const paraTodos = ors.map(bajo).filter(o => !subsN.some(x => hablaDe(o, x)) && mw.length && mw.every(w => o.split(/[^a-z]+/).some(y => mismaPal(y, w)))
        && /%|\bdescuento\b|\brecargo\b/.test(o) && /^(?:[-*•●]\s*)?(?:si|cuando|en\s+caso)\b|,\s*si\b|\bsi\s+(?:el|la|su)\b/.test(o) && !subsN.some(x => fraseDe(x).map(bajo).includes(o)));
      const generales = new Set(paraTodos);
      for (const f0 of fraseDe(sub).map(bajo).concat(paraTodos)) {
        const f = f0.replace(/\s+/g, ' ');
        // «el importe es la cantidad de noches por el precio por noche, con un recargo del 25%»: la cuenta, después los ajustes
        const hm = !inicio && !generales.has(f0) && mw.length && (f.match(/(?:^|[:,]\s*|\.\s+)(?:[-*•●]\s*)?(?:el|la)\s+([a-z ]+?)\s+(?:es|son|se\s+calcula\s+como)\s+(?!igual\b)(.+?)(?=,(?!\d)(?!\s*(?:mas|menos)\s+(?:\$|\d|el|la|los|las))|;|\.\s|\.?$)/)
          || f.match(/(?:^|[:,]\s*|\.\s+)(?:[-*•●]\s*)?((?:[a-z ]*?\s)?)(?:paga|pagan|cobra|cobran|cuesta|cuestan|abona|abonan|vale|valen)\s+(.+?)(?=,(?!\d)(?!\s*(?:mas|menos)\s+(?:\$|\d|el|la|los|las))|;|\.\s|\.?$)/));
        if (hm && (mw.every(w => (hm[1] + ' ' + hm[2]).split(/[^a-z]+/).some(x => x === w || mismaPal(x, w))) || !/\b(?:es|son)\b/.test(hm[0]) && PLATA.test(mw.join(' ')))) {
          const c = campoDe(hm[2], sub, ['int', 'float']);
          const k = !/\b(?:por|x|mas|menos|multiplicad\w*|dividid\w*)\b/.test(hm[2]) && hm[2].match(new RegExp('^(?:(?:una?|el|la)\\s+)?(?:[a-z]+\\s+){0,3}?(?:de\\s+)?' + NUMRE + '(?!\\s*%)\\s*$'));
          const e = expresion(hm[2], sub, metodo) || (k && /\$|^\s*\d/.test(hm[2]) ? N(num(k[1])) : null) || (() => { const x = expresion(hm[2] + ' * 1', sub, metodo); return x && x.t === 'bin' && x.b.t === 'num' && x.b.v === 1 && x.a.t === 'bin' ? x.a : null; })()
            || (c && puntosCampo(hm[2], c) >= 2 && !/\b(?:por|mas|menos)\b/.test(hm[2]) ? C(c.n) : null);
          if (e) { inicio = e; deFormula = true; }
        }
        const ap = f.match(/a\s+partir\s+(?:del|de\s+la|de\s+los|de\s+las|de)\s+([a-z ]+?)(?=[.,;(]|$)/);
        if (ap && !inicio) { const c = campoDe(ap[1], sub, ['int', 'float']); if (c) inicio = C(c.n); }
        const rd = f.match(/(?:realiza|aplica|hace|resta)\w*\s+el\s+descuento\s+del?\s+([a-z ]+?)(?=[.,;(]|\s+cuyo|$)/);
        if (rd && !/%/.test(f)) { const c = campoDe(rd[1], sub, ['int', 'float']); if (c) pasos.push({ cond: null, op: '-', v: C(c.n) }); }
        for (const cl of f.split(/;\s*|\.\s+/)) {
          // «tiene un descuento de $500», «un recargo de $2.000»: un monto fijo (con su condición, si tiene)
          const fx = cl.match(new RegExp('(descuento|recargo|adicional|bonificacion|rebaja|aumento|extra|cargo)\\s+(?:fijo\\s+)?de\\s+' + NUMRE + '(?!\\s*%)'));
          // un porcentaje que es de un dato («el 1% del valor») es parte de la cuenta, no un ajuste
          const pc = [...cl.matchAll(/(\d+(?:[.,]\d+)?)\s*%/g)].find(p => {
            if (/(?:recargo|descuento|bonificacion|aumento|incremento|rebaja|adicional)\s+(?:del?\s+)?(?:un\s+)?$/.test(cl.slice(0, p.index))) return true;
            const dd = cl.slice(p.index + p[0].length).match(/^\s+(?:del?|sobre)\s+(?:la\s+|el\s+|los\s+|las\s+)?([a-z ]+?)(?=[,.;]|$|\s+(?:mas|menos|y|si)\s)/);
            if (!dd || /\b(?:ese|este|dicho|total)\b/.test(dd[1])) return true;
            const c = campoDe(dd[1], sub, ['int', 'float']); return !(c && puntosCampo(dd[1], c) >= 2);
          });
          if (!pc && !fx) continue;
          const condTxt = (cl.match(/(?:\bsi|en\s+caso\s+(?:de\s+)?que|cuando)\s+(.+?)(?:\s+(?:se\s+le|se\s+les|se\s)|\s+(?=(?:aplica|aplican|tiene|tienen|recibe|reciben|lleva|llevan|corresponde|se\s+aplica)\s+(?:un\s+|una\s+|el\s+|la\s+)?(?:descuento|recargo|bonificacion|rebaja|aumento|incremento|adicional)\b)|,|$)/) || [])[1];
          const cond = condTxt ? condicion(condTxt, sub) : null;
          if (condTxt && !cond) continue;
          if (!pc) { pasos.push({ cond, op: /descuento|bonificacion|rebaja/.test(fx[1]) ? '-' : '+', v: N(num(fx[2])) }); continue; }
          const v = num(pc[1]), mas = /\bmas\b|increment|recargo|aument/.test(cl) && !/descuento/.test(cl);
          pasos.push({ cond, op: '*', v: N(Math.round((1 + (mas ? v : -v) / 100) * 1e6) / 1e6) });
        }
      }
      // sin «a partir de…»: la cuenta arranca del dato base («paga la cuota base, con un descuento del 10% si…»)
      if (!inicio && pasos.some(p => p.cond)) { const c = todosCampos(sub).find(c => /base/.test(c.n)) || todosCampos(sub).find(c => /base/.test(bajo(c.etiqueta || ''))); if (c) inicio = C(c.n); }
      // («La consulta de un ave cuesta $4.000, sin importar el peso»: la cuenta sola, sin ajustes; va como última lectura)
      return inicio && (pasos.some(p => p.cond) || deFormula) ? { t: 'pasos', inicio, pasos } : null;
    }
    // los métodos que devuelven verdadero o falso: «es rentable si su índice es mayor a 50»
    function siCumple(metodo, sub) {
      const mw = palabrasDe(metodo).filter(w => !VACIAS.has(w) && !/^(es|esta|tiene|puede)$/.test(w));
      for (const o of fraseDe(sub).map(bajo)) {
        const m = o.match(/\b(?:esta|es|son|estan|queda|resulta)\s+([a-z]+)\s+(?:si|cuando)\s+(.+?)\.?$/);
        if (!m || !mw.some(w => mismaPal(w, m[1]) || w.slice(0, 5) === m[1].slice(0, 5))) continue;
        // (lo que sigue a «, pero …» o «; …» habla de otro caso: «… mayor a 40, pero los mayoristas deben tener …»)
        const corte = m[2].split(/\s*(?:,\s*(?:pero|mientras|en\s+cambio|aunque|salvo|excepto)\b|;)/), cortado = corte.length > 1;
        const partes = corte[0].split(/\s+y\s+(?=(?:la|el|los|las|se|su|sus|tiene|no|esta|es)\b)/), cs = [];
        for (const p of partes) {
          const c = condicion(p, sub);
          if (c) { cs.push(c); continue; }
          const neg = /\bno\s/.test(p), b = campoDe(p.replace(/\bno\s+/, ''), sub, ['bool']);
          if (b && puntosCampo(p, b) >= 2) { cs.push(neg ? { t: 'no', e: C(b.n) } : C(b.n)); continue; }
          cs.length = 0; break;
        }
        if (cs.length) return { ir: cs.length === 1 ? cs[0] : { t: 'y', xs: cs }, cortado };
      }
      return null;
    }
    function booleano(metodo, sub, helper) {
      const fr = fraseDe(sub).map(bajo).join(' ; ');
      const cands = [];
      // (si la oración sigue con otro caso, «…, pero los mayoristas…», esa lectura va después de la que mira los dos casos)
      const sc0 = siCumple(metodo, sub), sc = sc0 && sc0.ir;
      if (sc && !sc0.cortado) cands.push(sc);
      const umbrales = [...fr.matchAll(/(mayor|menor|superior|inferior)(?:es)?\s+(?:o\s+igual\s+)?(?:a|al|que)\s+(\d+(?:[.,]\d+)?)|([<>]=?)\s*(\d+(?:[.,]\d+)?)/g)].map(m => ({ op: m[3] || (/mayor|superior/.test(m[1]) ? '>' : '<'), v: num(m[2] || m[4]), i: m.index }));
      const sujeto = helper ? MET(helper) : null;
      if (!sujeto || !umbrales.length) { if (sc && sc0.cortado) cands.push(sc); return cands; }
      if (umbrales.length >= 2) {
        // «… mayor a 40, pero los mayoristas deben tener un índice mayor a 45» / «> 40 (tradicional) o > 45 (mayorista)»
        const bools = todosCampos(sub).filter(c => c.tipo === 'bool');
        const b = bools.find(c => fr.includes(singular(palabrasDe(c.n)[0]).slice(0, 6))) || bools[0];
        if (b) {
          const w = singular(palabrasDe(b.n)[0]).slice(0, 6);
          const posW = [...fr.matchAll(new RegExp(w, 'g'))].map(m => m.index);
          const dist = u => Math.min(...posW.map(p => Math.abs(p - u.i)), 1e9);
          const uB = umbrales.slice().sort((a, b) => dist(a) - dist(b))[0];
          const uN = umbrales.find(u => u !== uB);
          cands.push(SI(C(b.n), CMP(uB.op, sujeto, N(uB.v)), CMP(uN.op, sujeto, N(uN.v))));
        }
      }
      if (sc && sc0.cortado) cands.push(sc);
      cands.push(CMP(umbrales[0].op, sujeto, N(umbrales[0].v)));
      return cands;
    }
    // un método auxiliar que define el enunciado: «el índice de rentabilidad es el cociente entre el resultado comercial y la superficie»
    const auxiliares = [];
    for (const o of ors) {
      const m = bajo(o).match(/(?:el|la)\s+([a-z ]+?)\s+es\s+el\s+(cociente|producto|suma|diferencia)\s+entre\s+(?:el|la)\s+([a-z ]+?)\s+y\s+(?:el|la)\s+([a-z ]+?)(?=[.,;]|$)/);
      if (!m) continue;
      const nombre = snake(m[1].split(' ').filter(w => !VACIAS.has(w)).join(' '));
      const parte = x => { const met = nombresMet.find(mm => palabrasDe(mm).every(w => x.includes(w))); if (met) return MET(met); const c = campoDe(x, subsN[0], ['int', 'float']); return c ? C(c.n) : null; };
      const a = parte(m[3]), b = parte(m[4]);
      if (a && b) auxiliares.push({ n: nombre, ir: B({ cociente: '/', producto: '*', suma: '+', diferencia: '-' }[m[2]], a, b) });
    }
    // cada método del test, para cada subclase
    const contratoTipo = n => { const m = contrato[n] && contrato[n].linea.match(/tipo\(\)\s*=\s*(\d+)/); return m ? Number(m[1]) : null; };
    // un método que cambia un dato del objeto con lo que recibe: «Vender una cantidad de unidades: descuenta del stock; si no
    // alcanza el stock, se lanza ValueError», «Reponer una cantidad: suma al stock», «Depositar un monto en la cuenta»
    function accionDe(m, sub) {
      const ll = subsN.flatMap(x => ((T.clases[x] || { metodos: {} }).metodos[m] || { llamadas: [] }).llamadas);
      if (!ll.length || !ll.every(l => l.args.length && l.args.every(a => a && a.k === 'num'))) return null;
      const v = palabrasDe(m)[0];
      const lineas = texto.split('\n'), il = lineas.findIndex(l => bajo(l.trim().replace(/^(?:[-*•●]|\d+[.)])\s*/, '')).split(/\s+/)[0].slice(0, 4) === v.slice(0, 4));
      if (il < 0) return null;
      const linea = lineas[il].trim().replace(/^(?:[-*•●]|\d+[.)])\s*/, '');
      // las viñetas de abajo que nombran a esta subclase (o a ninguna) también son de esta acción
      const ind0 = lineas[il].match(/^\s*/)[0].length, debajo = [];
      for (let k = il + 1; k < lineas.length && lineas[k].trim() && lineas[k].match(/^\s*/)[0].length > ind0; k++) debajo.push(lineas[k].trim());
      const propias = debajo.filter(l => hablaDe(l, sub) || !subsN.some(x => hablaDe(l, x)));
      const b = bajo([linea].concat(propias).join(' '));
      const o = b.match(/\b(descuenta|resta|quita|saca|disminuye|reduce|baja|suma|agrega|aumenta|incrementa|acumula|carga|deposita|extrae)\w*\s+(?:(?:la\s+cantidad|el\s+monto|el\s+importe)\s+)?(?:del?|al?|en|a\s+la|de\s+la)\s+(?:el\s+|la\s+|su\s+)?([a-z ]+?)(?=[;,.]|$|\s+y\s)/);
      const c = o && campoDe(o[2], sub, ['int', 'float']);
      if (!c) return null;
      const param = (b.match(/^[a-z]+\s+(?:una?|el|la)\s+(cantidad|monto|importe|valor|numero|suma)\b/) || [])[1] || 'cantidad';
      const exc = (linea.match(/\b([A-Z][A-Za-z]*Error|Exception)\b/) || [])[1] || 'ValueError';
      const hasta = b.match(/\bpuede\s+quedar\s+(?:en\s+)?negativ[oa]\s+hasta\s+(?:el|la|su)\s+([a-z ]+?)(?=[;,.]|$)/);
      const cHasta = hasta && campoDe(hasta[1], sub, ['int', 'float']);
      return { t: 'accion', campo: c.n, op: /^(descuenta|resta|quita|saca|disminuye|reduce|baja|extrae)/.test(o[1]) ? '-' : '+', param, exc, hasta: cHasta ? cHasta.n : null,
        alcanza: !cHasta && (/\bsi\s+no\s+(?:alcanza|hay\s+suficiente|es\s+suficiente|tiene\s+suficiente)|insuficiente|\bno\s+puede\s+quedar\s+(?:en\s+)?negativ/.test(b) || /\bsi\s+(?:supera|excede)\b/.test(b) && !cHasta),
        positiva: /\b(?:positiv|mayor\s+(?:a|que)\s+(?:0|cero))/.test(b) };
    }
    for (const sub of subsN) {
      metodosEnt[sub] = {};
      for (const m of nombresMet) {
        let cands = [];
        if (m === 'tipo' || /^(get_)?tipo$/.test(m)) { const v = contratoTipo(sub) ?? Number(valorTipoDe(sub)); if (!isNaN(v)) cands = [N(v)]; }
        else if (/^(es|esta|tiene|puede)$/.test(palabrasDe(m)[0])) {
          cands = booleano(m, sub, (auxiliares.find(a => palabrasDe(m).some(w => a.n.includes(w.slice(0, 6)))) || auxiliares[0] || {}).n);
          if (!cands.length) { const c = condicion(palabrasDe(m).slice(1).join(' ') + ' sea ' + palabrasDe(m).slice(-1)[0], sub); if (c) cands = [c]; }
        }
        else { const ac = accionDe(m, sub); cands = ac ? [ac] : numerico(m, m, sub); }
        metodosEnt[sub][m] = cands;
      }
    }

    // ── la clase que guarda la colección y sus métodos
    const col = colectorN ? T.clases[colectorN] : null;
    const deTexto = (tb.match(/\b(?:un|una)\s+(?:objeto|clase)\s+([a-z]{4,})\s+que\s+(?:guarde|contenga|almacene|tenga|administre|registre|maneje)\b/) || [])[1]
      || (tb.match(/\b(?:una|un|la|el)\s+([a-z]{4,}\s+(?!que\b)[a-z]{4,})\s+(?:registra|gestiona|administra|lleva)\b/) || [])[1]   // «Un servicio técnico registra…»
      || (tb.match(/\b(?:una|un|la|el)\s+([a-z]{4,})\s+(?:registra|tiene|gestiona|administra|maneja|lleva|necesita|desea|quiere|posee|cuenta\s+con|atiende|vende|alquila|ofrece|presta|recibe|procesa|organiza|arma|asegura|transporta)\b/) || [])[1];
    const yaUsado = w => [baseN, ...subsN].some(n => palabrasDe(n).some(x => x === w || mismaPal(x, w)));
    const nColectorFinal = colectorN || (deTexto && !yaUsado(deTexto) && !/^(programa|sistema|aplicacion|clase|archivo|persona)$/.test(deTexto) ? deTexto.split(/\s+/).map(capital).join('') : /\bempresa\b/.test(tb) ? 'Empresa' : 'Gestor');
    const comoLista = a => T.asserts.some(x => x.a.k === 'sym' && x.a.op === 'attr' && x.a.n === a && x.a.obj && x.a.obj.clase === colectorN && x.b && x.b.k === 'list');
    const deLaBase = a => palabrasDe(a).length === 1 && a !== singular(a) && [baseN, ...subsN].some(n => palabrasDe(n).some(x => mismaPal(x, a)));
    const esDato = a => T.asserts.some(x => x.a && x.a.k === 'sym' && x.a.op === 'attr' && x.a.n === a && x.a.obj && x.a.obj.clase === colectorN && x.b && /^(num|str|bool)$/.test(x.b.k));
    const listaN = col ? ([...col.attrsLeidos].find(comoLista) || [...col.attrsLeidos].find(deLaBase) || [...col.attrsLeidos].find(a => !/^(nombre|razon)/.test(a) && !esDato(a)) || plural(snake(baseN))) : plural(snake(baseN));
    const agregarN = col ? (col.agrega || Object.keys(col.metodos).find(m => TestLee.AGREGA.test(m)) || 'agregar') : 'agregar';
    // los ítems del enunciado que piden métodos («1. Suma de alquileres: …»)
    let gMet = grupos.filter(g => g !== gEst).sort((a, b) => b.length - a.length).find(g => g.length >= 2) || [];
    // sin números: las viñetas que siguen a «La clase Estacionamiento … permite:» («- Lugares libres: la cantidad de …»)
    if (!gMet.length) {
      const ls = texto.split('\n'), vs = [];
      for (let i = 0; i < ls.length && vs.length < 2; i++) {
        if (!/\b(?:permit[ae]n?|ofrec[ae]n?|deb[ae]n?|deber[aá]n?|tiene\s+que|se\s+pide|necesita|debe\s+poder)\b[^:]*:\s*$/i.test(ls[i].trim())) continue;
        vs.length = 0;
        for (let j = i + 1; j < ls.length; j++) { const m = ls[j].trim().match(/^[-*•●]\s+(.*)$/); if (m) vs.push({ n: vs.length + 1, texto: m[1].trim(), linea: j }); else if (ls[j].trim()) break; }
      }
      if (vs.length >= 2) gMet = vs;
    }
    // el verbo del pedido no va en el nombre ni en lo que muestra el main: «Informar la recaudación total» → recaudacion_total
    // («Informar mediante un diccionario la suma…»: cómo se devuelve no es parte del nombre)
    const sinVerbo = t => t.replace(/^(?:informar|informe|calcular|calcule|mostrar|muestre|listar|liste|determinar|determine|obtener|obtenga|indicar|indique|verificar|verifique|devolver|devuelva|retornar)\s+(?:si\s+)?(?:(?:el|la|los|las)\s+)?/i, '')
      .replace(/^(?:mediante|usando|con|en|como)\s+(?:un|una)\s+(?:diccionario|lista|conjunto|tupla)\s+(?:(?:el|la|los|las)\s+)?/i, '')
      .replace(/^(?:el|la|los|las)\s+(?=[a-záéíóúñ])/i, '').replace(/^si\s+(?=hay\b|existen?\b|tod[oa]s\b)/i, '').replace(/^./, c => c.toUpperCase());
    const todosPed = gMet.map(x => { const m = x.texto.match(/^([^:]{2,80}):\s*(.*)$/); return { titulo: sinVerbo(m ? m[1] : x.texto.replace(/\.$/, '')), desc: m ? m[2] : '', todo: x.texto }; });
    // el pedido de polimorfismo: lo dice, o pide algo «según su tipo» o «de cada envío» (de cada objeto, no de un grupo)
    // (o «el importe de cada reserva», con el método que cada subclase calcula a su manera, aunque las clases se llamen distinto)
    const deCadaUno = t => { const m = bajo(t).match(/\bde\s+cada\s+([a-z]+)/); return !!m && (palabrasDe(baseN).concat(subsN.flatMap(palabrasDe)).some(w => mismaPal(w, m[1]))
      || subsN.flatMap(metodosTest).filter(x => !/^(es|esta|tiene|puede)_/.test(x)).some(x => palabrasDe(x).every(w => bajo(t).split(/[^a-z]+/).some(y => mismaPal(y, w))))); };
    const esPoli = p => /polimorfismo/i.test(p.todo) || /\bsegun\s+(?:su|el)\s+tipo\b/.test(bajo(p.todo)) || deCadaUno(p.titulo);
    // («Ingresar un vehículo al estacionamiento: si no quedan lugares libres, …»: lo que importa es el título)
    const esAgregar = p => { const w = bajo(p.desc ? p.titulo : p.todo).replace(/^(?:[-*•]|\d+[.)])?\s*/, '').replace(/[.,;:]/g, ' ').trim().split(/\s+/); return TestLee.AGREGA.test(w[0]) && /^(un|una)$/.test(w[1] || '') && palabrasDe(baseN).some(x => mismaPal(x, w[2] || '')) && w.length <= 5; };
    const pedidos = todosPed.filter(p => !esPoli(p) && !esAgregar(p));
    // «Informar importe de cada equipaje según su tipo (aplicando polimorfismo)»: no es un método de la colección, pero el
    // main lo muestra recorriéndola (cada objeto con su __str__, que lleva el importe)
    const pedPoli = todosPed.find(esPoli);
    const parecido = (nm, p) => { const ws = palabrasDe(nm).filter(w => !VACIAS.has(w)); const pw = bajo(p.titulo + ' ' + p.desc).split(/[^a-z0-9]+/); return ws.filter(w => pw.some(x => x === w || mismaPal(x, w) || x.startsWith(w.slice(0, 5)) && w.length >= 5)).length / Math.max(1, ws.length); };
    const delMain = (T.metodosDeMain || []).filter(x => colectorN && bajo(x.fn).includes(bajo(colectorN))).map(x => x.m);
    const metodosCol = col ? [...new Set(Object.keys(col.metodos).concat(delMain))].filter(m => m !== agregarN) : [];
    // los datos del colector («Del Hospital sólo interesa registrar la razón social»): los que recibe su constructor
    if (col && col.ctores.length) {
      const k = Math.max(...col.ctores.map(c => c.args.length));
      const ns = contrato[colectorN] ? contrato[colectorN].params.slice(0, k) : nombresDelTest(colectorN).slice(0, k);
      const cw = palabrasDe(colectorN)[0];
      const ident = (tb.match(new RegExp('cada\\s+' + cw + '\\s+(?:tiene|posee|cuenta\\s+con|se\\s+identifica\\s+con|lleva)\\s+(?:un|una)\\s+([a-z]+)')) || [])[1];
      const tope = (tb.match(new RegExp('\\b' + cw + '[a-z ]{0,40}?\\bhasta\\s+(?:un|una)\\s+([a-z]+\\s+(?:maxim[oa]|minim[oa]|total|permitid[oa])|[a-z]+)')) || [])[1];
      const usados = new Set(ns.filter(Boolean));
      // «Cada sala tiene un número y una cantidad de butacas», «Cada pedido tiene un número, el nombre del cliente y un límite de
      // compra», «Cada contenedor tiene una matrícula y admite hasta un peso máximo en kg»: los datos, en orden
      const leidos = [...col.attrsLeidos].filter(esDato);
      const nomsCol = datosDelContenedor(tb, cw).map(n => leidos.find(a => !ns.includes(a) && palabrasDe(n)[0] === palabrasDe(a)[0]) || n);
      const enOrden = nomsCol.length === k ? nomsCol : null;
      const delTx = (j, a) => { if (enOrden && !usados.has(enOrden[j])) { usados.add(enOrden[j]); return enOrden[j]; } const n = a && a.k === 'num' ? (tope ? snake(tope) : null) : ident || null; if (!n || usados.has(n)) return null; usados.add(n); return n; };
      campos[colectorN] = Array.from({ length: k }, (_, j) => { const a = col.ctores[0].args[j]; return { n: ns[j] || delTx(j, a) || (j ? 'dato' + (j + 1) : 'nombre'), tipo: a && a.k === 'num' ? (a.real ? 'float' : 'int') : a && a.k === 'bool' ? 'bool' : 'str' }; });
    } else if (col) campos[colectorN] = [];
    const paramsDe = m => { const ll = col && col.metodos[m] ? col.metodos[m].llamadas : []; return ll.length ? Math.max(...ll.map(x => x.args.length)) : 0; };
    // un renglón que nombra al método tal cual («- importe_promedio_atenciones: debe calcular…»)
    const exacto = {};
    const tituloExacto = (x, m) => { const mm = x.match(/^(?:[-*•]|\d+[.)])?\s*`?([A-Za-z_][\w]*)`?(?:\(\))?\s*:\s*(.+)$/); return mm && mm[1] === m; };
    for (const m of metodosCol) {
      const lineas = texto.split('\n').map(x => x.trim());
      const ex = lineas.find(x => tituloExacto(x, m));
      if (!ex && pedidos.some(p => parecido(m, p) >= 0.6)) continue;
      const ws = palabrasDe(m).filter(w => !VACIAS.has(w));
      const l = ex || lineas.find(x => { const mm = x.match(/^([^:]{3,60}):\s*(.+)$/); if (!mm) return false; const tw = bajo(mm[1]).split(/[^a-z0-9]+/); return ws.every(w => tw.some(t => t === w || mismaPal(t, w) || t.startsWith(w.slice(0, 5)))); });
      if (l) {
        const ls2 = texto.split('\n').map(x => x.trim()), i0 = ls2.indexOf(l);
        let desc = l.match(/^([^:]{3,60}):\s*(.+)$/)[2];
        for (let i = i0 + 1; i < ls2.length; i++) { const x = ls2[i]; if (/^[A-ZÁÉÍÓÚ][^:.]{2,60}:\s/.test(x) || /^(?:[-*•]|\d+[.)])\s/.test(x) || /^#/.test(x)) break; if (!x) { if (/[.:]$/.test(desc)) break; continue; } desc += ' ' + x; }
        const pd = { titulo: l.match(/^([^:]{3,60}):/)[1].replace(/^(?:[-*•]|\d+[.)])\s*/, '').replace(/`/g, ''), desc, todo: l };
        pedidos.push(pd);
        if (ex) exacto[m] = pd;
      }
    }
    // a qué pedido corresponde cada método del test (por las palabras)
    const metCol = [];
    const usados = new Set();
    for (const m of Object.keys(exacto)) usados.add(exacto[m]);
    for (const m of metodosCol) {
      if (exacto[m]) { metCol.push({ n: m, pedido: exacto[m] }); continue; }
      const p = pedidos.map(p => [p, parecido(m, p)]).filter(([p]) => !usados.has(p)).sort((a, b) => b[1] - a[1])[0];
      if (p && p[1] > 0) { usados.add(p[0]); metCol.push({ n: m, pedido: p[0] }); } else metCol.push({ n: m, pedido: { titulo: m.replace(/_/g, ' '), desc: '' } });
    }
    // el nombre sale del pedido sin las palabras vacías, salvo «por» («cantidad_equipajes_por_destino»)
    const RELLENO = /^(diferentes|distint[oa]s|existentes|sin|repetir\w*|repetid[oa]s|repeticiones|unic[oa]s|algun[oa]?s?)$/;
    const nombreDe = t => bajo(t).replace(/\s*\([^)]*\)/g, ' ').replace(/,.*$/, '').replace(/\b(?:cuy[oa]s?|que\s+tengan?|con)\s+[a-z]+\s+(?:esta|este|sea|se\s+encuentra|se\s+encuentre)\s+entre\b.*$/, 'entre')
      .replace(/\s+(?:recibid[oa]s?|pasad[oa]s?|dad[oa]s?)\s+(?:como|por)\s+parametros?.*$/, '').replace(/\bentre\s+dos\s+[a-z]+.*$/, 'entre').replace(/[;:]/g, ' ').replace(/\s+(?:por|de|entre|en)\s+tod[oa]s\s+(?:l[oa]s\s+)?[a-z]+\s*$/, '').replace(/^cuant[oa]s\s+/, 'cantidad de ').replace(/^hay\s+/, 'existe ')
      .split(/\s+/).filter(w => w && (w === 'por' || !VACIAS.has(w)) && !RELLENO.test(w)).slice(0, 6).join(' ');
    for (const p of pedidos) if (!usados.has(p)) metCol.push({ n: snake(nombreDe(p.titulo)), pedido: p, sinTest: true });
    // qué hace cada uno
    const metodoCalc = nombresMet.filter(m => !/^(es|esta|tiene|puede)$/.test(palabrasDe(m)[0]) && !/^tipo$/.test(m) && !subsN.some(sb => ((metodosEnt[sb] || {})[m] || [])[0] && metodosEnt[sb][m][0].t === 'accion'));
    const calcDe = frase => { const f = bajo(frase); return metodoCalc.find(m => palabrasDe(m).some(w => w.length > 3 && f.includes(singular(w).slice(0, 6)))) || (/(total|suma|recaud|import|gast|alquiler|ganancia)/.test(f) ? metodoCalc[0] : null); };
    // (una palabra corta, como «ave» o «bus», tiene que estar entera: «algún ave», no «avenida»)
    const subDe = frase => subsN.find(n => distintivas(n).some(fm => fm.length >= 4 ? new RegExp('(^|[^a-z])' + fm).test(bajo(frase)) : fm.length === 3 && new RegExp('(^|[^a-z])' + fm + '(s|es)?(?![a-z])').test(bajo(frase))));
    // «la suma de los importes de las consultas» es el dato importe; «el promedio de los importes a cobrar», el método
    const deClases = new Set(subsN.concat(componentes, [baseN]).flatMap(n => palabrasDe(n).concat(palabrasDe(n).map(plural))));
    const tocan = (ws, cw) => cw.filter(w => !VACIAS.has(w)).filter(w => ws.some(x => x === w || mismaPal(x, w) || w.length >= 5 && x.startsWith(w.slice(0, 5)))).length;
    function queCuenta(frase, sub) {
      const ws = bajo(frase).split(/[^a-z0-9]+/).filter(w => w && !VACIAS.has(w) && !deClases.has(w));
      let mejor = null, pm = 0;
      for (const m of metodoCalc) { const p = tocan(ws, palabrasDe(m)); if (p > pm) { pm = p; mejor = MET(m); } }
      for (const c of todosCampos(sub || subsN[0]).filter(c => c.tipo === 'int' || c.tipo === 'float')) {
        const p = Math.max(tocan(ws, palabrasDe(c.n)), tocan(ws, bajo(c.etiqueta || '').split(/[^a-z0-9]+/)));
        const todas = palabrasDe(c.n).filter(w => !VACIAS.has(w)).length;
        if (p > pm && (p >= 2 || p === todas && tocan(ws, palabrasDe(c.n)) === todas)) { pm = p; mejor = C(c.n); }
      }
      return mejor;
    }
    const booleanos = nombresMet.filter(m => /^(es|esta|tiene|puede)$/.test(palabrasDe(m)[0]));
    // «los envíos a Córdoba», «con destino Salta», «que no sean de Rosario»: un valor que está en el CSV filtra por ese dato
    const filasCsv = lineasCsv.slice(conEncabezado ? 1 : 0).map(l => l.split(sep).map(x => x.trim()));
    const escRe = x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    function igualdades(fd, sub) {
      const out = [];
      for (const c of todosCampos(sub || subsN[0]).filter(c => c.tipo === 'str' && c.col != null)) {
        const vs = [...new Set(filasCsv.map(d => d[c.col]).filter(x => x && x.length >= 3 && !/^-?\d/.test(x)))];
        if (vs.length < 2) continue;
        for (const v of vs.sort((a, b) => b.length - a.length)) {
          const bv = bajo(v);
          if (VACIAS.has(bv) || palabrasDe(c.n).includes(bv) || out.some(o => o.n === c.n)) continue;
          const m = fd.match(new RegExp('(^|[^a-z0-9])' + escRe(bv) + '(?![a-z0-9])'));
          if (!m) continue;
          const antes = fd.slice(Math.max(0, m.index - 30), m.index + m[1].length);
          out.push({ t: 'igual', n: c.n, v, neg: /\b(?:no|distint[oa]s?|excepto|salvo|menos)\b[^,.]*$/.test(antes) });
        }
      }
      return out;
    }
    // «la ciudad con más envíos»: lo que se cuenta son los mismos objetos de la lista
    const nombraItems = t => { const w = (t || '').split(' ')[0]; return palabrasDe(baseN).concat(subsN.flatMap(palabrasDe), palabrasDe(listaN)).some(x => x.length >= 4 && mismaPal(x, w)); };

    // ── un contenedor con reglas («el camión»): subir y bajar con validaciones, estados, condiciones y el listado.
    // Sale de las viñetas de los requerimientos: cada viñeta principal con las de abajo («Bajar una carga del camión.» +
    // «Siempre que el camión se encuentre disponible…»)
    const bloquesReq = [];
    {
      let act = null, blanco = false;
      for (const l0 of texto.split('\n')) {
        const l = l0.trim(), m = l.match(/^([-*•●])\s+(.*)$/);
        if (m) {
          const conector = /^(siempre|considerar|si\b|y\b|teniendo|solo|solamente|cuando|que\b|en\s+caso|salvo|excepto|mientras|o\b|siendo)/i.test(m[2]);
          const debajo = /^\s{2,}/.test(l0) || (m[1] === '•' && bloquesReq.some(b => b.v === '●'));
          if (act && (debajo || conector) && m[1] !== '●') act.txt += ' ' + m[2];
          else { act = { txt: m[2], v: m[1] }; bloquesReq.push(act); }
          blanco = false;
        } else if (!l) blanco = true;
        else if (act && !blanco) act.txt += ' ' + l;
        else act = null;
      }
    }
    // un requerimiento que pregunta («Saber si el envío es gratis, que es cuando…»)
    const esPregunta = b => /^(?:saber|indicar|determinar|verificar|consultar)\s+si\b/.test(b) || /\bque\s+es\s+cuando\b/.test(b);
    const bloqueDe = m => {
      const ws = palabrasDe(m).filter(w => !VACIAS.has(w) && w.length >= 3);
      let mejor = null, pm = 0;
      for (const b of bloquesReq) {
        const bw = bajo(b.txt).split(/[^a-z0-9]+/);
        const p = ws.filter(w => bw.some(x => x === w || mismaPal(x, w) || (w.length >= 5 && x.startsWith(w.slice(0, 5))))).length;
        if (p > pm) { pm = p; mejor = b; }
      }
      return mejor ? bajo(mejor.txt).replace(/\s+/g, ' ') : '';
    };
    // el texto original (con tildes) de algo que se buscó sin tildes
    const delTexto = fr => { const m = tb.match(new RegExp('(^|[^a-z])(' + fr.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![a-z])')); return m ? texto.substr(m.index + m[1].length, fr.length) : fr; };
    // los estados: los que el test usa como constantes (Camion.DISPONIBLE) o los que nombra el enunciado («puede: estar
    // disponible para la carga…, estar en reparación, o estar de viaje»); el primero que nombra es el del principio
    const cont = (() => {
      if (!col) return null;
      const conObjeto = m => col.metodos[m] && col.metodos[m].llamadas.some(l => l.args.some(x => x && !/^(num|str|bool|none)$/.test(x.k)));
      const quitarN = (col.quita && metCol.some(mc => mc.n === col.quita) ? col.quita : null) || metCol.map(mc => mc.n).find(m => TestLee.QUITA.test(m) && conObjeto(m)) || null;
      const siguienteN = metCol.map(mc => mc.n).find(m => /siguiente|proxim|^atender|^desencolar|^despachar/.test(m) && /\b(?:saca|toma|quita|atiende)\s+(?:al?\s+)?(?:el|la)\s+primer[oa]\b/.test(bloqueDe(m)));
      const creaVarios = Object.keys(T.mainUsa || {}).some(f => /^(crear|armar|generar)_/.test(f) && palabrasDe(f).some(w => mismaPal(w, plural(snake(colectorN)))));
      const consts = new Set();
      for (const a of T.asserts) for (const x of [a.a, a.b]) if (x && x.k === 'sym' && x.op === 'attrClase' && x.clase === colectorN && /^[A-Z][A-Z0-9_]*$/.test(x.n)) consts.add(x.n);
      const nombrados = [...tb.matchAll(/\bestar\s+(?:(?:en|de|a)\s+)?([a-z]{4,})/g)].map(m => m[1]);
      const raiz = w => bajo(w).replace(/_/g, ' ').split(' ').pop().slice(0, 5);
      const IRREG = [['abiert', 'abr'], ['cubiert', 'cubr'], ['puest', 'pon'], ['vuelt', 'volv'], ['hech', 'hac'], ['muert', 'mor'], ['escrit', 'escrib']];
      // la raíz de un verbo o un adjetivo: sin la terminación («abrir», «abre» → abr; «cierra», «cerrado» → cerr)
      const raizV = w0 => { const w = bajo(w0); for (const [a, b] of IRREG) if (w.startsWith(a)) return b; const x = w.replace(/ie/, 'e').replace(/ue/, 'o'), y = x.replace(/(ado|ada|ido|ida|ar|er|ir|an|en|a|e|o)$/, ''); return (y.length >= 3 ? y : x).slice(0, 4); };
      const mismaRaiz = (a, b) => { const x = raizV(a), y = raizV(b); return x.length >= 3 && y.length >= 3 && (x.startsWith(y) || y.startsWith(x)); };
      const enEstar = [...tb.matchAll(/\bestar\s+((?:en|de|a)\s+)?([a-z]{4,})/g)];
      const estados = (consts.size ? [...consts] : [...new Set(nombrados)].map(w => w.toUpperCase())).map(k => {
        const kw = bajo(k).replace(/_/g, ' ').split(' ').pop();
        const m0 = enEstar.find(m => mismaRaiz(m[2], kw)), m = m0 || tb.match(new RegExp('\\b(?:(en|de|a)\\s+)?(' + raiz(k) + '[a-z]*)'));
        const label = m ? delTexto(m0 ? m[0].replace(/^estar\s+/, '') : m[0]) : bajo(k).replace(/_/g, ' ');
        return { k, r: raiz(k), w: m ? m[m.length - 1] : kw, label, pos: m ? m.index : 1e9 };
      });
      // las frases de los cambios de estado («Cambiar el estado …: Se cierra, Se abre, Parte en tránsito, Llega a destino»)
      const bEst = bloquesReq.map(b => bajo(b.txt)).find(t => /\bestado\b[^:]*:/.test(t));
      // (lo que sigue a una coma y pone una condición es del mismo cambio: «Se cancela, solo si todavía no fue enviado»)
      const frasesEst = bEst ? bEst.split(':').slice(1).join(':').split(/,|\s+o\s+|\.\s*$/).map(x => x.trim().replace(/^(?:o|y)\s+/, '')).filter(Boolean)
        .reduce((a, x) => { if (a.length && /^(?:solo|solamente|unicamente|siempre\s+que|si|cuando|mientras|salvo|excepto)\b/.test(x)) a[a.length - 1] += ', ' + x; else a.push(x); return a; }, []) : [];
      const SALE = w => /^(sal(e|io|ir|ida)|termin|finaliz|vuelv|vuelt|regres|libera|llega|desocup)/.test(w) || (w.startsWith('des') && estados.some(x => mismaRaiz(w.slice(3), x.w)));
      const transiciones = {}, fraseDeT = {}, origenDe = {};
      for (const mc of metCol) {
        const ws = palabrasDe(mc.n);
        if (mc.n === quitarN || /^(listo|lista|puede|esta|es|tiene|hay|lleno|llena|vacio|vacia|completo|completa)$/.test(ws[0]) || (col.metodos[mc.n] && col.metodos[mc.n].llamadas.some(l => l.args.length))) continue;
        if (esPregunta(bloqueDe(mc.n)) || /^(vaciar|limpiar|conocer|obtener|calcular|cantidad|total)$/.test(ws[0])) continue;
        // la frase del enunciado que corresponde al método («partir» → «parte en tránsito»)
        const ptsF = p => ws.reduce((t, w, j) => t + (w.length >= 4 && p.split(' ').some(x => x.length >= 4 && mismaRaiz(w, x)) ? (j ? 1 : 2) : 0), 0);
        const iF = frasesEst.reduce((mj, p, j) => ptsF(p) > (mj < 0 ? 0 : ptsF(frasesEst[mj])) ? j : mj, -1);
        const W = ws.concat(iF >= 0 ? frasesEst[iF].split(/,\s*(?=solo|solamente|unicamente|siempre|si\b|cuando|mientras|salvo|excepto)/)[0].split(' ') : []);
        const aDonde = iF >= 0 && frasesEst[iF].match(/\b(?:pasa|pasar|queda|quedar|vuelve|volver|entra|entrar)\s+(?:a\s+estar\s+|al?\s+(?:estado\s+(?:de\s+)?)?|en\s+)(?:en\s+|de\s+)?([a-z]{4,})/);
        const dest = aDonde && estados.find(x => mismaRaiz(aDonde[1], x.w));
        if (dest) {
          transiciones[mc.n] = dest.k; fraseDeT[mc.n] = iF;
          const ori = estados.find(x => x !== dest && W.some(w => w.length >= 4 && !VACIAS.has(w) && mismaRaiz(w, x.w)));
          if (ori) origenDe[mc.n] = ori.k;
          continue;
        }
        if (W.some(SALE)) { transiciones[mc.n] = '__inicial__'; fraseDeT[mc.n] = iF; continue; }
        const e = estados.find(x => W.some(w => w.length >= 3 && !VACIAS.has(w) && mismaRaiz(w, x.w)));
        if (e && (iF >= 0 || ws.length === 1 || /^(a|en|de|pasa|paso|poner|enviar|mandar|entra|entro|ir|va|queda|quedo|se|lo|la)$/.test(ws[0]))) { transiciones[mc.n] = e.k; fraseDeT[mc.n] = iF; }
      }
      if (!quitarN && !Object.keys(transiciones).length && !siguienteN && !creaVarios) return null;
      const inicial = estados.slice().sort((a, b) => a.pos - b.pos)[0] || null;
      // «estar disponible para la carga»: para subir algo, tiene que estar en ese estado
      const bw = palabrasDe(baseN).map(singular).join('|');
      const paraCargar = estados.find(e => new RegExp('\\b' + e.r + '[a-z]*\\s+para\\s+(?:la\\s+|el\\s+|las\\s+|los\\s+|ser\\s+)?(?:carga\\w*|subir|recib\\w*|guard\\w*|agreg\\w*|almacen\\w*|ingres\\w*|aloj\\w*|conten\\w*|' + bw + ')').test(tb));
      // volver al estado del principio exige estar en el que se sale: «salió de reparación» (en reparación), «de regreso» (de viaje)
      const desde = { ...origenDe }, salidas = Object.keys(transiciones).filter(k => transiciones[k] === '__inicial__');
      const deFrase = i => Object.keys(transiciones).find(k => fraseDeT[k] === i);
      for (const k of salidas) { const e = estados.find(x => x !== inicial && palabrasDe(k).concat(fraseDeT[k] >= 0 ? frasesEst[fraseDeT[k]].split(' ') : []).some(w => w.length >= 4 && mismaRaiz(w, x.w))); if (e) desde[k] = e.k; }
      // si no nombra de dónde sale: del estado del cambio anterior en la lista («Parte en tránsito, Llega a destino»)
      for (const k of salidas) if (!desde[k] && fraseDeT[k] > 0) { const ant = deFrase(fraseDeT[k] - 1); if (ant && transiciones[ant] !== '__inicial__' && transiciones[ant] !== (inicial && inicial.k)) desde[k] = transiciones[ant]; }
      for (const k of salidas) if (!desde[k]) { const libres = estados.filter(x => x !== inicial && !Object.values(desde).includes(x.k)); if (libres.length === 1) desde[k] = libres[0].k; }
      // volver al del principio sin ser una salida («Se cierra, Se abre»): desde el del cambio anterior
      for (const k of Object.keys(transiciones)) if (inicial && transiciones[k] === inicial.k && fraseDeT[k] > 0 && !desde[k]) {
        const prev = [];
        for (let i = fraseDeT[k] - 1; i >= 0; i--) { const ant = deFrase(i); if (!ant || !transiciones[ant] || transiciones[ant] === '__inicial__' || transiciones[ant] === inicial.k) break; prev.unshift(transiciones[ant]); }
        if (prev.length === 1) desde[k] = prev[0]; else if (prev.length > 1) desde[k] = [...new Set(prev)];
      }
      for (const k of Object.keys(transiciones)) if (transiciones[k] === '__inicial__') transiciones[k] = inicial ? inicial.k : null;
      const orden = estados.slice().sort((a, b) => a.pos - b.pos);
      for (const k of Object.keys(transiciones)) {
        const fr = fraseDeT[k] >= 0 ? frasesEst[fraseDeT[k]] : '';
        const siEsta = fr.match(/\bsolo\s+si\s+(?:esta|se\s+encuentra|sigue)\s+(?:en\s+|de\s+)?([a-z]+)/);
        const eS = siEsta && estados.find(x => mismaRaiz(siEsta[1], x.w));
        if (eS) { desde[k] = eS.k; continue; }
        const noFue = fr.match(/\bsolo\s+si\s+(?:todavia\s+|aun\s+)?no\s+(?:fue|esta|ha\s+sido|se\s+\w+)\s+([a-z]+)/);
        const e = noFue && estados.find(x => mismaRaiz(noFue[1], x.w));
        if (e) desde[k] = orden.slice(0, orden.indexOf(e)).filter(x => x.k !== transiciones[k]).map(x => x.k);
      }
      // el ciclo en orden («puede estar abierto, pagado, enviado o entregado» y «Se paga, Se envía, Se entrega»): cada cambio
      // sale del estado de antes en esa lista
      const porFrase = Object.keys(transiciones).filter(k => fraseDeT[k] >= 0).sort((a, b) => fraseDeT[a] - fraseDeT[b]);
      if (!porFrase.some(k => inicial && transiciones[k] === inicial.k)) porFrase.forEach((k, j) => {
        if (desde[k]) return;
        const i = orden.findIndex(x => x.k === transiciones[k]);
        const antes = j ? orden.findIndex(x => x.k === transiciones[porFrase[j - 1]]) : 0;
        if (i > 0 && (j ? antes === i - 1 : i === 1 && orden[0] === inicial)) desde[k] = orden[i - 1].k;
      });
      const attrEstado = [...col.attrsLeidos].find(a => /estado|situacion|condicion/.test(a)) || 'estado';
      return { quitarN, siguienteN, estados: estados.filter(e => e.k), inicial: inicial && inicial.k, transiciones, attrEstado, paraCargar: paraCargar ? paraCargar.k : null, desde, mismaRaiz };
    })();
    if (cont) {
      const mismaRaizE = (w, e) => cont.mismaRaiz(w, e.w);
      // lo que mide cada carga (el método de la base: peso) y lo que suma el contenedor de eso (peso_cargas)
      const listaW = palabrasDe(listaN).map(singular);
      const esDeLista = w => listaW.includes(singular(w));
      const medidaExp = b => metodoCalc.find(m => palabrasDe(m).some(w => new RegExp('\\b' + w.slice(0, 4)).test(b))) || null;
      const medida = b => medidaExp(b) || metodoCalc[0] || null;
      for (const mc of metCol) {
        const ws = palabrasDe(mc.n), b = bloqueDe(mc.n);
        const llam = (col.metodos[mc.n] || { llamadas: [] }).llamadas, prim = llam.length && llam.every(l => l.args.length && l.args.every(x => x && /^(num|str|bool)$/.test(x.k)));
        const nums = prim && llam.every(l => l.args.every(x => x.k === 'num'));
        const deItem = w => campoDe(w, subsN[0] || baseN) || campoDe(w, baseN);
        if (mc.n === cont.quitarN) mc.especial = 'quitar';
        else if (mc.n === cont.siguienteN) {
          // «saca el primero de la cola, descuenta sus páginas de las hojas de la impresora y lo devuelve»
          mc.especial = 'siguiente';
          const ds = b.match(/\b(?:descuenta|resta|consume|gasta|usa)\s+(?:sus|su|las|los)\s+([a-z]+)\s+(?:de|del)\s+(?:las|los|la|el)\s+([a-z]+)/);
          const ci = ds && deItem(ds[1]), cc = ds && campoDe(ds[2], colectorN, ['int', 'float']);
          mc.consume = ci && cc ? { item: ci.n, campo: cc.n, valida: /\bsi\s+no\s+(?:hay|alcanza|tiene)/.test(b) } : null;
        }
        else if (prim && !nums && TestLee.QUITA.test(mc.n)) {
          // «Cancelar los trabajos de un usuario: saca de la cola todos los trabajos de ese usuario»
          const dq = b.match(/\btod[oa]s\s+l[oa]s\s+[a-z]+\s+(?:de|del|con)\s+(?:es[ea]\s+|un[oa]?\s+|el\s+|la\s+)?([a-z]+)/) || b.match(/\bde\s+(?:es[ea]|un[oa]?)\s+([a-z]+)/);
          const cq = dq && deItem(dq[1]);
          if (cq) { mc.especial = 'quitarPor'; mc.campo = cq.n; mc.params = [cq.n]; }
        }
        else if (nums && /\b(?:suma|agrega|aumenta|carga|resta|descuenta|quita)\w*\s+[a-z]+\s+(?:a|al|en|de|del)\s+(?:la|el)\s+/.test(b)) {
          // «Cargar hojas en la bandeja: suma hojas a la impresora»
          const ac = b.match(/\b(suma|agrega|aumenta|carga|resta|descuenta|quita)\w*\s+([a-z]+)\s+(?:a|al|en|de|del)\s+(?:la|el)\s+/), cc = ac && campoDe(ac[2], colectorN, ['int', 'float']);
          if (cc) { mc.especial = 'accion'; mc.ir = { t: 'accion', campo: cc.n, op: /resta|descuenta|quita/.test(ac[1]) ? '-' : '+', param: 'cantidad', exc: 'ValueError' }; mc.params = ['cantidad']; }
        }
        else if (cont.transiciones[mc.n]) { mc.especial = 'estado'; mc.estado = cont.transiciones[mc.n]; mc.desde = cont.desde[mc.n] || null; }
        else if (/^(esta|es)$/.test(ws[0]) && ws.length === 2 && cont.estados.some(e => mismaRaizE(ws[1], e))) { mc.especial = 'condicion'; mc.conds = [{ t: 'estado', k: cont.estados.find(e => mismaRaizE(ws[1], e)).k }]; }
        else if ((ws.length === 1 && ws[0] === 'total' || /^(recaudacion|facturacion|ingresos?|ganancias?|monto|importe|cobrado|recaudado|facturado)$/.test(ws[0]) && ws.slice(1).every(w => VACIAS.has(w) || esDeLista(w) || /^total$/.test(w))) && metodoCalc.length) {
          const it = metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0]; mc.especial = 'suma'; mc.item = it; mc.expr = MET(it);
        }
        else if (/^(cantidad|cant|numero|total)$/.test(ws[0]) && ws.slice(1).every(w => VACIAS.has(w) || esDeLista(w) || /^(pendientes?|cargad[oa]s|vendid[oa]s|guardad[oa]s|actuales|en|cola|espera|adentro)$/.test(w))) mc.especial = 'cuenta';
        else if (/\bes\s+la\s+suma\s+de\b/.test(b) && (() => { const sm = b.match(/\b(?:es\s+)?la\s+suma\s+de\s+(?:los|las|el|la)?\s*([a-z ]+?)\s+de\s+(?:los|las|todos|tod[oa]s)\b/); const it = sm && metodoCalc.find(m => palabrasDe(m).filter(w => !VACIAS.has(w)).every(w => sm[1].split(' ').some(x => mismaPal(x, w)))); if (it && !ws.some(w => /^cantidad$/.test(w))) { mc.especial = 'suma'; mc.item = it; mc.expr = MET(it); return true; } return false; })()) { /* «el tiempo de espera, que es la suma de los tiempos de impresión de los trabajos» */ }
        else if (metodoCalc.some(m => mc.n === m || mc.n.startsWith(m + '_') && palabrasDe(mc.n.slice(m.length + 1)).every(w => VACIAS.has(w) || esDeLista(w) || /^total$/.test(w)))) {
          // «peso_cargas», «tiempo_impresion_trabajos»: la suma de lo que mide cada cosa
          const it = metodoCalc.filter(m => mc.n === m || mc.n.startsWith(m + '_')).sort((a, b) => b.length - a.length)[0]; mc.especial = 'suma'; mc.item = it; mc.expr = MET(it);
        }
        else if (metodoCalc.includes(ws[0]) && ws.slice(1).every(w => VACIAS.has(w) || esDeLista(w) || /^total$/.test(w))) { mc.especial = 'suma'; mc.item = ws[0]; mc.expr = MET(ws[0]); }
        else if (ws.some(esDeLista) && ws.some(w => /^(orden|ordenad|listado|lista|detalle|texto|str|mostrar|imprimir|contenid)/.test(w))) mc.especial = 'listado';
        // «Vaciar el pedido (quitar todos los productos), solo si está abierto»
        else if (/^(vaciar|limpiar)$/.test(ws[0]) || /^(quitar|sacar|eliminar|borrar)$/.test(ws[0]) && /^tod[oa]s$/.test(ws[1] || '')) {
          mc.especial = 'vaciar';
          const ce = b.match(/\b(?:solo|unicamente|solamente|siempre\s+que|mientras)\b[^.]*?\b(?:esta|este|se\s+encuentr[ae])\b[^.]*/);
          mc.estados = ce ? cont.estados.filter(e => new RegExp('\\b' + e.r).test(ce[0])).map(e => e.k) : [];
        }
        // «Conocer el producto más caro del pedido», «la carga más pesada»: el elemento que más tiene
        else if (/\bmas\s+(car[oa]|barat[oa]|pesad[oa]|livian[oa]|grande|chic[oa]|larg[oa]|cort[oa])|\b(?:mayor|menor)\s+(?:precio|peso|importe|valor|costo)/.test(b) && ws.some(esDeLista)) {
          mc.especial = /\bmas\s+(barat|livian|chic|cort)|\bmenor\b/.test(b) ? 'min' : 'max';
          mc.item = /\b(pesad|livian|peso)/.test(b) ? (metodoCalc.find(m => /peso/.test(m)) || medida(b)) : (metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0]);
        }
        else if (/^(listo|lista|puede|esta|es|tiene|hay|lleno|llena|vacio|vacia|completo|completa)$/.test(ws[0]) || esPregunta(b)) {
          mc.especial = 'condicion';
          const conds = [];
          for (const e of cont.estados) if (new RegExp('\\b' + e.r).test(b) && !/\bestado\b/.test(e.k.toLowerCase())) conds.push({ t: 'estado', k: e.k, neg: new RegExp('\\bno\\s+(?:este|esta|se\\s+encuentre)?\\s*(?:en\\s+|de\\s+)?' + e.r).test(b) });
          for (const m of b.matchAll(/(al\s+menos|como\s+minimo|igual\s+o\s+mayor|mayor\s+o\s+igual|mas\s+de|mayor\s+(?:a|que)|supera\w*|menos\s+de|menor\s+(?:a|que)|como\s+maximo|hasta)\s+(?:a\s+|al\s+|del?\s+|un\s+|el\s+|los\s+|las\s+)?\$?\s*(\d+(?:[.,]\d{3})*(?:[.,]\d+)?)\s*(%|por\s*ciento)?(?:\s+(?:de|del)\s+(?:su|sus|la|el|los|las)?\s*([a-z ]+?))?(?=[.,;]|$|\s+y\s)/g)) {
            const op = /al\s+menos|como\s+minimo|igual\s+o\s+mayor|mayor\s+o\s+igual/.test(m[1]) ? '>=' : /mas\s+de|mayor|supera/.test(m[1]) ? '>' : /como\s+maximo|hasta/.test(m[1]) ? '<=' : '<';
            const antes = b.slice(Math.max(0, m.index - 80), m.index);
            const campo = m[4] ? campoDe(m[4], colectorN, ['int', 'float']) : null;
            const porCant = !m[3] && /\bcantidad\b|\bcuant/.test(antes) || (!m[3] && !campo && listaW.some(w => new RegExp('\\b' + w).test(b.slice(m.index, m.index + 60))));
            const mide = medidaExp(antes.split(/\bque\s+es\b|\bcuando\b/).pop()) || (/\b(?:total|importe|monto|precio|costo|valor|peso|recaud\w*|gast\w*)\b/.test(antes.split(/\bque\s+es\b|\bcuando\b/).pop()) ? metodoCalc.find(x => PLATA.test(x)) || metodoCalc[0] : null);
            conds.push({ t: 'umbral', op, v: num(m[2]), pct: !!m[3], campo: campo && campo.n, item: porCant || !mide && (m[3] || campo) ? null : mide || medida(antes) });
          }
          mc.conds = conds;
        }
        if (mc.especial) { mc.bloque = b; mc.tipo = mc.especial; }
      }
      // subir: que sea del tipo de la base y, si el enunciado lo dice («no se puede saturar un camión con más peso de lo
      // que su carga máxima permite»), que no pase el máximo
      const bAg = bloqueDe(agregarN);
      cont.agregar = { tipo: true };
      const lim = bAg.match(/(?:no|nunca|jamas)\s+(?:se\s+)?(?:puede|debe|pueda|deba|podra|permite)[^.]*?\b(satur|super|exced|sobrepas|pasar|mas)\w*[^.]*/);
      if (lim) {
        lim[0] = (bAg.slice(0, lim.index).split(/[.;]\s*/).pop() + ' ' + lim[0]).trim();
        const c = campoDe(lim[0], colectorN, ['int', 'float']);
        // (si no nombra qué se mide ni las cosas que se cuentan, es lo que mide cada una: «no se puede superar la capacidad máxima» → el peso)
        const sinDato = c ? lim[0].replace(new RegExp('\\b' + palabrasDe(c.n).join('\\s+'), 'g'), ' ') : lim[0];
        const porCant = !medidaExp(lim[0]) && (listaW.some(w => new RegExp('\\b' + w.slice(0, 5)).test(sinDato)) || /\bcantidad\b/.test(sinDato));
        const item = porCant ? null : medidaExp(lim[0]) || (/\b(?:total|importe|monto|costo|precio|valor|gasto|plata)\b/.test(lim[0]) ? metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0] : null) || medida(lim[0]);
        const fr = palabrasDe(c ? c.n : '').join(' ');
        if (c && porCant) cont.agregar.limite = { campo: c.n, item: null, porCant: true, etiqueta: (/a$/.test(palabrasDe(c.n)[0]) ? 'la ' : 'el ') + delTexto(fr) };
        else if (c && item) cont.agregar.limite = { campo: c.n, item, suma: (metCol.find(mc => mc.especial === 'suma' && mc.item === item) || {}).n || null, etiqueta: (/a$/.test(palabrasDe(c.n)[0]) ? 'la ' : 'el ') + delTexto(fr) };
      }
      const condEst = bAg.match(/\b(?:solo|unicamente|solamente|siempre\s+que|mientras)\b[^.]*?\b(?:esta|este|se\s+encuentr[ae]|sea)\b[^.]*/);
      if (condEst && !cont.paraCargar) cont.agregar.estados = cont.estados.filter(e => new RegExp('\\b' + e.r).test(condEst[0])).map(e => e.k);
      // bajar: «siempre que el camión se encuentre disponible … y que la carga se encuentre presente dentro de él»
      if (cont.quitarN) {
        const bq = bloqueDe(cont.quitarN);
        cont.quitar = { estados: cont.estados.filter(e => new RegExp('\\b' + e.r).test(bq)).map(e => e.k) };
      }
      // cuántos contenedores arma la función que los crea (los del ejemplo)
      const nCrear = T.asserts.map(a => a.a && a.a.k === 'sym' && a.a.op === 'len' && a.a.a && a.a.a.op === 'modcall' && /^(crear|armar|generar)/.test(a.a.a.n) && a.b && a.b.k === 'num' ? a.b.v : null).find(x => x != null);
      cont.cuantos = nCrear || 3;
      cont.ejemplo = (col.ctores[0] || { args: [] }).args;
      const art = w => /a$/.test(w) ? 'una' : 'un';
      cont.base = `${art(palabrasDe(baseN)[0])} ${delTexto(palabrasDe(baseN).join(' '))}`;
      cont.colector = `${/a$/.test(palabrasDe(colectorN)[0]) ? 'la' : 'el'} ${delTexto(palabrasDe(colectorN).join(' '))}`;
      cont.labels = Object.fromEntries(cont.estados.map(e => [e.k, e.label]));
    }
    for (const mc of metCol) {
      if (mc.especial) continue;
      const enDias = t => t.replace(/\b(?:de\s+)?una\s+semana\b/g, ' de 7 dias').replace(/\b(?:de\s+)?dos\s+semanas\b/g, ' de 14 dias').replace(/\b(?:de\s+)?un\s+mes\b/g, ' de 30 dias').replace(/\b(?:de\s+)?una\s+quincena\b/g, ' de 15 dias').replace(/\b(?:de\s+)?un\s+ano\b/g, ' de 365 dias').replace(/\bmas\s+de\s+de\b/g, 'mas de').replace(/\s+/g, ' ');
      const f = enDias(bajo(mc.pedido.titulo + ': ' + mc.pedido.desc)), fd = enDias(bajo(mc.pedido.desc || mc.pedido.titulo));
      const filtro = [];
      const s = subDe(fd);
      if (s && !/cualquier tipo/.test(fd)) filtro.push({ t: 'es', n: s });
      // condiciones: «de más de 150 metros cuadrados», «más de 2 dormitorios», «que posean pileta», «gasto total de más de $10.000»
      for (const m of fd.matchAll(new RegExp('(?:([a-z ]{3,30}?)\\s+de\\s+)?(mas|menos)\\s+de\\s+' + NUMRE + '\\s*([a-z]+(?:\\s+[a-z]+)?)?', 'g'))) {
        const v = num(m[3]), op = m[2] === 'mas' ? '>' : '<';
        if (m[4] && /^(?:caracter|letra)/.test(m[4])) { const cs = todosCampos(s || subsN[0]).find(c => c.tipo === 'str' && /texto|mensaje|contenido|cuerpo|descripcion/.test(c.n)); if (cs) { filtro.push({ t: 'cmp', op, e: { t: 'len', n: cs.n }, v }); continue; } }
        // («con más de 10 días de atraso»: lo que sigue a la unidad también nombra lo que se cuenta)
        const tras = (fd.slice(m.index + m[0].length).match(/^\s*(?:del?\s+)?([a-z]+)/) || [])[1] || '';
        const cerca = (m[4] || '') + ' ' + tras + ' ' + (m[1] || '');
        const met = metodoCalc.find(mm => palabrasDe(mm).every(w => cerca.includes(w.slice(0, 5))));
        let c = null;
        if (!met) {
          const n0 = s || subsN[0], T2 = ['int', 'float'], unidad = m[4] && /^(metros|cuadrados|m2|pesos)$/.test(m[4].split(' ')[0]);
          c = campoDe(m[4] && !unidad ? m[4] : (m[4] || '') + ' ' + (m[1] || ''), n0, T2) || (m[4] ? deUnidad(m[4].split(' ')[0], n0) : null);
          // «consumo de más de 500 kWh»: si lo de antes nombra un campo tanto como la unidad de después (kWh → precio_kwh), es lo de antes
          if (m[1] && m[4] && !unidad) { const cA = campoDe(m[1], n0, T2); if (cA && cA !== c && puntosCampo(m[1], cA) >= puntosCampo(m[4], c || cA)) c = cA; }
        }
        // («paquetes de menos de $500.000»: con $ y sin otro dato que se nombre, es lo que se paga)
        const plata = !met && !c && /\$/.test(m[0]) && metodoCalc.length ? metodoCalc.find(mm => PLATA.test(mm)) || metodoCalc[0] : null;
        if (met) filtro.push({ t: 'cmp', op, e: MET(met), v });
        else if (c) filtro.push({ t: 'cmp', op, e: C(c.n), v });
        else if (plata) filtro.push({ t: 'cmp', op, e: MET(plata), v });
      }
      // «con un precio entre $1.000.000 y $3.000.000, inclusive», «de entre 3 y 7 noches»: los dos extremos (incluidos, salvo que diga que no)
      for (const m of fd.matchAll(new RegExp('(?:^|[^a-z])(?:(?:con|de|cuyo|cuya)\\s+(?:un\\s+|una\\s+|el\\s+|la\\s+)?([a-z][a-z ]{1,30}?)\\s+)?(?:se\\s+encuentre\\s+|este\\s+|sea\\s+|de\\s+)?entre\\s+' + NUMRE + '\\s*([a-z]+)?\\s+y\\s+' + NUMRE + '\\s*([a-z]+)?', 'g'))) {
        const antes = (m[1] || '').trim(), uni = m[3] || m[5] || '', a = num(m[2]), b = num(m[4]);
        const met = antes ? metodoCalc.find(mm => palabrasDe(mm).every(w => antes.includes(w.slice(0, 5)))) : null;
        const c = met ? null : (antes ? campoDe(antes, s || subsN[0], ['int', 'float']) : null) || (uni ? campoDe(uni, s || subsN[0], ['int', 'float']) : null);
        const e = met ? MET(met) : c ? C(c.n) : /\$/.test(m[0]) && metodoCalc.length ? MET(metodoCalc.find(mm => PLATA.test(mm)) || metodoCalc[0]) : null;
        if (!e) continue;
        const excl = /\b(?:exclusive|sin\s+incluir|excluid[oa]s?)\b/.test(fd);
        filtro.push({ t: 'cmp', op: excl ? '>' : '>=', e, v: a }, { t: 'cmp', op: excl ? '<' : '<=', e, v: b });
      }
      // «con consumo >500 kWh», «consumo mayor a 500», «importe superior a $10.000», «al menos 3 …», «como máximo 20»:
      // lo que se compara es lo que viene antes (el consumo), no la unidad de después (kWh)
      for (const m of fd.matchAll(new RegExp('(?:^|[^a-z])([a-z][a-z ]{2,40}?)\\s*(>=|<=|>|<|(?:mayor|menor|superior|inferior)(?:es)?\\s+(?:o\\s+igual(?:es)?\\s+)?(?:a|al|que)|al\\s+menos|como\\s+minimo|como\\s+maximo|hasta|(?:no\\s+)?(?:super|exced|sobrepas)(?:a|e|an|en)(?:\\s+(?:a\\s+)?(?:los|las|el|la))?)\\s*(?:de\\s+)?' + NUMRE + '\\s*([a-z]+(?:\\s+[a-z]+){0,2})?', 'g'))) {
        const t = m[2], no = /^no\s/.test(t), igual = no || /=|o\s+igual|al\s+menos|como\s+(?:minimo|maximo)|hasta/.test(t);
        const op = (!no && /^>|mayor|superior|al\s+menos|como\s+minimo|super|exced|sobrepas/.test(t) ? '>' : '<') + (igual ? '=' : ''), v = num(m[3]);
        const antes = m[1].trim();
        const met = metodoCalc.find(mm => palabrasDe(mm).every(w => antes.includes(w.slice(0, 5))));
        // si lo de antes no nombra un dato, lo de después: «al menos 500 kWh de consumo» → el consumo (no la unidad)
        const deX = ((m[4] || '').match(/\bde\s+([a-z]+)/) || [])[1];
        const c = met ? null : campoDe(antes, s || subsN[0], ['int', 'float']) || (deX ? campoDe(deX, s || subsN[0], ['int', 'float']) : null) || (m[4] ? campoDe(m[4], s || subsN[0], ['int', 'float']) : null);
        if (met) filtro.push({ t: 'cmp', op, e: MET(met), v });
        else if (c) filtro.push({ t: 'cmp', op, e: C(c.n), v });
      }
      filtro.push(...igualdades(fd, s));
      // «la cantidad de arqueros con puntaje 0», «con stock igual a 0»
      for (const m of fd.matchAll(/\bcon\s+(?:un\s+|el\s+|la\s+)?([a-z]+(?:\s+[a-z]+)?)\s+(?:igual\s+a\s+)?(\d+(?:[.,]\d+)?)(?!\d|\s*%|[.,]\d|\s*[a-z])/g)) {
        if (/^(mas|menos|mayor|menor)\b/.test(m[1])) continue;
        const q = queCuenta(m[1], s); if (q) filtro.push({ t: 'cmp', op: '==', e: q, v: num(m[2]) });
      }
      // «sin días de atraso», «sin deuda»: lo que se cuenta es 0 (o el dato es falso)
      for (const m of fd.matchAll(/\bsin\s+([a-z]+(?:\s+(?:de|del)\s+[a-z]+)?)(?=[,.;]|$|\s+(?:y|ni|que)\s)/g)) {
        const ws = m[1].split(' ').filter(w => !VACIAS.has(w));
        const mt = metodoCalc.find(mm => palabrasDe(mm).filter(w => !VACIAS.has(w)).every(w => ws.some(x => mismaPal(x, w))));
        const cb = !mt && campoDe(m[1], s || subsN[0], ['bool']), cn = !mt && !cb && campoDe(m[1], s || subsN[0], ['int', 'float']);
        if (mt && !filtro.some(x => x.e && x.e.n === mt)) filtro.push({ t: 'cmp', op: '==', e: MET(mt), v: 0 });
        else if (cb && puntosCampo(m[1], cb) >= 2) filtro.push({ t: 'no', e: C(cb.n) });
        else if (cn && puntosCampo(m[1], cn) >= 2) filtro.push({ t: 'cmp', op: '==', e: C(cn.n), v: 0 });
      }
      // «con saldo negativo», «con stock positivo»
      for (const m of fd.matchAll(/\b(?:con|de|que\s+tienen?)\s+(?:un\s+|el\s+|la\s+)?([a-z]+(?:\s+[a-z]+)?)\s+(negativ|positiv)[oa]s?\b/g)) { const c = campoDe(m[1], s || subsN[0], ['int', 'float']); if (c) filtro.push({ t: 'cmp', op: m[2] === 'negativ' ? '<' : '>', e: C(c.n), v: 0 }); }
      // «de una sola noche», «de un solo día»: igual a 1
      for (const m of fd.matchAll(/\bde\s+(?:un|una)\s+sol[oa]\s+([a-z]+)/g)) { const c = campoDe(m[1], s || subsN[0], ['int', 'float']); if (c) filtro.push({ t: 'igual', n: c.n, v: 1 }); }
      for (const oc of todosCampos(s || subsN[0]).filter(c => c.tipo === 'obj' && campos[c.clase])) for (const b of campos[oc.clase].filter(c => c.tipo === 'bool')) {
        const ws = palabrasDe(b.n).filter(w => !VACIAS.has(w) && w.length >= 4);
        const m = ws.length && fd.match(new RegExp('(\\bno\\s+(?:son\\s+|es\\s+|sean\\s+|esten\\s+)?)?\\b' + ws.map(w => singular(w).slice(0, 6)).join('[a-z]*\\s+') + '[a-z]*'));
        if (m) filtro.push(m[1] ? { t: 'no', e: { t: 'de', obj: oc.n, n: b.n } } : { t: 'met', e: { t: 'de', obj: oc.n, n: b.n } });
      }
      for (const c of todosCampos(s || subsN[0]).filter(c => c.tipo === 'bool')) {
        const ws = palabrasDe(c.n).filter(w => !VACIAS.has(w) && w.length >= 4);
        const m = ws.length && fd.match(new RegExp('(\\bno\\s+(?:son\\s+|es\\s+|sean\\s+|esten\\s+|tienen\\s+|tengan\\s+)?)?\\b' + ws.map(w => singular(w).slice(0, 6)).join('[a-z]*\\s+') + '[a-z]*'));
        if (m && !filtro.some(x => x.n === c.n || (x.e && x.e.n === c.n))) filtro.push(m[1] ? { t: 'no', e: C(c.n) } : { t: 'campo', n: c.n });
      }
      for (const m of fd.matchAll(/que\s+(?:posean|tengan|cuenten\s+con)\s+([a-z]+)/g)) { const c = campoDe(m[1], s || subsN[0], ['bool']); if (c) filtro.push({ t: 'campo', n: c.n }); }
      if (/no\s+rentable|menor\s+al\s+exigido/.test(f)) { const mb = nombresMet.find(m => /^es_/.test(m)); if (mb) filtro.push({ t: 'no', e: MET(mb) }); }
      // «para un paciente habitual»: el método que dice si lo es (esPacienteHabitual)
      for (const mb of booleanos) {
        const ws = palabrasDe(mb).slice(1).filter(w => !VACIAS.has(w));
        // la palabra tiene que estar como condición: no «el local más rentable» (eso es lo que se compara, no un filtro) ni
        // otra palabra que empieza igual («rentabilidad» es el índice, no «rentable»)
        const comoCondicion = w => [...fd.matchAll(new RegExp('(?:^|[^a-z])((?:mas|menos|muy)\\s+)?(' + escRe(w.slice(0, Math.max(4, w.length - 1))) + '[a-z]*)', 'g'))]
          .some(m => !m[1] && m[2].length <= w.length + 3);
        if (ws.length === 1 && !filtro.some(x => x.e && x.e.n === mb) && new RegExp('\\bdes' + escRe(ws[0].slice(0, Math.max(4, ws[0].length - 1)))).test(fd)) { filtro.push({ t: 'no', e: MET(mb) }); continue; }
        if (!ws.length || filtro.some(x => x.e && x.e.n === mb) || !ws.every(comoCondicion)) continue;
        const neg = new RegExp('\\bno\\s+(?:sea[n]?\\s+|es\\s+|son\\s+)?' + singular(ws.slice(-1)[0]).slice(0, 6)).test(fd);
        filtro.push(neg ? { t: 'no', e: MET(mb) } : { t: 'met', e: MET(mb) });
      }
      // «entre dos valores recibidos como parámetros»
      const np = paramsDe(mc.n) || (mc.sinTest && /\bentre\s+dos\s+(?:valores|numeros|montos|fechas|cantidades|limites)\b/.test(fd) ? 2 : mc.sinTest && /^(?:buscar|encontrar|localizar)\b.*\bpor\b/.test(bajo(mc.pedido.todo || '').replace(/^(?:[-*•]|\d+[.)])?\s*/, '')) ? 1 : 0);
      if (np >= 2 && /\bentre\b/.test(fd)) {
        const qq = (fd.match(/(?:cuyo|cuya|con)\s+([a-z ]+?)\s+(?:se\s+encuentre|este|esté|sea|quede)\w*\s+entre/) || [])[1];
        mc.params = ['minimo', 'maximo'];
        filtro.push({ t: 'entre', e: queCuenta(qq || fd, s) || (metodoCalc[0] ? MET(metodoCalc[0]) : null), a: 0, b: 1 });
      } else if (np) mc.params = Array.from({ length: np }, (_, j) => 'valor' + (j + 1));
      if (/\bsuma\b|\btotal\b|recaudaci/.test(f) && !/cantidad/.test(bajo(mc.pedido.titulo)) && !/\bmas\b|\bmayor\b|\bmenor\b|\bpor\s+[a-z]+$/.test(bajo(mc.pedido.titulo))) mc.tipo = 'suma';
      // «Socios mayores: la cantidad de socios de más de 60 años»: lo dice la descripción
      if ((/cantidad/.test(bajo(mc.pedido.titulo)) && !/(mayor|menor)\s+cantidad/.test(bajo(mc.pedido.titulo))) || /^cantidad|^contar|^cuantos/.test(mc.n)
        || /^(?:la\s+)?cantidad\s+de\b|^cuant[oa]s\b|^(?:el\s+)?numero\s+de\b/.test(bajo(mc.pedido.desc || ''))) mc.tipo = 'cuenta';
      const pm0 = bajo(mc.pedido.titulo).match(/^([a-z]+)\s+por\s+([a-z]+)$/);
      const pm = pm0 && campoDe(pm0[2], subsN[0]) && campoDe(pm0[1], subsN[0], ['int', 'float']) ? pm0 : null;
      if (pm) { mc.tipo = 'por'; mc.clave = campoDe(pm[2], subsN[0]); mc.valor = campoDe(pm[1], subsN[0], ['int', 'float']); }
      // «cantidad de envíos por ciudad», «total recaudado por ciudad», «cantidad de envíos por tipo» (por subclase)
      const pc2 = !pm && bajo(mc.pedido.titulo).match(/^(.+?)\s+(?:por|segun|para\s+cada)\s+([a-z]+)(?:\s+de\s+[a-z]+)?$/);
      if (pc2 && !/^(?:tod[oa]s|cada)$/.test(pc2[2])) {
        const c = campoDe(pc2[2], subsN[0]), porTipo = !c && pc2[2] === 'tipo';
        if (c || porTipo) {
          mc.tipo = 'por'; mc.clave = c || { n: '__tipo__' }; mc.valor = null; mc.valorIR = null;
          if (!/cantidad|cuant/.test(pc2[1])) {
            const cv = campoDe(pc2[1], subsN[0], ['int', 'float']);
            mc.valorIR = cv && puntosCampo(pc2[1], cv) >= 2 ? C(cv.n) : queCuenta(pc2[1], s) || (/total|recaud|import|suma|monto|gast|factur|cobr/.test(pc2[1]) && metodoCalc[0] ? MET(metodoCalc[0]) : null);
          }
        }
      }
      const fSin = f.replace(/menor\s+al\s+exigido|mayor\s+al\s+exigido/g, '').replace(/\b(?:mayor|menor)(?:es)?\s+(?:o\s+igual(?:es)?\s+)?(?:a|al|que|de)\s+\$?\s*\d/g, ' ');
      const qm = bajo(mc.pedido.titulo).match(/\bque\s+(?:[a-z]+\s+)?(mas|menos)\s+([a-z]+)$/);
      const conMas = fSin.match(/\bcon\s+(mas|menos)\s+([a-z]+)\b/);
      if ((qm || conMas || /\bmas\s+(?:alt[oa]|baj[oa]|larg[oa]|cort[oa]|car[oa]|barat[oa]|rentable|grande|chico|pesad[oa]|livian[oa]|costos[oa]|economic[oa])|\bmayor\b|\bmenor\b|\bmaxim|\bminim/.test(fSin)) && mc.tipo !== 'por' && mc.tipo !== 'cuenta' && mc.tipo !== 'porcentaje') {
        mc.tipo = qm ? (qm[1] === 'menos' ? 'min' : 'max') : conMas && !/\bmayor\b|\bmenor\b/.test(fSin) ? (conMas[1] === 'menos' ? 'min' : 'max') : /\bmas\s+(?:baj|cort|barat|chic|livian|economic)|\bmenor\b|\bminim/.test(fSin) ? 'min' : 'max';
        // la clave: «de mayor duración», «más rentable», «cuyo importe … sea el más bajo», «mayor cantidad de pasajeros»
        // la clave: todas las frases que la pueden nombrar; primero un auxiliar, después una cuenta y al final un dato
        const tt = bajo(mc.pedido.titulo).replace(/^(?:el|la)\s+/, '');
        const vm = tt.match(/^([a-z ]+?)\s+(?:maxim|minim)[oa]s?\b/) || tt.match(/^(?:mayor|menor)\s+([a-z ]+?)(?:\s+(?:registrad|obtenid|cobrad|pagad)[oa]s?)?$/);
        mc.soloValor = !!vm && !nombraItems(vm[1]);
        // (la descripción dice más que el título: «Vehículo con más tiempo: la patente del vehículo con más minutos de estadía»)
        const ks = [vm && vm[1], f.match(/(?:de|con)\s+(?:mayor|menor)\s+(?:cantidad\s+de\s+)?([a-z]+)/), f.match(/\bcon\s+(?:mas|menos)\s+([a-z]+)/), fd.match(/\bcon\s+(?:mas|menos)\s+([a-z]+)/), f.match(/(?:cuyo|cuya)\s+([a-z ]+?)\s+sea\s+(?:el|la)\s+(?:mas|mayor|menor)/), bajo(mc.pedido.titulo).match(/([a-z]+)\s+mas\s+(?:alt[oa]|baj[oa]|larg[oa]|cort[oa]|car[oa]|barat[oa]|rentable)/), f.match(/([a-z]+)\s+mas\s+(?:alt[oa]|baj[oa]|larg[oa]|cort[oa]|car[oa]|barat[oa]|rentable)/), f.match(/mas\s+([a-z]+)/)].filter(Boolean).map(m => typeof m === 'string' ? m : m[1]);
        const k = ks[0] || '';
        let aux = null, met = null;
        for (const kk of ks) { aux = auxiliares.find(a => palabrasDe(a.n).some(w => kk.includes(w.slice(0, 6)) || w.startsWith(kk.slice(0, 6)))); if (aux) break; }
        if (!aux) for (const kk of ks) { met = metodoCalc.find(mm => palabrasDe(mm).some(w => w.length > 3 && (kk.split(' ').some(x => x === w || mismaPal(x, w)) || singular(kk).startsWith(singular(w).slice(0, 5))))) || (/definitivo|final|a\s+cobrar|calculad/.test(kk) && metodoCalc.length === 1 ? metodoCalc[0] : null); if (met) break; }
        const c = !aux && !met ? campoDe(k, s || subsN[0], ['int', 'float']) : null;
        mc.clave = aux ? MET(aux.n) : met ? MET(met) : c ? C(c.n) : null;
        // «el cliente que más paga / consume / pesa»: el verbo dice qué se compara
        if (qm) {
          const vb = qm[2], VERBO = { pesa: 'peso', consume: 'consumo', dura: 'duracion', tarda: 'duracion', mide: 'superficie', gana: 'ganancia', vende: 'ventas', recorre: 'distancia', viaja: 'distancia' };
          if (/^(?:paga|gasta|abona|cuesta|cobra|factura|recauda|aporta|genera|deja|vale)/.test(vb) && metodoCalc[0]) mc.clave = MET(calcDe('importe') || metodoCalc[0]);
          else { const cv = campoDe(VERBO[vb] || vb, s || subsN[0], ['int', 'float']); if (cv) mc.clave = C(cv.n); }
        }
        // el adjetivo dice qué se compara: caro/barato/costoso/económico → lo que se paga; pesado/liviano → el peso
        if (!mc.clave) {
          const adj = (f.match(/\bmas\s+(car[oa]|barat[oa]|costos[oa]|economic[oa]|pesad[oa]|livian[oa])/) || [])[1] || '';
          if (/^car|barat|costos|economic/.test(adj) && metodoCalc[0]) mc.clave = MET(calcDe('importe') || metodoCalc[0]);
          else if (/pesad|livian/.test(adj)) { const cp = campoDe('peso', s || subsN[0], ['int', 'float']); if (cp) mc.clave = C(cp.n); }
          const adj2 = (f.match(/\bmas\s+(larg[oa]|cort[oa]|alt[oa]|baj[oa]|grande|chic[oa]|viej[oa]|nuev[oa]|lejan[oa]|cercan[oa])/) || [])[1] || '';
          const MIDE = { larg: 'distancia longitud largo duracion kilometros km recorrido', cort: 'distancia longitud largo duracion kilometros km recorrido', lejan: 'distancia kilometros km', cercan: 'distancia kilometros km',
            alt: 'altura alto', baj: 'altura alto', grande: 'superficie tamano capacidad metros', chic: 'superficie tamano capacidad metros', viej: 'antiguedad edad anio fecha', nuev: 'antiguedad edad anio fecha' };
          const k2 = adj2 && Object.keys(MIDE).find(k => adj2.startsWith(k));
          if (!mc.clave && k2) { for (const w of MIDE[k2].split(' ')) { const cm = campoDe(w, s || subsN[0], ['int', 'float']); if (cm && puntosCampo(w, cm) >= 2) { mc.clave = C(cm.n); break; } } }
        }
        // qué devuelve: un dato («nombre del propietario»), dos («la fecha y el nombre del operario») o el objeto
        const dv = (fd.match(/informe\s+(?:el|la|los|las)?\s*(.*?)\s+(?:del|de\s+la|de\s+los|de\s+las)\s+(?:[a-z]+\s+){0,3}(?:cuyo|cuya|con|de\s+mayor|de\s+menor|que)/) || [])[1] || (fd.match(/^(?:el|la)?\s*([a-z ]+?)\s+(?:del|de\s+la)\s+/) || [])[1] || '';
        const dv2 = dv || (() => { const w = (bajo(mc.pedido.titulo).match(/^(?:(?:el|la)\s+)?([a-z]+)\s+(?:con|que|de|cuy[oa])\b/) || [])[1]; const c = w && !nombraItems(w) ? campoDe(w, s || subsN[0], ['str', 'int']) : null; return c && puntosCampo(w, c) >= 2 ? w : ''; })();
        const partes = dv2.split(/\s+y\s+|,\s*/).map(x => x.trim()).filter(Boolean);
        const cs = partes.map(x => nombresMet.includes(snake(x)) ? { n: snake(x) + '()' } : campoDe(x, s || subsN[0])).filter(Boolean);
        mc.devuelve = cs.length && !mc.soloValor ? cs.map(c => c.n) : null;
        // con decimales si no es un dato entero
        mc.decimales = mc.soloValor && !(mc.clave && mc.clave.t === 'campo' && (todosCampos(s || subsN[0]).find(c => c.n === mc.clave.n) || {}).tipo === 'int');
      }
      // «el destino con mayor cantidad de equipajes» (o «con mayor recaudación»): se agrupa por ese dato y se devuelve el que más tiene
      const mpDe = t => t.match(/^(?:(?:el|la)\s+)?([a-z]+)\s+(?:con|de)\s+(mayor|menor|mas|menos)\s+(cantidad\s+de\s+[a-z ]+|[a-z ]+)$/)
        || t.match(/^(?:(?:el|la)\s+)?([a-z]+)\s+(?:a\s+(?:la|el)\s+que\s+|al\s+que\s+|que\s+|donde\s+|en\s+(?:la|el)\s+que\s+)(?:[a-z]+\s+){0,3}?(mas|menos)\s+([a-z]+)(?:\s+[a-z]+){0,3}$/);
      const dsc = bajo(mc.pedido.desc || '').replace(/\.$/, '').replace(/^(?:el|la)\s+(?:nombre|codigo|numero)\s+del?\s+/, '');
      const mp = mpDe(bajo(mc.pedido.titulo)) || (dsc ? mpDe(dsc) : null);
      const ocmp = mp && todosCampos(subsN[0]).find(c => c.tipo === 'obj' && (mismaPal(c.n, mp[1]) || palabrasDe(c.clase).some(w => mismaPal(w, mp[1]))));
      // (la clave puede ser un número que identifica: «la línea que más gastó», con líneas 1150001111)
      const cmp = mp && (campoDe(mp[1], subsN[0], ['str']) || ocmp || campoDe(mp[1], subsN[0], ['int']));
      if (ocmp && cmp === ocmp) { const dn = (bajo(mc.pedido.desc || '').match(/^(?:el|la)\s+(nombre|codigo|numero|legajo|razon\s+social)\s+del?\s+/) || [])[1]; const cc = dn && campoDe(dn, ocmp.clase); mc.devuelveDe = cc ? cc.n : null; }
      if (cmp && (cmp === ocmp || formasDe(cmp.n).concat(palabrasDe(cmp.n)).some(w => w === mp[1] || mismaPal(w, mp[1])))) {
        mc.tipo = /mayor|mas/.test(mp[2]) ? 'maxpor' : 'minpor'; mc.clave = cmp; mc.devuelve = null; mc.soloValor = false; mc.decimales = false;
        mc.valorIR = /^cantidad/.test(mp[3]) || nombraItems(mp[3]) || /^(elegid|pedid|solicitad|inscript|vendid|alquilad|usad)/.test(mp[3]) ? null
          : /^(pag[ao]|gast[oa]|abon[ao]|cobr[ao]|factur|recaud|aport)/.test(mp[3]) && metodoCalc.length ? MET(metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0]) : queCuenta(mp[3], s) || (metodoCalc[0] ? MET(metodoCalc[0]) : null);
      }
      // «el titular de la cuenta que tiene el saldo más alto»: es de una sola cuenta, no la suma por titular
      if ((mc.tipo === 'maxpor' || mc.tipo === 'minpor') && mc.clave && mc.clave.tipo !== 'obj' && !/\b(?:suma|total|sumando|en\s+total|entre\s+tod)/.test(fd)
        && new RegExp('\\bde\\s+(?:la|el|una|un)\\s+(?:' + palabrasDe(baseN).concat(palabrasDe(listaN)).map(w => singular(w).slice(0, 5)).join('|') + ')[a-z]*\\s+(?:que|cuy[oa])\\b').test(fd)) {
        const cm = fd.match(/\b(?:el|la)\s+([a-z ]+?)\s+(mas\s+(?:alt|baj|grande|chic|car|barat)[oa]?|mayor|menor)\b/), cc = cm && campoDe(cm[1], s || subsN[0], ['int', 'float']);
        if (cc) { const dv = mc.clave.n; mc.tipo = /mayor|mas\s+(?:alt|grande|car)/.test(cm[2]) ? 'max' : 'min'; mc.clave = C(cc.n); mc.devuelve = [dv]; mc.valorIR = null; }
      }
      if (/\bporcentaje\b/.test(bajo(mc.pedido.titulo)) || /^(?:el\s+)?porcentaje\s+de\b/.test(bajo(mc.pedido.desc || ''))) mc.tipo = 'porcentaje';
      const pregunta = bajo(mc.pedido.todo || '').match(/^(?:[-*•]|\d+[.)])?\s*(?:informar|informe|determinar|determine|indicar|indique|verificar|verifique|mostrar|muestre)\s+si\s+(.*)$/);
      const tit0 = bajo(mc.pedido.titulo), siDesc = bajo(mc.pedido.desc || '').match(/^(?:indica|informa|informe|devuelve|retorna|dice|determina|verifica|muestra)\s+si\s+(?!no\b)(.*)$/);
      if (pregunta && /^(?:existe|hay)\b|\b(?:existe|hay)\s+(?:algun|alguna|al\s+menos)/.test(pregunta[1]) || /^(?:si\s+)?(?:hay|existen?)\b/.test(tit0)
        || siDesc && /\b(?:al\s+menos\s+un[oa]?|algun[oa]?|existe|hay)\b/.test(siDesc[1])) { mc.tipo = 'existe'; mc.soloValor = false; mc.decimales = false; }
      else if (pregunta && /^tod[oa]s\b/.test(pregunta[1])) { mc.tipo = 'todos'; mc.soloValor = false; mc.decimales = false; }
      if (/\b(?:diferentes|distint[oa]s|sin\s+repetir\w*|unic[oa]s)\b/.test(f)) {
        const t = bajo(mc.pedido.titulo).replace(/\b(?:cantidad|cuant[oa]s|de|las|los|la|el|diferentes|distint[oa]s|existentes|sin|repetir\w*|unic[oa]s)\b/g, ' ');
        const c = campoDe(t, s || subsN[0]);
        if (c) { mc.contar = mc.tipo === 'cuenta' || /\bcuant[oa]s\b/.test(f); mc.tipo = 'distintos'; mc.clave = c; }
      }
      if (mc.tipo === 'por' && /\b(?:maxim[oa]|mas\s+alt[oa]|mayor|minim[oa]|mas\s+baj[oa]|menor)\b/.test(f) && !/\bcantidad\b/.test(f)) {
        mc.extremoPor = /minim|baj|menor/.test(f) ? 'min' : 'max';
        if (!mc.valorIR) { const t0 = (pc2 ? pc2[1] : '').replace(/\b(?:maxim[oa]|minim[oa]|mas|alt[oa]|baj[oa]|mayor|menor)\b/g, ' '); const cv = campoDe(t0 || f, s || subsN[0], ['int', 'float']); mc.valorIR = queCuenta(t0, s) || (cv ? C(cv.n) : null); }
      }
      if (/\bpromedio\b/.test(f) && mc.tipo === 'por') { mc.promedioPor = true; if (!mc.valorIR) { const t0 = (pc2 ? pc2[1] : '').replace(/\bpromedio\b/, ''), cv = campoDe(t0 || f, s || subsN[0], ['int', 'float']); mc.valorIR = (t0 ? queCuenta(t0, s) : null) || (cv ? C(cv.n) : null); } }
      else if (/\bpromedio\b/.test(f)) mc.tipo = 'promedio';
      // «el código de la primera atención … o 0 si no existe ninguna»
      if (/\bprimer[oa]?\b/.test(fd) && !mc.tipo) {
        mc.tipo = 'primero';
        const dv = (fd.match(/(?:retorn|devuelv|informe|mostr)\w*\s+(?:el|la)?\s*([a-z ]+?)\s+(?:del?|de\s+la)\s+(?:primer[oa]?)/) || [])[1];
        const c = dv ? campoDe(dv, s || subsN[0]) : null;
        mc.devuelve = c ? [c.n] : null;
        const sino = fd.match(/\bo\s+(-?\d+)\s+si\s+no\b/);
        mc.sino = sino ? N(num(sino[1])) : null;
      }
      const NUMS = { dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7, ocho: 8, nueve: 9, diez: 10 };
      const tp = f.match(/\b(?:l[oa]s\s+)?(\d+|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez)\s+[a-z]+\s+con\s+(mas|mayor|menos|menor)\s+([a-z]+)/) || f.match(/\b(?:l[oa]s\s+)?(\d+|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez)\s+(mejores|peores)\b/);
      if (tp && np === 0) {
        const n = /^\d+$/.test(tp[1]) ? Number(tp[1]) : NUMS[tp[1]];
        const kw = tp[3] || '', q = kw ? queCuenta(kw, s) : null;
        mc.tipo = 'top'; mc.cuantos = n; mc.desc = !/menos|menor|peores/.test(tp[2]);
        mc.clave = q || MET(metodoCalc.find(m => PLATA.test(m) || /puntaje|puntos|nota|valor/.test(m)) || metodoCalc[0]);
        const dv = f.match(/\bl[oa]s\s+(nombres?|codigos?|patentes?|titulares?|numeros?|descripciones?)\s+de\b/), cd = dv && campoDe(singular(dv[1]), s || subsN[0]);
        mc.devuelve = cd ? [cd.n] : null; mc.soloValor = false; mc.decimales = false;
      }
      const tt = fd.match(/\b(?:cantidad\s+de\s+)?([a-z]+)\s+que\s+([a-z]+)\s+tod[oa]s\s+(?:sus|los|las)\s+([a-z]+)/);
      if (tt && nombraItems(tt[3])) {
        const mb = booleanos.find(b => palabrasDe(b).some(w => w.length >= 4 && w.slice(0, 5) === tt[2].slice(0, 5)));
        // el dato que identifica a cada uno: el que se llama así, o «el legajo del alumno»
        const cg = campoDe(tt[1], s || subsN[0], ['str', 'int']) && puntosCampo(tt[1], campoDe(tt[1], s || subsN[0], ['str', 'int'])) >= 2 ? campoDe(tt[1], s || subsN[0], ['str', 'int'])
          : (() => { const d = tb.match(new RegExp('\\b(?:el|la)\\s+([a-z]+)\\s+del?\\s+(?:la\\s+|el\\s+)?' + singular(tt[1]).slice(0, 5))); return d ? campoDe(d[1], s || subsN[0]) : null; })();
        if (mb && cg) { mc.tipo = 'todosPor'; mc.clave = cg; mc.cond = MET(mb); mc.contar = /\bcantidad\b|^cuant/.test(fd) || /cantidad/.test(f); mc.devuelve = null; mc.soloValor = false; mc.decimales = false; }
      }
      // «Mejor nota: la nota más alta»: el valor, no el objeto
      const vv = fd.match(/^(?:el|la)\s+([a-z ]+?)\s+(?:mas\s+(?:alt|baj)[oa]|maxim[oa]|minim[oa]|mayor|menor)\.?$/);
      // («el nombre del socio con la cuota más alta» pide el dato de un socio, no la cuota)
      if (vv && (mc.tipo === 'max' || mc.tipo === 'min') && !nombraItems(vv[1]) && !/\b(?:del?|con|que|cuy[oa])\b/.test(vv[1])) { const cv = campoDe(vv[1], s || subsN[0], ['int', 'float']); if (cv) { mc.soloValor = true; mc.clave = C(cv.n); mc.devuelve = null; mc.decimales = cv.tipo === 'float'; } }
      // «la lista de las cuentas del titular recibido como parámetro»: las que tienen ese dato igual al que se recibe
      const pr = fd.match(/\b(?:del?|de\s+un[oa]?|con\s+(?:el|la|un|una))\s+([a-z]+(?:\s+[a-z]+)?)\s+(?:recibid[oa]|pasad[oa]|que\s+se\s+recibe)\s+(?:como|por)\s+parametro/);
      const cpr = pr && campoDe(pr[1], s || subsN[0]);
      if (cpr && np <= 1) { mc.params = [cpr.n]; filtro.push({ t: 'param', n: cpr.n, i: 0 }); if (/^(?:la\s+)?lista\b|^(?:los|las)\s+[a-z]+\s+del?\b/.test(fd) || !mc.tipo || mc.tipo === 'suma') mc.tipo = /^(?:la\s+)?cantidad\b/.test(fd) ? 'cuenta' : 'lista'; }
      // «Buscar un vuelo por su código (devuelve el vuelo, o None si no existe)»
      const bq = f.match(/^(?:buscar|encontrar|localizar|obtener|devolver)\b[^:.]*?\bpor\s+(?:su\s+|el\s+|la\s+)?([a-z]+)/) || (/^(buscar|encontrar)/.test(mc.n) ? f.match(/\bpor\s+(?:su\s+|el\s+|la\s+)?([a-z]+)/) : null);
      const cb = bq && campoDe(bq[1], s || subsN[0]);
      if (cb && np <= 1 && /^(buscar|encontrar|localizar)/.test(f + ' ' + mc.n.replace(/_/g, ' ')) ) { mc.tipo = 'buscar'; mc.clave = cb; mc.params = [cb.n]; mc.devuelve = null; mc.soloValor = false; mc.decimales = false; }
      // «la lista de vuelos ordenada por recaudación, de mayor a menor»
      const od = f.match(/\bordenad[oa]s?\s+(?:por|segun)\s+(?:su\s+|el\s+|la\s+)?([a-z ]+?)(?=,|\.|$|\s+de\s+(?:mayor|menor)|\s+(?:en\s+forma\s+)?(?:ascendente|descendente|creciente|decreciente))/);
      if (od) {
        const co = campoDe(od[1], s || subsN[0]);
        mc.tipo = 'ordenar'; mc.clave = queCuenta(od[1], s) || (co && puntosCampo(od[1], co) >= 2 ? C(co.n) : null); mc.desc = /de\s+mayor\s+a\s+menor|descendente|decreciente/.test(f);
        mc.devuelve = null; mc.soloValor = false; mc.decimales = false;
      }
      // «atencionesMedicas()»: la lista de una sola subclase
      if (!mc.tipo && !mc.pedido.desc && s) { mc.tipo = 'lista'; }
      if (!mc.tipo) { const sl = subsN.find(n => palabrasDe(mc.n).map(singular).join(' ').includes(palabrasDe(n).map(singular).join(' '))); if (sl && !mc.pedido.desc) { mc.tipo = 'lista'; if (!filtro.length) filtro.push({ t: 'es', n: sl }); } }
      if (!mc.tipo && filtro.length && nombraItems(bajo(mc.pedido.titulo).replace(/^tod[oa]s\s+(?:l[oa]s\s+)?/, ''))) mc.tipo = 'lista';
      if (!mc.tipo) mc.tipo = 'suma';
      if (mc.tipo === 'suma' || mc.tipo === 'promedio') mc.expr = (() => {
        const at0 = (bajo(mc.pedido.titulo).match(/^(?:(?:el|la)\s+)?([a-z ]+?)\s+(?:total|promedio)\b/) || [])[1];
        const q0 = at0 ? queCuenta(at0, s) : null;
        if (q0) return q0;
        const tras = (f.match(/(?:suma|promedio|total)\s+de\s+(.*)$/) || [])[1];
        const ex = tras ? expresion(tras.split(/\s+de\s+(?:tod[oa]s\s+)?(?:l[oa]s)\s|\b(?:cuyo|cuya|que|entre)\b/)[0], s || subsN[0], null) : null;
        if (ex) return ex;
        const q = tras ? queCuenta(tras.split(/\b(?:cuyo|cuya|que|entre|por\s+aquell)/)[0], s) : null;
        if (q) return q;
        const c1 = tras ? campoDe(tras.split(/\s+de\s+/)[0], s || subsN[0], ['int', 'float']) : null;
        if (c1 && puntosCampo(tras.split(/\s+de\s+/)[0], c1) >= 2) return C(c1.n);
        // «el peso total de los envíos», «el peso promedio de los equipajes»: el dato que se nombra antes
        const at = (bajo(mc.pedido.titulo).match(/^(?:(?:el|la)\s+)?([a-z ]+?)\s+(?:total|promedio)\b/) || [])[1];
        const c2 = at ? campoDe(at, s || subsN[0], ['int', 'float']) : null;
        if (c2 && puntosCampo(at, c2) >= 2 && !queCuenta(at, s)) return C(c2.n);
        const m = calcDe(f); return m ? MET(m) : null;
      })();
      mc.filtro = filtro;
      // «Lugares libres: la cantidad de lugares que quedan»: el dato del contenedor menos los que tiene
      {
        const cn = (campos[colectorN] || []).filter(c => c.tipo === 'int' || c.tipo === 'float');
        const ql = f.match(/\b([a-z]+)\s+(?:que\s+quedan|que\s+sobran|libres|disponibles|restantes|vaci[oa]s)\b/);
        const cl = ql && cn.find(c => palabrasDe(c.n).some(w => mismaPal(w, ql[1])));
        if (cl && !nombraItems(ql[1])) { mc.tipo = 'libres'; mc.campo = cl.n; mc.filtro = []; }
      }
      // «Retirar un vehículo por su patente: lo saca del estacionamiento y devuelve lo que paga»: sale el que tiene ese dato
      if (TestLee.QUITA.test(mc.n.split('_')[0])) {
        const pq = f.match(/\bpor\s+(?:su|el|la)\s+([a-z]+)/), cq = pq && campoDe(pq[1], subsN[0] || baseN);
        if (cq && puntosCampo(pq[1], cq) >= 2) {
          mc.tipo = 'retirar'; mc.campo = cq.n; mc.params = [cq.n]; mc.filtro = [];
          const dv = f.match(/\bdevuelve\s+(?:lo\s+que\s+(paga|cuesta|cobra|debe|abona)\b|(?:el|la|su)\s+([a-z ]+?)(?=[.,;]|$)|(lo)\b)/);
          const q = dv && dv[2] ? queCuenta(dv[2], subsN[0]) : null;
          mc.devuelve = dv && dv[1] && metodoCalc.length ? [(metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0]) + '()'] : q ? [q.t === 'met' ? q.n + '()' : q.n] : null;
          mc.lo = !!(dv && dv[3]);
        }
      }
      // «la suma de lo que pagan los vehículos»: lo que se paga
      if ((mc.tipo === 'suma' || mc.tipo === 'promedio') && /\blo\s+que\s+(?:paga|pagan|cuesta|cuestan|cobra|cobran|abona|abonan|gasta|gastan|vale|valen|factura|facturan)\b/.test(fd) && metodoCalc.length)
        mc.expr = MET(metodoCalc.find(m => PLATA.test(m)) || metodoCalc[0]);
      // un pedido con una condición con número («>500 kWh», «más de 3», «al menos 2») que no se pudo leer: avisar
      if (mc.tipo !== 'top' && /\d/.test(fd) && /[<>]|\bmas\s+de\b|\bmenos\s+de\b|\bmayor|\bmenor|\bsuperior|\binferior|al\s+menos|como\s+(?:minimo|maximo)|\bhasta\b|\bentre\b/.test(fd) && !filtro.some(x => x.t === 'cmp' || x.t === 'entre'))
        avisos.push(`${mc.n}(): no pude leer la condición de «${mc.pedido.titulo}»; revisá ese método.`);
    }

    const usaCol = new Set();
    for (const mc of metCol) { const sinEs = !(mc.filtro || []).some(f => f.t === 'es'); for (const x of [mc.expr, mc.clave, ...(mc.filtro || []).map(f => f.e)]) if (x && x.t === 'met' && sinEs) usaCol.add(x.n); }
    for (const m of nombresMet) {
      const en = subsN.filter(sb => metodosTest(sb).includes(m));
      if (en.length !== 1 || (T.metodosSueltos && T.metodosSueltos.has(m)) || usaCol.has(m) || auxiliares.some(a => JSON.stringify(a.ir).includes('"' + m + '"'))) continue;
      for (const sb of subsN) if (sb !== en[0] && !(metodosEnt[sb][m] || []).length) delete metodosEnt[sb][m];
    }
    // el texto de cada objeto si el test no da uno exacto: el nombre de la clase, sus datos y sus cuentas (con dos decimales)
    const legible = n => palabrasDe(n).map(capital).join(' ');
    const partesStr = n => {
      const ps = [{ lit: legible(n) + ' ' }];
      todosCampos(n).filter(c => !(metodosEnt[n] && c.n in metodosEnt[n])).forEach((c, i) => { if (i) ps.push({ lit: ' - ' + palabrasDe(c.n).join(' ') + ': ' }); ps.push({ campo: c }); });
      for (const m of Object.keys(metodosEnt[n] || {}).filter(m => metodoCalc.includes(m))) ps.push({ lit: ' - ' + palabrasDe(m).join(' ') + ': ' }, { met: m });
      return ps;
    };
    const strPartes = Object.fromEntries(subsN.concat(componentes).map(n => [n, partesStr(n)]));

    // ── comprobar el modelo contra cada assert del test (sin Python) y elegir la lectura que cumple
    // la carpeta de los CSV: la que dice el enunciado («se encuentran en la carpeta data/») o la del ZIP
    const mc0 = enunciado && String(enunciado).match(/\bcarpeta\s+(?:`([A-Za-z_][\w-]*)\/?`|[“"']([A-Za-z_][\w-]*)\/?[”"']|([A-Za-z_][\w-]*)\/(?![\w]))/);
    const carpeta = carpetaCsv || (mc0 ? mc0[1] || mc0[2] || mc0[3] : null);
    // el singular para mostrar (no el de comparar palabras): viajes → viaje, clientes → cliente, sucursales → sucursal, inmuebles → inmueble
    const singularTexto = w => /[bcdfgkpt][lr]es$/.test(w) ? w.slice(0, -1) : /ciones$/.test(w) ? w.slice(0, -2) : /[lnrd]es$/.test(w) ? w.slice(0, -2) : /s$/.test(w) ? w.slice(0, -1) : w;
    const mostrarCada = pedPoli ? (et => /\bde\s+cada\b/.test(et) ? et : `${et || 'Importe'} de cada ${singularTexto(listaN.replace(/_/g, ' ').split(' ')[0])}`)(capital(bajo(pedPoli.titulo).replace(/\s*\([^)]*\)/g, '').replace(/\s*(?:mediante|aplicando|usando|con|por)\s+(?:el\s+)?polimorfismo/, '').replace(/\s*segun\s+(?:su|el)\s+tipo/, '').replace(/[."]/g, '').trim())) : null;
    const encapsular = Object.values(T.clases).some(c => c.attrsEscritos && c.attrsEscritos.size) || /encapsul|privad[oa]s?\b|getter|setter|@property|propiedades/.test(tb);
    // «Ingresar un vehículo: si no quedan lugares libres, se lanza ValueError»: el agregar mira cuántos tiene
    const limiteAgregar = (() => {
      if (cont || !col || !agregarN) return null;
      const b = bajo(bloqueDe(agregarN) || '');
      const m = b.match(/\bsi\s+(?:ya\s+)?no\s+(?:quedan?|hay)\s+(?:mas\s+)?(?:lugar\s+(?:para|en)\s+)?([a-z]+)(?:\s+(?:libres?|disponibles?))?|\bsi\s+(?:ya\s+)?(?:esta|se\s+encuentra)\s+(?:llen[oa]|complet[oa])/);
      if (!m) return null;
      const cn = (campos[colectorN] || []).filter(c => c.tipo === 'int');
      const c = (m[1] && cn.find(c => palabrasDe(c.n).some(w => mismaPal(w, m[1])))) || (cn.length === 1 ? cn[0] : null);
      return c ? { campo: c.n, texto: m[1] || palabrasDe(c.n).join(' ') } : null;
    })();
    // con qué datos crea el main al contenedor: «El programa crea un estacionamiento de 30 lugares» (si no, los del test)
    const argsMain = (() => {
      const cs = campos[colectorN] || [];
      if (!cs.length || !col) return [];
      const cw = palabrasDe(colectorN)[0], dicho = {};
      for (const m of tb.matchAll(new RegExp('\\bcre[a-z]*\\s+(?:un|una|el|la)\\s+' + cw + '[a-z]*\\s+(?:de|con)\\s+' + NUMRE + '\\s+([a-z]+)', 'g'))) {
        const c = cs.find(c => palabrasDe(c.n).some(w => mismaPal(w, m[2]))); if (c) dicho[c.n] = num(m[1]);
      }
      const ej = (col.ctores[0] || { args: [] }).args;
      return cs.map((c, i) => c.n in dicho ? { k: 'num', v: dicho[c.n], dicho: true } : ej[i] || { k: 'none' });
    })();
    const modelo = { encapsular, contenedor: cont, limiteAgregar, argsMain, baseN, subsN, componentes, campos, comunes, metodosEnt, auxiliares, colectorN: nColectorFinal, listaN, agregarN, metCol, strDe: {}, tipoDeSub, etiquetasTipo, colTipo, delTipo, baseConcreta, sep, conEncabezado, csvPrincipal, csvs, unArchivo, modDe, textoCsv: csvT, mostrarCada,
      etiquetas, validaciones, strPartes, mainUsa: Object.fromEntries(Object.entries(T.mainUsa).map(([f, us]) => [f, Math.max(0, ...us.map(u => u.args.length))])), variosCsv, csvDe, infoCsv, carpeta,
      llamadasCol: col ? Object.fromEntries(Object.entries(col.metodos).map(([m, x]) => [m, x.llamadas[0] ? x.llamadas[0].args.map(TestLee.texto) : []])) : {} };
    const elegido = {};   // sub.metodo → IR
    for (const sub of subsN) for (const m of Object.keys(metodosEnt[sub])) elegido[sub + '.' + m] = (metodosEnt[sub][m] || [])[0] || null;
    // lo que el contenedor cambia de sí mismo: «cargar_hojas(20)», y lo que gasta «imprimir_siguiente()»
    if (cont) for (const mc of metCol) { if (mc.especial === 'accion') elegido[colectorN + '.' + mc.n] = mc.ir; if (mc.especial === 'siguiente' && mc.consume) elegido[colectorN + '.' + mc.n] = { t: 'consumo', ...mc.consume }; }
    const valorCampo = (o, c) => {
      if (!o || o.k !== 'obj') return null;
      if (o.acciones && o.acciones.length) {
        const hasta = fotoActual && fotoActual.get(o) ? fotoActual.get(o).acc : o.acciones.length;
        const accs = o.acciones.slice(0, hasta).map(a => ({ a, ir: elegido[o.clase + '.' + a.m] })).filter(x => x.ir && (x.ir.t === 'accion' || x.ir.t === 'consumo') && x.ir.campo === c);
        if (accs.length) { let v = valorCampo({ ...o, acciones: null }, c); for (const { a, ir } of accs) {
          if (ir.t === 'consumo') { if (a.fallo || !a.primero) continue; const q = valorCampo(a.primero, ir.item); if (q == null || ir.valida && q > v) continue; v -= q; continue; }
          const x = a.args[0].v; if (a.fallo || ir.alcanza && ir.op === '-' && x > v || ir.hasta && ir.op === '-' && v - x < -(valorCampo({ ...o, acciones: null }, ir.hasta) || 0)) continue; v = ir.op === '-' ? v - x : v + x; } return v; }
      }
      if (o.attrs && c in o.attrs) { const a = o.attrs[c]; return a.k === 'obj' ? a : a.k === 'num' || a.k === 'bool' || a.k === 'str' ? a.v : null; }
      if (!campos[o.clase]) return null;
      const i = campos[o.clase].findIndex(x => x.n === c);
      let a = o.args[i];
      if (a === undefined && i >= 0) a = campos[o.clase][i].defecto;
      return a ? (a.k === 'obj' ? a : a.k === 'num' || a.k === 'bool' || a.k === 'str' ? a.v : null) : null;
    };
    function evalIR(ir, o) {
      if (!ir) return undefined;
      switch (ir.t) {
        case 'num': return ir.v;
        case 'txt': return ir.v;
        case 'campo': return valorCampo(o, ir.n);
        case 'met': return llamarMet(o, ir.n);
        case 'otra': { const ir2 = elegido[ir.sub + '.' + ir.metodo]; return ir2 ? evalIR(ir2, o) : undefined; }
        case 'bin': { const a = evalIR(ir.a, o), b = evalIR(ir.b, o); if (a == null || b == null) return undefined; return ir.op === '+' ? a + b : ir.op === '-' ? a - b : ir.op === '*' ? a * b : ir.op === '/' ? a / b : undefined; }
        case 'si': return evalIR(ir.c, o) ? evalIR(ir.a, o) : evalIR(ir.b, o);
        case 'cmp': { const a = evalIR(ir.a, o), b = evalIR(ir.b, o); return ir.op === '>' ? a > b : ir.op === '<' ? a < b : ir.op === '>=' ? a >= b : ir.op === '<=' ? a <= b : a === b; }
        case 'no': return !evalIR(ir.e, o);
        case 'de': return valorCampo(valorCampo(o, ir.obj), ir.n);
        case 'tope': { const a = evalIR(ir.a, o), v = evalIR(ir.v, o); return a == null || v == null ? undefined : ir.fn === 'max' ? Math.max(v, a) : Math.min(v, a); }
        case 'ceil': { const a = evalIR(ir.a, o); return a == null ? undefined : Math.ceil(a - 1e-9); }
        case 'y': return ir.xs.every(x => !!evalIR(x, o));
        case 'len': { const v = valorCampo(o, ir.n); return v == null ? undefined : String(v).length; }
        case 'dias': { if (ir.fmt === 'hm') { const h = x => { const m = String(x || '').match(/^(\d{1,2}):(\d{2})$/); return m ? +m[1] * 60 + +m[2] : null; };
            const a = h(valorCampo(o, ir.desde)), b = h(valorCampo(o, ir.hasta)); return a == null || b == null ? undefined : ir.unidad === 'horas' ? (b - a) / 60 : b - a; }
          const d = x => { const s = String(x || ''); const m = ir.fmt === 'iso' ? s.match(/^(\d{4})-(\d{2})-(\d{2})$/) : s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/); if (!m) return null; return ir.fmt === 'iso' ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : Date.UTC(+m[3], +m[2] - 1, +m[1]); };
          const a = d(valorCampo(o, ir.desde)), b = d(valorCampo(o, ir.hasta)); return a == null || b == null ? undefined : Math.round((b - a) / 86400000); }
        case 'pasos': {
          let v = evalIR(ir.inicio, o);
          if (v == null) return undefined;
          for (const p of ir.pasos) { if (p.cond && !evalIR(p.cond, o)) continue; const x = evalIR(p.v, o); if (x == null) return undefined; v = p.op === '*' ? v * x : p.op === '-' ? v - x : v + x; }
          return v;
        }
        default: return undefined;
      }
    }
    function llamarMet(o, n) {
      if (elegido[o.clase + '.' + n] !== undefined) return evalIR(elegido[o.clase + '.' + n], o);
      const a = auxiliares.find(x => x.n === n); if (a) return evalIR(a.ir, o);
      return undefined;
    }
    function filtrar(lista, filtro, args) {
      const arg = i => valorPy((args || [])[i]);
      return lista.filter(o => filtro.every(f => f.t === 'param' ? valorCampo(o, f.n) === arg(f.i) : f.t === 'es' ? o.clase === f.n : f.t === 'igual' ? (valorCampo(o, f.n) === f.v) !== !!f.neg : f.t === 'campo' ? !!valorCampo(o, f.n) : f.t === 'no' ? !evalIR(f.e, o) : f.t === 'met' ? !!evalIR(f.e, o) : f.t === 'entre' ? (v => v >= arg(f.a) && v <= arg(f.b))(evalIR(f.e, o)) : f.t === 'cmp' ? (x => f.op === '>' ? x > f.v : f.op === '>=' ? x >= f.v : f.op === '<=' ? x <= f.v : f.op === '==' ? x === f.v : x < f.v)(evalIR(f.e, o)) : true));
    }
    let fotoActual = null;
    const agr = o => (fotoActual && fotoActual.get(o)) || o.agregados;
    const arg0 = args => (args || [])[0] ? valorPy(args[0]) : undefined;
    function llamarCol(o, mc, args, llamada) {
      if (mc.tipo === 'libres') { const i = (campos[colectorN] || []).findIndex(c => c.n === mc.campo), cap = i >= 0 ? valorPy(o.args[i]) : null; return typeof cap === 'number' ? cap - agr(o).length : undefined; }
      if (mc.tipo === 'retirar') {
        const x = arg0(args), it = ((llamada && llamada.quitados) || [])[0] || agr(o).find(y => valorCampo(y, mc.campo) === x);
        if (!it) return null;
        const d = (mc.devuelve || [])[0];
        return d ? (/\(\)$/.test(d) ? llamarMet(it, d.slice(0, -2)) : valorCampo(it, d)) : mc.lo ? it : null;
      }
      const lista = filtrar(agr(o), mc.filtro || [], args);
      if (mc.tipo === 'promedio') return lista.length ? lista.reduce((s, x) => s + (evalIR(mc.expr, x) || 0), 0) / lista.length : 0;
      if (mc.tipo === 'primero') return lista.length ? (mc.devuelve ? valorCampo(lista[0], mc.devuelve[0]) : lista[0]) : (mc.sino ? mc.sino.v : null);
      if (mc.tipo === 'lista') return { k: 'lista', items: lista };
      if (mc.tipo === 'suma') return lista.reduce((s, x) => s + (evalIR(mc.expr, x) || 0), 0);
      if (mc.tipo === 'cuenta') return lista.length;
      if (mc.especial === 'suma') return lista.reduce((s, x) => s + (llamarMet(x, mc.item) || 0), 0);
      if (mc.especial) return undefined;
      if (mc.tipo === 'todosPor') { const g = new Map(); for (const x of lista) { const k = valorCampo(x, mc.clave.n); g.set(k, (g.has(k) ? g.get(k) : true) && !!evalIR(mc.cond, x)); } const ok = [...g.keys()].filter(k => g.get(k)); return mc.contar ? ok.length : { k: 'list', items: ok.map(k => ({ k: typeof k === 'number' ? 'num' : 'str', v: k })) }; }
      if (mc.tipo === 'top') { const it = lista.slice().sort((a, b) => ((evalIR(mc.clave, a) || 0) - (evalIR(mc.clave, b) || 0)) * (mc.desc ? -1 : 1)).slice(0, mc.cuantos); return { k: 'list', items: it.map(o => mc.devuelve ? { k: 'str', v: String(valorCampo(o, mc.devuelve[0])) } : o) }; }
      if (mc.tipo === 'buscar') { const x = arg0(args); return lista.find(o => valorCampo(o, mc.clave.n) === x) || null; }
      if (mc.tipo === 'ordenar') return { k: 'lista', items: lista.slice().sort((a, b) => ((evalIR(mc.clave, a) || 0) - (evalIR(mc.clave, b) || 0)) * (mc.desc ? -1 : 1)) };
      if (mc.tipo === 'max' || mc.tipo === 'min') {
        if (!lista.length) return null;
        let mejor = lista[0];
        for (const x of lista) { const a = evalIR(mc.clave, x), b = evalIR(mc.clave, mejor); if (mc.tipo === 'max' ? a > b : a < b) mejor = x; }
        if (mc.soloValor) return evalIR(mc.clave, mejor);
        const dato = (o, d) => /\(\)$/.test(d) ? llamarMet(o, d.slice(0, -2)) : valorCampo(o, d);
        return mc.devuelve ? (mc.devuelve.length === 1 ? dato(mejor, mc.devuelve[0]) : mc.devuelve.map(c => dato(mejor, c)).join(' ')) : mejor;
      }
      if (mc.tipo === 'por') { const d = {}, n = {}; for (const x of lista) { const k = mc.clave && mc.clave.n === '__tipo__' ? x.clase : valorCampo(x, mc.clave && mc.clave.n); const val = mc.valorIR ? evalIR(mc.valorIR, x) || 0 : mc.valor ? valorCampo(x, mc.valor.n) : 1; d[k] = mc.extremoPor ? (k in d ? Math[mc.extremoPor](d[k], val) : val) : (d[k] || 0) + val; n[k] = (n[k] || 0) + 1; } if (mc.promedioPor) for (const k of Object.keys(d)) d[k] = d[k] / n[k]; return d; }
      if (mc.tipo === 'porcentaje') return agr(o).length ? lista.length * 100 / agr(o).length : 0;
      if (mc.tipo === 'existe') return lista.length > 0;
      if (mc.tipo === 'todos') { const dom = filtrar(agr(o), (mc.filtro || []).filter(f => f.t === 'es'), args), pr = (mc.filtro || []).filter(f => f.t !== 'es'); return filtrar(dom, pr, args).length === dom.length; }
      if (mc.tipo === 'distintos') { const vs = []; for (const x of lista) { const k = valorCampo(x, mc.clave.n); if (!vs.includes(k)) vs.push(k); } return mc.contar ? vs.length : vs; }
      if (mc.tipo === 'maxpor' || mc.tipo === 'minpor') {
        const d = new Map(); for (const x of lista) { const k = valorCampo(x, mc.clave.n); d.set(k, (d.get(k) || 0) + (mc.valorIR ? evalIR(mc.valorIR, x) || 0 : 1)); }
        const ks = [...d.keys()]; if (!ks.length) return null;
        let mejor = ks[0]; for (const k of ks) if (mc.tipo === 'maxpor' ? d.get(k) > d.get(mejor) : d.get(k) < d.get(mejor)) mejor = k;
        return mc.devuelveDe && mejor && mejor.k === 'obj' ? valorCampo(mejor, mc.devuelveDe) : mejor && mejor.k === 'obj' ? mejor : String(mejor);
      }
      return undefined;
    }
    const valorPy = v => v == null ? null : v.k === 'num' ? v.v : v.k === 'str' ? v.v : v.k === 'bool' ? v.v : v.k === 'none' ? null : v.k === 'approx' ? valorPy(v.v) : v;
    // el valor de algo del test según el modelo (o «undefined» si no se sabe)
    function valorTest(v) {
      if (!v) return undefined;
      if (v.k !== 'sym') return v.k === 'obj' ? v : valorPy(v);
      if (v.op === 'call') {
        const o = valorTest(v.obj);
        if (!o || o.k !== 'obj') return undefined;
        if (o.clase === colectorN) { const mc = metCol.find(x => x.n === v.n); return mc ? llamarCol(o, mc, v.args, v) : undefined; }
        return llamarMet(o, v.n);
      }
      if (v.op === 'attr') { const o = valorTest(v.obj); if (o && o.k === 'obj') { if (o.clase === colectorN && v.n === listaN) return { k: 'lista', items: agr(o) }; if (o.clase === colectorN) { const i = (campos[colectorN] || []).findIndex(c => c.n === v.n); return i < 0 ? undefined : o.acciones && o.acciones.length ? valorCampo(o, v.n) : valorPy(o.args[i]); } return valorCampo(o, v.n); } return undefined; }
      if (v.op === 'len') { const a = valorTest(v.a); return a && a.k === 'lista' ? a.items.length : undefined; }
      if (v.op === 'isinstance') { const o = valorTest(v.a); return o && o.k === 'obj' ? (o.clase === v.c || v.c === baseN) : undefined; }
      if (v.op === 'str') { const o = valorTest(v.a); return o && o.k === 'obj' && modelo.strDe[o.clase] ? modelo.strDe[o.clase](o) : undefined; }
      return undefined;
    }
    const igual = (a, b, approx) => {
      if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) <= (approx ? Math.max(1e-6 * Math.abs(b), 1e-9) : 1e-9);
      // una lista del modelo contra una del test: los mismos objetos, en el mismo orden
      if (a && a.k === 'lista' && b && b.k === 'list') return a.items.length === b.items.length && a.items.every((x, i) => x === b.items[i]);
      // una lista de valores («["DEL", "DEF", "ARQ"]») y un diccionario («{"Rojo": 26, "Azul": 26}»)
      const pv = x => x && (x.k === 'str' || x.k === 'num' || x.k === 'bool') ? x.v : x;
      if (a && a.k === 'list' && b && b.k === 'list') return a.items.length === b.items.length && a.items.every((x, i) => igual(pv(x), pv(b.items[i]), approx));
      if (a && typeof a === 'object' && !a.k && b && b.k === 'dict' && Array.isArray(b.pares)) return Object.keys(a).length === b.pares.length && b.pares.every(([k, v]) => String(pv(k)) in a && igual(a[String(pv(k))], pv(v), approx));
      return a === b;
    };
    function comprobar(soloDe) {
      let ok = 0, total = 0;
      const fallan = [];
      for (const a of T.asserts) {
        if (soloDe && !soloDe(a)) continue;
        fotoActual = a.foto || null;
        const izq = valorTest(a.a);
        let bien;
        if (a.op === '==' || a.op === 'is' || a.op === '!=' || a.op === 'is not') {
          const der = a.b.k === 'sym' ? valorTest(a.b) : valorPy(a.b);
          if (der === undefined) continue;
          if (izq === undefined) { if (a.a.k === 'sym' && a.a.op === 'call' && a.a.obj && a.a.obj.k === 'obj' && !metCol.some(mc => mc.n === a.a.n && mc.especial && !/^(cuenta|suma)$/.test(mc.especial))) { total++; fallan.push(a); } continue; }
          bien = igual(izq, der, a.b.k === 'approx'); if (a.op === '!=' || a.op === 'is not') bien = !bien;
        } else if (a.op === 'in' || a.op === 'not in') {
          // «"900.00" in str(atencion)»
          const aguja = valorPy(a.a), pajar = valorTest(a.b);
          if (typeof aguja !== 'string' || typeof pajar !== 'string') continue;
          bien = pajar.includes(aguja); if (a.op === 'not in') bien = !bien;
        } else if (a.op === 'truthy' || a.op === 'falsy') { if (izq === undefined) continue; bien = a.op === 'truthy' ? !!izq : !izq; }
        else if (['>', '<', '>=', '<='].includes(a.op)) { const der = valorPy(a.b); if (izq === undefined || der == null) continue; bien = a.op === '>' ? izq > der : a.op === '<' ? izq < der : a.op === '>=' ? izq >= der : izq <= der; }
        else continue;
        total++; if (bien) ok++; else fallan.push(a);
      }
      fotoActual = null;
      return { ok, total, fallan };
    }
    // para cada método de cada subclase: la primera lectura que cumple sus asserts
    const assertDe = (sub, m) => a => a.a.k === 'sym' && a.a.op === 'call' && a.a.n === m && a.a.obj && a.a.obj.k === 'obj' && a.a.obj.clase === sub;
    for (const sub of subsN) for (const m of Object.keys(metodosEnt[sub])) {
      const cands = metodosEnt[sub][m] || [];
      const r0 = comprobar(assertDe(sub, m));
      if (r0.total && r0.ok === r0.total) continue;
      let listo = false;
      for (const c of cands.slice(1).concat(variantes(cands))) { elegido[sub + '.' + m] = c; const r = comprobar(assertDe(sub, m)); if (r.total && r.ok === r.total) { listo = true; break; } }
      if (!listo) { elegido[sub + '.' + m] = cands[0] || null; if (!cands.length) avisos.push(`${sub}.${m}(): no encontré en el enunciado cómo se calcula.`); else if (r0.total) avisos.push(`${sub}.${m}(): la cuenta que leí del enunciado no da lo que espera el test; revisala.`); }
    }
    // lo que devuelve cada método «el más/el menos»: si el test compara con un texto, ese dato; si mira sus atributos, el objeto
    for (const mc of metCol.filter(x => x.tipo === 'max' || x.tipo === 'min')) {
      const usos = T.asserts.filter(a => a.a.k === 'sym' && a.a.op === 'call' && a.a.n === mc.n && a.b && a.b.k === 'str');
      const atributos = T.asserts.some(a => JSON.stringify(a.a, (k, v) => k === 'obj' || k === 'a' ? (v && v.k === 'sym' && v.n === mc.n ? 'ES' : v) : v).includes('ES'));
      if (usos.length) {
        const dev0 = mc.devuelve; mc.devuelve = null;
        const o = valorTest(usos[0].a.obj), gan = o ? llamarCol(o, mc) : null;
        mc.devuelve = dev0;
        if (gan && gan.k === 'obj') {
          const esperado = usos[0].b.v, cs = todosCampos(gan.clase);
          const uno = cs.find(c => String(valorCampo(gan, c.n)) === esperado);
          if (uno) mc.devuelve = [uno.n];
          else { const toks = esperado.split(' '); const dos = toks.map(tk => (cs.find(c => String(valorCampo(gan, c.n)) === tk) || {}).n); if (dos.every(Boolean)) mc.devuelve = dos; }
        }
      } else if (atributos) mc.devuelve = null;
    }
    // __str__: lo que espera el test («"1 1"» es número y tipo)
    for (const a of T.asserts) {
      if (!(a.a.k === 'sym' && a.a.op === 'str' && a.b.k === 'str')) continue;
      let o = valorTest(a.a.a);
      if (!o || o.k !== 'obj') continue;
      const toks = a.b.v.split(' ');
      const valores = todosCampos(o.clase).map(c => ({ e: C(c.n), v: valorCampo(o, c.n) })).concat(nombresMet.map(m => ({ e: MET(m), v: llamarMet(o, m) })));
      const usadas = new Set();
      const partes = toks.map(tk => { const x = valores.find(x => String(x.v) === tk && !usadas.has(x)); if (x) usadas.add(x); return x && x.e; });
      if (partes.every(Boolean)) { modelo.strFmt = partes; modelo.strDe = Object.fromEntries(subsN.map(n => [n, oo => modelo.strFmt.map(p => String(evalIR(p, oo))).join(' ')])); }
      else if (!modelo.strTpl) {
        // «AR100 - Salta - $52500.00»: el texto con sus datos adentro (los números, también con 2 decimales)
        const reps = valores.filter(x => x.v != null && typeof x.v !== 'object').flatMap(x => {
          const r = [{ e: x.e, s: String(x.v) }];
          if (typeof x.v === 'number') r.push({ e: x.e, s: x.v.toFixed(2), fmt: '.2f' });
          return r;
        }).filter(r => r.s.length >= 2 || /^[A-Za-z]$/.test(r.s)).sort((p, q) => q.s.length - p.s.length);
        const tpl = []; let i = 0, lit = '';
        const esp = a.b.v;
        while (i < esp.length) {
          const r = reps.find(r => esp.startsWith(r.s, i) && !/[A-Za-z0-9]/.test(esp[i + r.s.length] || ' ') && !/[A-Za-z0-9]/.test(esp[i - 1] || ' '));
          if (r) { if (lit) tpl.push({ lit }); lit = ''; tpl.push({ e: r.e, fmt: r.fmt || '' }); i += r.s.length; }
          else lit += esp[i++];
        }
        if (lit) tpl.push({ lit });
        if (tpl.some(p => p.e)) modelo.strTpl = tpl;
      }
    }
    // sin un assert de str: el formato que dice el enunciado («Cada vuelo se muestra como «<código> - <destino> - $<precio del pasaje con 2 decimales>»»)
    if (!modelo.strFmt && !modelo.strTpl) {
      const mt = texto.match(/(?:se\s+muestra|se\s+muestran|se\s+imprime|se\s+ve|mostrarse|formato)[^«"\n]{0,40}[«"“]([^»"”\n]*<[^>]+>[^»"”\n]*)[»"”]/i);
      if (mt) {
        const tpl = [];
        for (const p of mt[1].split(/(<[^>]+>)/).filter(Boolean)) {
          if (!/^<.*>$/.test(p)) { tpl.push({ lit: p }); continue; }
          const d = bajo(p.slice(1, -1)), dos = /\b2\s+decimales|dos\s+decimales/.test(d), dd = d.replace(/\s+con\s+(?:2|dos)\s+decimales/, '');
          const met = nombresMet.find(mm => palabrasDe(mm).filter(w => !VACIAS.has(w)).every(w => dd.split(/\s+/).some(y => mismaPal(y, w))));
          const c = met ? null : campoDe(dd, subsN[0]);
          if (!met && !c) { tpl.length = 0; break; }
          tpl.push({ e: met ? MET(met) : C(c.n), fmt: dos ? '.2f' : '' });
        }
        if (tpl.some(p => p.e)) modelo.strTpl = tpl;
      }
    }
    if (modelo.strTpl) modelo.strDe = Object.fromEntries(subsN.map(n => [n, oo => modelo.strTpl.map(p => p.lit != null ? p.lit : (v => p.fmt === '.2f' && typeof v === 'number' ? v.toFixed(2) : String(v))(evalIR(p.e, oo))).join('')]));
    if (!modelo.strFmt) {
      const valorStr = (o, p) => {
        if (p.lit != null) return p.lit;
        if (p.met) { const v = llamarMet(o, p.met); return typeof v === 'number' ? v.toFixed(2) : String(v); }
        const c = p.campo, v = valorCampo(o, c.n);
        if (v && v.k === 'obj') return modelo.strDe[v.clase] ? modelo.strDe[v.clase](v) : '';
        if (c.etiquetas) return c.etiquetas[v] != null ? c.etiquetas[v] : String(v);
        if (c.tipo === 'bool') return v ? 'sí' : 'no';
        if (c.tipo === 'float' && typeof v === 'number') return v.toFixed(2);
        return String(v);
      };
      for (const n of Object.keys(strPartes)) if (!(modelo.strTpl && subsN.includes(n))) modelo.strDe[n] = o => strPartes[n].map(p => valorStr(o, p)).join('');
      if (colectorN) modelo.strDe[colectorN] = o => [o.args[0] ? String(valorPy(o.args[0])) : colectorN].concat(o.agregados.map(x => modelo.strDe[x.clase] ? modelo.strDe[x.clase](x) : '')).join('\n');
      // el contenedor: sus datos, el estado (el del principio: la comprobación no sigue los cambios) y lo que lleva
      if (colectorN && cont) modelo.strDe[colectorN] = o => [`${colectorN} ${o.args[0] ? String(valorPy(o.args[0])) : ''}`].concat(cont.inicial ? [cont.labels[cont.inicial]] : [], [`${palabrasDe(listaN).join(' ')}: ${agr(o).length}`]).join(' - ');
    }
    for (const mc of metCol) {
      if (!(mc.params || []).length || !filas.length) continue;
      const colDe = c => { const cc = todosCampos(subsN[0]).find(x => x.n === c); return cc && cc.col != null ? { cc, vs: filas.map(f => (f[cc.col] || '').trim()).filter(Boolean) } : null; };
      if (mc.tipo === 'buscar') { const d = colDe(mc.clave.n); if (d) mc.ejemplos = [d.cc.tipo === 'str' ? JSON.stringify(d.vs[0]) : d.vs[0]]; }
      const pa = (mc.filtro || []).find(x => x.t === 'param');
      if (pa) { const d = colDe(pa.n); if (d) mc.ejemplos = [d.cc.tipo === 'str' ? JSON.stringify(d.vs[0]) : d.vs[0]]; }
      const en = (mc.filtro || []).find(x => x.t === 'entre');
      if (en && en.e && en.e.t === 'campo') { const d = colDe(en.e.n); if (d) { const ns = d.vs.map(Number).filter(x => !isNaN(x)).sort((a, b) => a - b); if (ns.length) mc.ejemplos = [String(ns[Math.floor(ns.length / 4)]), String(ns[Math.floor(3 * ns.length / 4)])]; } }
    }
    const comprobacion = comprobar();
    if (comprobacion.total && comprobacion.ok < comprobacion.total) avisos.push(`El modelo no cumple ${comprobacion.total - comprobacion.ok} de las ${comprobacion.total} comprobaciones del test: revisá esos métodos.`);
    modelo.elegido = elegido;
    // sin test, si en el contenedor de ejemplo algo no entraría nunca, su máximo sale de los datos: lo que pesan (o cuestan)
    // todas las cosas del CSV, repartido entre los contenedores y redondeado (así el ejemplo reparte de verdad)
    if (ejemploAuto && cont && cont.agregar && cont.agregar.limite && !cont.agregar.limite.porCant) {
      const armar = (sub, d) => ({ k: 'obj', clase: sub, attrs: {}, args: campos[sub].map(c => { const x = (d[c.col] || '').trim();
        return c.tipo === 'int' ? { k: 'num', v: parseInt(x, 10) } : c.tipo === 'float' ? { k: 'num', v: parseFloat(x), real: true } : c.tipo === 'bool' ? { k: 'bool', v: /^(true|1|si|sí|s|verdadero)$/i.test(x) } : { k: 'str', v: x }; }) });
      const objs = [];
      if (Object.keys(csvDe).length) { for (const sub of subsN) if (csvDe[sub]) for (const d of infoCsv[csvDe[sub]].filas) objs.push(armar(sub, d)); }
      else for (const d of filas) { const sub = Object.keys(tipoDeSub).length ? tipoDeSub[(d[colTipo] || '').trim()] : subsN.length === 1 ? subsN[0] : null; if (sub) objs.push(armar(sub, d)); }
      const vals = objs.map(o => { try { return llamarMet(o, cont.agregar.limite.item); } catch (e) { return null; } }).filter(v => typeof v === 'number' && isFinite(v) && v > 0);
      const j = (campos[colectorN] || []).findIndex(c => c.n === cont.agregar.limite.campo);
      // (solo si el de ejemplo no sirve: algo no entraría nunca)
      const ej0 = cont.ejemplo[j] && cont.ejemplo[j].k === 'num' ? cont.ejemplo[j].v : 0;
      if (vals.length && j >= 0 && Math.max(...vals) > ej0) {
        const tot = vals.reduce((a, b) => a + b, 0) / (cont.cuantos || 3), p = 10 ** Math.floor(Math.log10(tot));
        cont.ejemplo = cont.ejemplo.slice(); cont.ejemplo[j] = { k: 'num', v: Math.max(Math.ceil(tot / p) * p, Math.ceil(Math.max(...vals))), real: true };
      }
    }
    // Lo que muestra el main con el CSV, calculado acá (sin Python): así se ve también lo que el test no prueba
    // (lo marcado «sinTest» sale solo del enunciado). Con varios CSV o clases adentro de otras, no se calcula
    const resultados = (() => {
      try {
        if (!nColectorFinal || variosCsv || cont || (componentes || []).length || !csvT || !subsN.length) return null;
        const filas = csvT.split('\n').filter(l => l.trim());
        if (conEncabezado) filas.shift();
        const codigos = Object.keys(tipoDeSub), objs = [];
        for (const l of filas) {
          const d = l.split(sep), sub = codigos.length ? tipoDeSub[(d[colTipo] || '').trim()] : subsN.length === 1 ? subsN[0] : null;
          if (!sub) continue;
          const args = campos[sub].map(c => { const x = (d[c.col] || '').trim();
            return c.tipo === 'int' ? { k: 'num', v: parseInt(x, 10) } : c.tipo === 'float' ? { k: 'num', v: parseFloat(x), real: true } : c.tipo === 'bool' ? { k: 'bool', v: /^(true|1|si|s\u00ed|s|verdadero)$/i.test(x) } : { k: 'str', v: x }; });
          if (args.some(a => a.k === 'num' && Number.isNaN(a.v))) return null;
          objs.push({ k: 'obj', clase: sub, args, attrs: {} });
        }
        if (!objs.length) return null;
        if (limiteAgregar) { const i = (campos[colectorN] || []).findIndex(c => c.n === limiteAgregar.campo), cap = i >= 0 && argsMain[i] ? valorPy(argsMain[i]) : null; if (typeof cap === 'number') objs.splice(cap); }
        const col = { k: 'obj', clase: nColectorFinal, args: argsMain, agregados: objs };
        const nombreDe = o => { const c = campos[o.clase].find(x => x.tipo === 'str' && !/tipo|codigo/.test(x.n)); return c ? valorCampo(o, c.n) : o.clase; };
        // igual que lo imprime Python: un objeto con su __str__, un diccionario con {'clave': valor}
        const repr = x => x == null ? 'None' : typeof x === 'string' ? `'${x}'` : typeof x === 'boolean' ? (x ? 'True' : 'False') : String(x);
        const fmt = v => v == null ? 'None' : v && v.k === 'list' ? '[' + v.items.map(x => repr(x && x.k ? x.v : x)).join(', ') + ']' : Array.isArray(v) ? '[' + v.map(repr).join(', ') + ']' : typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toFixed(2)) : typeof v === 'boolean' ? (v ? 'True' : 'False')
          : v.k === 'obj' ? (modelo.strDe[v.clase] ? modelo.strDe[v.clase](v) : nombreDe(v)) : v.k === 'lista' ? `${v.items.length}`
          : typeof v === 'object' ? '{' + Object.entries(v).map(([k, x]) => `${repr(k)}: ${repr(x)}`).join(', ') + '}' : String(v);
        const leg = tituloDe;
        // un diccionario como lo escribe Python: las claves en el orden en que aparecen, y 75660.0 si el número es real
        // (sale de un dato con decimales o de una cuenta con un factor como 1.3); si es entero, 35000
        const real = (ir, clase, vistos = new Set()) => {
          if (!ir) return false;
          if (ir.t === 'campo') return ((campos[clase] || []).find(c => c.n === ir.n) || {}).tipo === 'float';
          if (ir.t === 'num') return !!ir.real || !Number.isInteger(ir.v);
          if (ir.t === 'bin') return ir.op === '/' || real(ir.a, clase, vistos) || real(ir.b, clase, vistos);
          if (ir.t === 'si') return real(ir.a, clase, vistos) || real(ir.b, clase, vistos);
          // max(100, 0.5 * mb): en Python sale real cuando gana la cuenta con decimales
          if (ir.t === 'tope') return real(ir.a, clase, vistos) || real(ir.v, clase, vistos);
          if (ir.t === 'pasos') return real(ir.inicio, clase, vistos) || ir.pasos.some(p => real(p.v, clase, vistos));
          if (ir.t === 'otra') return real(elegido[ir.sub + '.' + ir.metodo], ir.sub, vistos);
          if (ir.t === 'met') { const k = clase + '.' + ir.n; if (vistos.has(k)) return false; vistos.add(k); if (elegido[k]) return real(elegido[k], clase, vistos); const ax = auxiliares.find(x => x.n === ir.n); return ax ? real(ax.ir, clase, vistos) : true; }
          return false;
        };
        const fmtDe = (mc, v) => {
          if (mc.tipo !== 'por' || !v || typeof v !== 'object' || v.k) return fmt(v);
          const ir = mc.valorIR || (mc.valor ? C(mc.valor.n) : null), deTipo = mc.clave && mc.clave.n === '__tipo__';
          const clave = x => String(deTipo ? x.clase : valorCampo(x, mc.clave && mc.clave.n));
          const items = filtrar(objs, mc.filtro || []), orden = [...new Set(items.map(clave))];
          const entera = !deTipo && ((campos[subsN[0]] || []).find(c => c.n === (mc.clave && mc.clave.n)) || {}).tipo === 'int';
          return '{' + orden.filter(k => k in v).map(k => { const x = v[k], r = ir && items.some(o => clave(o) === k && real(ir, o.clase));
            return `${entera ? k : repr(k)}: ${(r || mc.promedioPor) && Number.isInteger(x) ? x.toFixed(1) : repr(x)}`; }).join(', ') + '}';
        };
        const cada = mostrarCada ? [{ titulo: mostrarCada, valor: (modelo.strDe[objs[0].clase] ? modelo.strDe[objs[0].clase](objs[0]) : nombreDe(objs[0])) + (objs.length > 1 ? ` … y ${objs.length - 1} más` : ''), lista: true }] : [];
        return [...cada, { titulo: `Cantidad de ${listaN.replace(/_/g, ' ')}`, valor: String(objs.length) },
          ...metCol.filter(mc => !(mc.params || []).length).map(mc => { const v = llamarCol(col, mc, []); return { titulo: leg(mc), valor: (['suma', 'promedio', 'porcentaje'].includes(mc.tipo) || mc.decimales) && typeof v === 'number' ? v.toFixed(2)
            : v && v.k === 'lista' ? (v.items.length ? fmt(v.items[0]) + (v.items.length > 1 ? ` … y ${v.items.length - 1} más` : '') : '(ninguno)') : fmtDe(mc, v), lista: !!(v && v.k === 'lista'), sinTest: !!mc.sinTest }; })];
      } catch (e) { return null; }
    })();
    if (!resultados) {
      const sinProbar = metCol.filter(mc => mc.sinTest).map(mc => mc.n + '()');
      if (sinProbar.length) avisos.push(`El test no prueba ${sinProbar.length === 1 ? sinProbar[0] : sinProbar.slice(0, -1).join(', ') + ' ni ' + sinProbar.slice(-1)}: ${sinProbar.length === 1 ? 'sale' : 'salen'} solo del enunciado.`);
    }
    const archivos = escribir(modelo);
    // el test busca un archivo en minúscula («camion.py») y el módulo empieza con mayúscula (Camion.py): en Linux no lo encuentra
    const enMinuscula = [...new Set(Object.values(tests || {}).flatMap(t => [...String(t).matchAll(/["']([a-z_][a-z0-9_]*)\.py["']/g)].map(m => m[1])))]
      .filter(n => !archivos[n + '.py'] && Object.keys(archivos).some(a => a.toLowerCase() === n + '.py'));
    if (enMinuscula.length) avisos.push(`El test busca ${enMinuscula.map(n => n + '.py').join(' y ')} en minúscula. En Windows y Mac anda así; en Linux, copiá ${enMinuscula.map(n => Object.keys(archivos).find(a => a.toLowerCase() === n + '.py')).join(' y ')} con el nombre en minúscula.`);
    return { archivos, avisos, resultados, carpetaCsv: carpeta, comprobacion: { ok: comprobacion.ok, total: comprobacion.total, fallan: comprobacion.fallan.map(a => `línea ${a.l}: ${TestLee.texto(a.a)} ${a.op} ${a.b ? TestLee.texto(a.b) : ''}`) }, modelo, test: T };
  }
  // otras lecturas de una regla: el límite incluido o no, el redondeo del porcentaje
  function variantes(cands) {
    const out = [];
    const cambiar = (ir, f) => { const x = f(ir); if (x) return x; if (!ir || typeof ir !== 'object') return ir; const c = { ...ir }; for (const k of ['a', 'b', 'c', 'e']) if (c[k]) c[k] = cambiar(c[k], f); return c; };
    for (const c of cands) {
      out.push(cambiar(c, ir => ir.t === 'cmp' && ir.op === '<' ? { ...ir, op: '<=' } : ir.t === 'cmp' && ir.op === '>' ? { ...ir, op: '>=' } : null));
      out.push(cambiar(c, ir => ir.t === 'cmp' && ir.op === '<=' ? { ...ir, op: '<' } : ir.t === 'cmp' && ir.op === '>=' ? { ...ir, op: '>' } : null));
    }
    return out;
  }

  // ───────── El código Python
  function escribir(M) {
    const archivos = {};
    // un dato que se llama igual que un método («peso» y peso()) se guarda con guion bajo: self._peso
    const choca = new Set(Object.values(M.metodosEnt || {}).flatMap(o => Object.keys(o)));
    const at = n => choca.has(n) ? '_' + n : n;
    // encapsulado: cada dato en self._dato, con su propiedad para leerlo y cambiarlo (como en el diagrama: atributos privados)
    const enc = !!M.encapsular, guarda = n => enc || choca.has(n) ? '_' + n : n;
    const propiedades = ns => enc ? ns.filter(n => !choca.has(n)).flatMap(n => ['', '    @property', `    def ${n}(self):`, `        return self._${n}`, '', `    @${n}.setter`, `    def ${n}(self, valor):`, `        self._${n} = valor`]) : [];
    const py = (ir, yo = 'self') => {
      switch (ir.t) {
        case 'num': return Number.isInteger(ir.v) ? String(ir.v) : String(ir.v);
        case 'txt': return JSON.stringify(ir.v);
        case 'campo': return `${yo}.${at(ir.n)}`;
        case 'met': return `${yo}.${ir.n}()`;
        case 'otra': { if (M.baseConcreta && ir.sub === M.baseN && yo === 'self') return `super().${ir.metodo}()`; const e = M.elegido[ir.sub + '.' + ir.metodo]; return e ? py(e, yo) : '0'; }
        case 'bin': { const a = py(ir.a, yo), b = py(ir.b, yo); const pa = ir.a.t === 'bin' && prec(ir.a.op) < prec(ir.op) ? `(${a})` : a; const pb = ir.b.t === 'bin' && prec(ir.b.op) <= prec(ir.op) && !(ir.op === '+' && ir.b.op === '+') ? `(${b})` : b; return `${pa} ${ir.op} ${pb}`; }
        case 'si': return `(${py(ir.a, yo)} if ${py(ir.c, yo)} else ${py(ir.b, yo)})`;
        case 'cmp': return `${py(ir.a, yo)} ${ir.op} ${py(ir.b, yo)}`;
        case 'no': return `not ${py(ir.e, yo)}`;
        case 'de': return `${yo}.${ir.obj}.${ir.n}`;
        case 'tope': return `${ir.fn}(${py(ir.v, yo)}, ${py(ir.a, yo)})`;
        case 'ceil': return `math.ceil(${py(ir.a, yo)})`;
        case 'y': return ir.xs.map(x => py(x, yo)).join(' and ');
        case 'len': return `len(${yo}.${ir.n})`;
        case 'dias': return ir.fmt === 'hm' ? `(datetime.strptime(${yo}.${ir.hasta}, "%H:%M") - datetime.strptime(${yo}.${ir.desde}, "%H:%M")).seconds ${ir.unidad === 'horas' ? '/ 3600' : '// 60'}` : ir.fmt === 'iso' ? `(date.fromisoformat(${yo}.${ir.hasta}) - date.fromisoformat(${yo}.${ir.desde})).days` : `(datetime.strptime(${yo}.${ir.hasta}, "%d/%m/%Y") - datetime.strptime(${yo}.${ir.desde}, "%d/%m/%Y")).days`;
        default: return '0';
      }
    };
    // un método: una línea con el return o, si la cuenta va en pasos, cada paso con su if
    const cuerpoMetodo = (ir, sangria) => {
      if (!ir) return [sangria + 'return None  # no está en el enunciado: completalo'];
      if (ir.t === 'accion') return [].concat(ir.positiva ? [`${sangria}if ${ir.param} <= 0:`, `${sangria}    raise ${ir.exc}("${palabrasDe(ir.param).join(' ')} tiene que ser mayor a cero")`] : [],
        ir.alcanza && ir.op === '-' ? [`${sangria}if ${ir.param} > self.${ir.campo}:`, `${sangria}    raise ${ir.exc}("No alcanza ${/a$/.test(palabrasDe(ir.campo)[0]) ? 'la' : 'el'} ${palabrasDe(ir.campo).join(' ')}: hay " + str(self.${ir.campo}))`] : [],
        ir.hasta && ir.op === '-' ? [`${sangria}if self.${ir.campo} - ${ir.param} < -self.${ir.hasta}:`, `${sangria}    raise ${ir.exc}("No se puede pasar ${/a$/.test(palabrasDe(ir.hasta)[0]) ? 'la' : 'el'} ${palabrasDe(ir.hasta).join(' ')}")`] : [],
        [`${sangria}self.${ir.campo} ${ir.op}= ${ir.param}`]);
      if (ir.t !== 'pasos') return [sangria + 'return ' + py(ir)];
      const v = palabrasDe(ir.inicio.n || 'importe')[0] || 'importe', ls = [`${sangria}${v} = ${py(ir.inicio)}`];
      ir.pasos.forEach((p, i) => {
        const op = p.op === '*' ? '*=' : p.op === '-' ? '-=' : '+=';
        if (!p.cond) { ls.push(`${sangria}${v} ${op} ${py(p.v)}`); return; }
        const ant = ir.pasos[i - 1], mismo = ant && ant.cond && ant.cond.t === 'cmp' && p.cond.t === 'cmp' && JSON.stringify(ant.cond.a) === JSON.stringify(p.cond.a);
        ls.push(`${sangria}${mismo ? 'elif' : 'if'} ${py(p.cond)}:`, `${sangria}    ${v} ${op} ${py(p.v)}`);
      });
      ls.push(`${sangria}return ${v}`);
      return ls;
    };
    const prec = op => op === '+' || op === '-' ? 1 : 2;
    const metodosDe = sub => Object.keys(M.metodosEnt[sub] || {});
    const todosMet = [...new Set(M.subsN.flatMap(metodosDe))];
    // en la base, abstractos, solo los que tienen todas las subclases
    const enLaBase = todosMet.filter(m => M.subsN.length && M.subsN.every(sb => metodosDe(sb).includes(m)) && (() => {
      const irs = M.subsN.map(sb => JSON.stringify(M.elegido[sb + '.' + m] || null));
      return irs[0] !== 'null' && irs.every(x => x === irs[0]) && (/"t":"accion"|"t":"dias"/.test(irs[0]) || /"t":"met"/.test(irs[0]) && !/"t":"otra"/.test(irs[0]));
    })());
    const firma = ir => ir && ir.t === 'accion' ? `self, ${ir.param}` : 'self';
    const abstractos = M.baseConcreta ? [] : todosMet.filter(m => M.subsN.every(sb => metodosDe(sb).includes(m)) && !enLaBase.includes(m));
    // «SINTOMAS = {1: "corazon", …}»: el nombre de cada valor, para mostrarlo
    const constante = c => { const ws = palabrasDe(c); ws[0] = plural(ws[0]); return ws.join('_').toUpperCase(); };
    const etiquetasDe = n => Object.entries((M.etiquetas || {})[n] || {});
    const constantesDe = n => etiquetasDe(n).map(([c, vals]) => `${constante(c)} = {${Object.entries(vals).map(([k, v]) => `${k}: ${JSON.stringify(v)}`).join(', ')}}`);
    const validar = n => ((M.validaciones || {})[n] || []).flatMap(v => v.valores
      ? [`        if ${v.campo} not in ${etiquetasDe(n).some(([c]) => c === v.campo) ? constante(v.campo) : '(' + v.valores.join(', ') + ')'}:`, `            raise ${v.exc}("${palabrasDe(v.campo).join(' ')} inválido: " + str(${v.campo}))`]
      : v.vacio ? [`        if not str(${v.campo}).strip():`, `            raise ${v.exc}("${palabrasDe(v.campo).join(' ')} no puede estar vacío")`]
      : v.estricto ? [`        if ${v.campo} <= ${v.minimo}:`, `            raise ${v.exc}("${palabrasDe(v.campo).join(' ')} tiene que ser mayor a ${v.minimo}: " + str(${v.campo}))`]
      : [`        if ${v.campo} < ${v.minimo}:`, `            raise ${v.exc}("${palabrasDe(v.campo).join(' ')} no puede ser negativo: " + str(${v.campo}))`]);
    const valorPyTxt = d => !d ? 'None' : d.k === 'bool' ? (d.v ? 'True' : 'False') : d.k === 'str' ? JSON.stringify(d.v) : d.k === 'num' ? String(d.v) : 'None';
    // los parámetros del constructor: los últimos que el test a veces no pasa llevan su valor por defecto
    const params = cs => { let desde = cs.length; while (desde > 0 && cs[desde - 1].defecto) desde--; return cs.map((c, j) => j >= desde ? `${c.n}=${valorPyTxt(c.defecto)}` : c.n); };
    const legible = n => palabrasDe(n).map(capital).join(' ');
    const strLegible = n => {
      const ps = (M.strPartes || {})[n];
      if (!ps) return null;
      const t = ps.map(p => {
        if (p.lit != null) return p.lit.replace(/[{}]/g, x => x + x);
        if (p.met) return `{self.${p.met}():.2f}`;
        const c = p.campo;
        if (c.etiquetas) return `{${constante(c.n)}.get(self.${c.n}, self.${c.n})}`;
        if (c.tipo === 'bool') return `{'sí' if self.${c.n} else 'no'}`;
        if (c.tipo === 'float') return `{self.${c.n}:.2f}`;
        return `{self.${c.n}}`;
      }).join('');
      return ['', '    def __str__(self):', `        return f"${t}"`];
    };
    const comunesN = M.comunes.map(c => c.n);
    const imports = new Set();
    const bloques = {};   // módulo → [texto]
    const modulo = n => M.unArchivo || M.modDe(n) || snake(n);
    const poner = (n, t) => { const m = modulo(n); (bloques[m] || (bloques[m] = [])).push({ n, t }); };
    const nombreLegible = n => n.replace(/_/g, ' ');
    // la base
    {
      const ls = M.baseConcreta ? [`class ${M.baseN}:`, `    def __init__(self, ${params(M.comunes).join(', ')}):`] : ['from abc import ABC, abstractmethod', '', '', `class ${M.baseN}(ABC):`, `    def __init__(self, ${params(M.comunes).join(', ')}):`];
      ls.push(...validar(M.baseN));
      for (const c of comunesN) ls.push(`        self.${guarda(c)} = ${c}`);
      if (!comunesN.length) ls[ls.length - 1] = '    def __init__(self):', ls.push('        pass');
      ls.push(...propiedades(comunesN));
      for (const m of abstractos) { ls.push('', '    @abstractmethod', `    def ${m}(${firma(M.elegido[M.subsN[0] + '.' + m])}):`, `        """Cada tipo lo calcula a su manera (polimorfismo)."""`); }
      for (const m of enLaBase) { const ir = M.elegido[M.subsN[0] + '.' + m]; ls.push('', `    def ${m}(${firma(ir)}):`, ...cuerpoMetodo(ir, '        ')); }
      if (M.baseConcreta) for (const m of metodosDe(M.baseN).filter(m => !enLaBase.includes(m))) ls.push('', `    def ${m}(${firma(M.elegido[M.baseN + '.' + m])}):`, ...cuerpoMetodo(M.elegido[M.baseN + '.' + m], '        '));
      for (const a of M.auxiliares) ls.push('', `    def ${a.n}(self):`, `        return ${py(a.ir)}`);
      if (M.strTpl) ls.push('', '    def __str__(self):', `        return f"${M.strTpl.map(p => p.lit != null ? p.lit.replace(/[{}]/g, x => x + x).replace(/"/g, '\\"') : '{' + py(p.e) + (p.fmt ? ':' + p.fmt : '') + '}').join('')}"`);
      else if (M.strFmt) ls.push('', '    def __str__(self):', `        return f"${M.strFmt.map(p => '{' + py(p) + '}').join(' ')}"`);
      else if (M.baseConcreta && strLegible(M.baseN)) ls.push(...strLegible(M.baseN));
      else if (!M.strPartes) ls.push('', '    def __str__(self):', `        return f"{type(self).__name__}: ${comunesN.slice(0, 3).map(c => '{self.' + c + '}').join(' · ')}"`);
      else {
        // la base también se muestra: el tipo, sus datos y lo que calcula cada uno (las subclases lo redefinen con lo suyo)
        const cs = M.comunes.filter(c => !choca.has(c.n)), calc = abstractos.filter(m => !/^(es|esta|tiene|puede|tipo)(_|$)/.test(m));
        const t = ['{type(self).__name__}'].concat(cs.map((c, i) => (i ? `${palabrasDe(c.n).join(' ')}: ` : '') + (c.tipo === 'float' ? `{self.${c.n}:.2f}` : `{self.${c.n}}`))).join(' ')
          + calc.map(m => ` - ${palabrasDe(m).join(' ')}: {self.${m}():.2f}`).join('');
        ls.push('', '    def __str__(self):', `        return f"${t}"`);
      }
      poner(M.baseN, ls.join('\n'));
    }
    // las subclases
    for (const sub of M.subsN.filter(n => n !== M.baseN)) {
      const pr = M.campos[sub].slice(M.comunes.length).map(c => c.n);
      const ls = [`class ${sub}(${M.baseN}):`, `    def __init__(self, ${params(M.campos[sub]).join(', ')}):`, `        super().__init__(${comunesN.join(', ')})`];
      ls.push(...validar(sub));
      for (const c of pr) ls.push(`        self.${guarda(c)} = ${c}`);
      ls.push(...propiedades(pr));
      for (const m of metodosDe(sub).filter(m => !enLaBase.includes(m))) ls.push('', `    def ${m}(${firma(M.elegido[sub + '.' + m])}):`, ...cuerpoMetodo(M.elegido[sub + '.' + m], '        '));
      if (!M.strFmt && !M.strTpl) ls.push(...(strLegible(sub) || []));
      poner(sub, ls.join('\n'));
    }
    for (const n of M.componentes || []) {
      const cs = M.campos[n] || [];
      const ls = [`class ${n}:`, `    def __init__(self${cs.length ? ', ' + params(cs).join(', ') : ''}):`];
      ls.push(...validar(n));
      for (const c of cs) ls.push(`        self.${c.n} = ${c.n}`);
      if (!cs.length) ls.push('        pass');
      ls.push(...(strLegible(n) || []));
      poner(n, ls.join('\n'));
    }
    // el contenedor con reglas: los estados como constantes, subir y bajar con sus validaciones, y cada pedido
    const claseContenedor = () => {
      const K = M.contenedor, C0 = M.colectorN, L = M.listaN, x = snake(M.baseN), v = x[0];
      const datos = M.campos[C0] || [], ls = [`class ${C0}:`];
      const est = k => `${C0}.${k}`;
      if (K.estados.length) {
        ls.push(`    # los estados en que puede estar (el enunciado: ${K.estados.map(e => e.label).join(', ')})`);
        for (const e of K.estados) ls.push(`    ${e.k} = ${JSON.stringify(e.label)}`);
        ls.push('');
      }
      const E = (enc ? '_' : '') + K.attrEstado, LL = (enc ? '_' : '') + L;
      ls.push(`    def __init__(self${datos.map(c => ', ' + c.n).join('')}):`, ...datos.map(c => `        self.${guarda(c.n)} = ${c.n}`));
      if (K.inicial) ls.push(`        self.${E} = ${est(K.inicial)}`);
      ls.push(`        self.${LL} = []`);
      ls.push(...propiedades(datos.map(c => c.n)));
      if (enc) for (const n of (K.inicial ? [K.attrEstado] : []).concat([L])) ls.push('', '    @property', `    def ${n}(self):`, `        return self._${n}`);
      const sumaDe = item => { const m = M.metCol.find(mc => mc.especial === 'suma' && mc.item === item); return m ? `self.${m.n}()` : `sum(${v}.${item}() for ${v} in self.${L})`; };
      const nomBase = palabrasDe(M.baseN).join(' ');
      // subir
      ls.push('', `    def ${M.agregarN}(self, ${x}):`);
      ls.push(`        if not isinstance(${x}, ${M.baseN}):`, `            raise TypeError("Solo se puede ${palabrasDe(M.agregarN)[0]} ${K.base}")`);
      if (K.paraCargar) ls.push(`        if self.${K.attrEstado} != ${est(K.paraCargar)}:`, `            raise ValueError("Para ${palabrasDe(M.agregarN)[0]} ${K.base}, ${K.colector} tiene que estar ${K.labels[K.paraCargar]}")`);
      else if ((K.agregar.estados || []).length) ls.push(`        if ${K.agregar.estados.map(k => `self.${K.attrEstado} != ${est(k)}`).join(' and ')}:`, `            raise ValueError("Para ${palabrasDe(M.agregarN)[0]} ${K.base}, ${K.colector} tiene que estar ${K.agregar.estados.map(k => K.labels[k]).join(' o ')}")`);
      if (K.agregar.limite && K.agregar.limite.porCant) {
        const l = K.agregar.limite;
        ls.push(`        if len(self.${L}) >= self.${l.campo}:`, `            raise ValueError("No se pueden ${palabrasDe(M.agregarN)[0]} más ${palabrasDe(L).join(' ')} que ${palabrasDe(l.campo).join(' ')}")`);
      } else if (K.agregar.limite) {
        const l = K.agregar.limite;
        ls.push(`        if ${sumaDe(l.item)} + ${x}.${l.item}() > self.${l.campo}:`, `            raise ValueError("No se puede superar ${l.etiqueta || palabrasDe(l.campo).join(' ')}")`);
      }
      ls.push(`        self.${LL}.append(${x})`);
      // bajar
      if (K.quitarN) {
        const cs = (K.quitar.estados || []).map(k => `self.${K.attrEstado} != ${est(k)}`).concat([`${x} not in self.${L}`]);
        const pide = (K.quitar.estados || []).map(k => `${K.colector} tiene que estar ${K.labels[k]}`).concat([`la ${nomBase} tiene que estar adentro`]);
        ls.push('', `    def ${K.quitarN}(self, ${x}):`, `        if ${cs.join(' or ')}:`, `            raise ValueError("Para ${palabrasDe(K.quitarN)[0]} ${K.base}, ${pide.join(' y ')}")`, `        self.${LL}.remove(${x})`);
      }
      for (const mc of M.metCol) {
        if (mc.especial === 'quitar') continue;
        if (!mc.especial) { ls.push('', `    def ${mc.n}(self${(mc.params || []).map(p => ', ' + p).join('')}):`, '        return None  # no encontré en el enunciado qué hace: completalo'); continue; }
        ls.push('', `    def ${mc.n}(self${['quitarPor', 'accion'].includes(mc.especial) ? (mc.params || []).map(p => ', ' + p).join('') : ''}):`);
        if (mc.especial === 'siguiente') {
          // el primero que llegó sale primero
          ls.push(`        if not self.${L}:`, '            return None', `        ${x} = self.${L}[0]`);
          if (mc.consume) {
            if (mc.consume.valida) ls.push(`        if ${x}.${mc.consume.item} > self.${mc.consume.campo}:`, `            raise ValueError("No ${/s$/.test(mc.consume.campo) ? 'hay' : 'hay'} ${palabrasDe(mc.consume.campo).join(' ')} suficientes: hay " + str(self.${mc.consume.campo}))`);
            ls.push(`        self.${guarda(mc.consume.campo)} -= ${x}.${mc.consume.item}`);
          }
          ls.push(`        self.${LL}.pop(0)`, `        return ${x}`);
          continue;
        }
        if (mc.especial === 'quitarPor') { ls.push(`        self.${LL} = [${v} for ${v} in self.${L} if ${v}.${mc.campo} != ${mc.params[0]}]`); continue; }
        if (mc.especial === 'accion') { ls.push(...cuerpoMetodo(mc.ir, '        ').map(l => l.replace('self.' + mc.ir.campo + ' ', 'self.' + guarda(mc.ir.campo) + ' '))); continue; }
        if (mc.especial === 'estado') {
          if (Array.isArray(mc.desde) && mc.desde.length) ls.push(`        if self.${K.attrEstado} not in (${mc.desde.map(est).join(', ')}${mc.desde.length === 1 ? ',' : ''}):`, `            raise ValueError("${capital(K.colector)} tiene que estar ${mc.desde.map(k => K.labels[k]).join(' o ')}")`);
          else if (mc.desde && !Array.isArray(mc.desde)) ls.push(`        if self.${K.attrEstado} != ${est(mc.desde)}:`, `            raise ValueError("${capital(K.colector)} no está ${K.labels[mc.desde]}")`);
          ls.push(`        self.${E} = ${est(mc.estado)}`);
        }
        else if (mc.especial === 'cuenta') ls.push(`        return len(self.${L})`);
        else if (mc.especial === 'vaciar') {
          if ((mc.estados || []).length) ls.push(`        if ${mc.estados.map(k => `self.${K.attrEstado} != ${est(k)}`).join(' and ')}:`, `            raise ValueError("Para ${palabrasDe(mc.n)[0]} ${K.colector}, tiene que estar ${mc.estados.map(k => K.labels[k]).join(' o ')}")`);
          ls.push(`        self.${LL}.clear()`);
        }
        else if (mc.especial === 'max' || mc.especial === 'min') ls.push(`        if not self.${L}:`, '            return None', `        return ${mc.especial}(self.${L}, key=lambda ${v}: ${v}.${mc.item}())`);
        else if (mc.especial === 'suma') ls.push(`        return sum(${v}.${mc.item}() for ${v} in self.${L})`);
        else if (mc.especial === 'listado') ls.push(`        return "\\n".join(str(${v}) for ${v} in self.${L})`);
        else if (mc.especial === 'condicion') {
          const partes = (mc.conds || []).map(c => c.t === 'estado' ? `self.${K.attrEstado} ${c.neg ? '!=' : '=='} ${est(c.k)}`
            : `${c.item ? sumaDe(c.item) : `len(self.${L})`} ${c.op} ${c.pct ? `${Math.round(c.v * 1e4) / 1e6} * self.${c.campo || 'dato'}` : (c.campo ? `self.${c.campo}` : String(c.v))}`);
          ls.push(partes.length ? `        return ${partes.join(' and ')}` : '        return False  # no encontré la condición en el enunciado: completala');
        }
      }
      // cómo se muestra: sus datos, el estado y lo que lleva
      const sm = M.metCol.find(mc => mc.especial === 'suma'), lim = K.agregar.limite, tope = lim && !lim.porCant && lim.campo;
      const id = datos.find(c => c.tipo === 'int' && /^(numero|codigo|id|nro)/.test(c.n)) || datos.find(c => c.tipo === 'str');
      const etSuma = sm && (palabrasDe(sm.n)[0] === palabrasDe(sm.item)[0] ? palabrasDe(sm.item) : palabrasDe(sm.n)).join(' ');
      const f = [id ? `${C0} {self.${id.n}}` : C0].concat(K.inicial ? [`{self.${K.attrEstado}}`] : [], [`${palabrasDe(L).join(' ')}: {len(self.${L})}${lim && lim.porCant ? ` de {self.${lim.campo}}` : ''}`],
        sm ? [`${etSuma}: {self.${sm.n}():.2f}${tope ? ` de {self.${tope}:.2f}` : ''}`] : []);
      ls.push('', '    def __str__(self):', `        return f"${f.join(' - ')}"`);
      return ls.join('\n');
    };
    // la colección
    if (M.contenedor) poner(M.colectorN, claseContenedor());
    else {
      const datosCol = (M.campos[M.colectorN] || []).map(c => c.n);
      const L = M.listaN, ls = [`class ${M.colectorN}:`, `    def __init__(self${datosCol.map(c => ', ' + c).join('')}):`, ...datosCol.map(c => `        self.${c} = ${c}`), `        self.${L} = []`, '', `    def ${M.agregarN}(self, ${snake(M.baseN)}):`];
      if (M.limiteAgregar) ls.push(`        if len(self.${L}) >= self.${M.limiteAgregar.campo}:`, `            raise ValueError("No quedan ${M.limiteAgregar.texto} libres")`);
      ls.push(`        self.${L}.append(${snake(M.baseN)})`);
      const v = snake(M.baseN)[0];
      let mcAct = null;
      const cond = f => f.t === 'param' ? `${v}.${f.n} == ${(mcAct.params || [])[f.i] || f.n}` : f.t === 'es' ? `isinstance(${v}, ${f.n})` : f.t === 'igual' ? `${v}.${f.n} ${f.neg ? '!=' : '=='} ${JSON.stringify(f.v)}` : f.t === 'campo' ? `${v}.${f.n}` : f.t === 'no' ? `not ${py(f.e, v)}` : f.t === 'met' ? py(f.e, v) : f.t === 'entre' ? `${mcAct.params[f.a]} <= ${py(f.e, v)} <= ${mcAct.params[f.b]}` : f.t === 'cmp' ? `${py(f.e, v)} ${f.op} ${f.v}` : 'True';
      const donde = filtro => filtro.length ? ' if ' + filtro.map(cond).join(' and ') : '';
      // la condición para saltear uno: «if not e.esta_aprobado()» en vez de «if not (not …)»
      const noCumple = f => f.length === 1 && f[0].t === 'no' ? py(f[0].e, v) : f.length === 1 ? `not ${cond(f[0])}` : `not (${f.map(cond).join(' and ')})`;
      for (const mc of M.metCol) {
        mcAct = mc;
        ls.push('', `    def ${mc.n}(self${(mc.params || []).map(x => ', ' + x).join('')}):`);
        const f = mc.filtro || [];
        if (mc.tipo === 'promedio') ls.push(`        valores = [${mc.expr ? py(mc.expr, v) : '0'} for ${v} in self.${L}${donde(f)}]`, '        if not valores:', '            return 0', '        return sum(valores) / len(valores)');
        else if (mc.tipo === 'primero') {
          ls.push(`        for ${v} in self.${L}:`);
          const ret = mc.devuelve ? `${v}.${mc.devuelve[0]}` : v;
          if (f.length) ls.push(`            if ${f.map(cond).join(' and ')}:`, `                return ${ret}`); else ls.push(`            return ${ret}`);
          ls.push(`        return ${mc.sino ? py(mc.sino) : 'None'}`);
        }
        else if (mc.tipo === 'lista') ls.push(`        return [${v} for ${v} in self.${L}${donde(f)}]`);
        else if (mc.tipo === 'libres') ls.push(`        return self.${mc.campo} - len(self.${L})`);
        else if (mc.tipo === 'retirar') ls.push(`        for ${v} in self.${L}:`, `            if ${v}.${mc.campo} == ${mc.params[0]}:`, `                self.${L}.remove(${v})`, `                return ${mc.devuelve ? v + '.' + mc.devuelve[0] : mc.lo ? v : 'None'}`, '        return None');
        else if (mc.tipo === 'todosPor') ls.push('        todos = {}', `        for ${v} in self.${L}:`, `            todos[${v}.${mc.clave.n}] = todos.get(${v}.${mc.clave.n}, True) and ${py(mc.cond, v)}`, `        return ${mc.contar ? 'len([k for k in todos if todos[k]])' : '[k for k in todos if todos[k]]'}`);
        else if (mc.tipo === 'top') ls.push(`        mejores = sorted(self.${L}, key=lambda ${v}: ${py(mc.clave, v)}${mc.desc ? ', reverse=True' : ''})[:${mc.cuantos}]`, `        return [${mc.devuelve ? `${v}.${mc.devuelve[0]}` : v} for ${v} in mejores]`);
        else if (mc.tipo === 'buscar') ls.push(`        for ${v} in self.${L}:`, `            if ${v}.${mc.clave.n} == ${mc.params[0]}:`, `                return ${v}`, '        return None');
        else if (mc.tipo === 'ordenar') ls.push(`        return sorted(self.${L}, key=lambda ${v}: ${mc.clave ? py(mc.clave, v) : '0'}${mc.desc ? ', reverse=True' : ''})`);
        else if (mc.tipo === 'suma') ls.push(`        return sum(${mc.expr ? py(mc.expr, v) : '0'} for ${v} in self.${L}${donde(f)})`);
        else if (mc.tipo === 'cuenta') ls.push(f.length ? `        return len([${v} for ${v} in self.${L}${donde(f)}])` : `        return len(self.${L})`);
        else if (mc.tipo === 'max' || mc.tipo === 'min') {
          const cands = f.length ? 'candidatos' : `self.${L}`;
          if (f.length) ls.push(`        candidatos = [${v} for ${v} in self.${L}${donde(f)}]`);
          if (mc.soloValor) { ls.push(`        if not ${cands}:`, '            return None', `        return ${mc.tipo}(${mc.clave ? py(mc.clave, v) : '0'} for ${v} in ${cands})`); continue; }
          ls.push(`        if not ${cands}:`, '            return None', `        elegido = ${mc.tipo}(${cands}, key=lambda ${v}: ${mc.clave ? py(mc.clave, v) : '0'})`);
          ls.push(`        return ${!mc.devuelve ? 'elegido' : mc.devuelve.length === 1 ? 'elegido.' + mc.devuelve[0] : 'f"' + mc.devuelve.map(c => '{elegido.' + c + '}').join(' ') + '"'}`);
        } else if (mc.tipo === 'distintos') {
          const k = mc.clave.n, vs = snake(plural(k));
          ls.push(`        ${vs} = []`, `        for ${v} in self.${L}:`, `            if ${f.length ? f.map(cond).join(' and ') + ' and ' : ''}${v}.${k} not in ${vs}:`, `                ${vs}.append(${v}.${k})`, `        return ${mc.contar ? `len(${vs})` : vs}`);
        } else if (mc.tipo === 'maxpor' || mc.tipo === 'minpor') {
          // si ya hay un método que cuenta (o suma) por ese dato, se usa; si no, se arma el diccionario acá
          const k = mc.clave.n, igual = M.metCol.find(o => o.tipo === 'por' && o.clave && o.clave.n === k && !(o.filtro || []).length && !o.valor && JSON.stringify(o.valorIR || null) === JSON.stringify(mc.valorIR || null));
          if (igual) ls.push(`        totales = self.${igual.n}()`);
          else {
            ls.push('        totales = {}', `        for ${v} in self.${L}:`);
            if (f.length) ls.push(`            if ${noCumple(f)}:`, '                continue');
            ls.push(`            totales[${v}.${k}] = totales.get(${v}.${k}, 0) + ${mc.valorIR ? py(mc.valorIR, v) : '1'}`);
          }
          ls.push('        if not totales:', '            return None', `        return ${mc.tipo === 'maxpor' ? 'max' : 'min'}(totales, key=totales.get)${mc.devuelveDe ? '.' + mc.devuelveDe : ''}`);
        } else if (mc.tipo === 'por') {
          // la clave: el dato, o el nombre de la subclase («por tipo»)
          const k = mc.clave && mc.clave.n === '__tipo__' ? `type(${v}).__name__` : `${v}.${mc.clave ? mc.clave.n : 'tipo'}`;
          ls.push('        resultado = {}', `        for ${v} in self.${L}:`);
          if (f.length) ls.push(`            if ${noCumple(f)}:`, '                continue');
          if (mc.extremoPor) ls.push(`            valor = ${mc.valorIR ? py(mc.valorIR, v) : '0'}`, `            if ${k} not in resultado or valor ${mc.extremoPor === 'max' ? '>' : '<'} resultado[${k}]:`, `                resultado[${k}] = valor`, '        return resultado');
          else if (mc.promedioPor) { ls[ls.length - (f.length ? 4 : 2)] = '        sumas = {}'; ls.splice(ls.length - (f.length ? 3 : 1), 0, '        cantidades = {}'); ls.push(`            sumas[${k}] = sumas.get(${k}, 0) + ${mc.valorIR ? py(mc.valorIR, v) : '0'}`, `            cantidades[${k}] = cantidades.get(${k}, 0) + 1`, '        return {k: sumas[k] / cantidades[k] for k in sumas}'); }
          else ls.push(`            resultado[${k}] = resultado.get(${k}, 0) + ${mc.valorIR ? py(mc.valorIR, v) : mc.valor ? v + '.' + mc.valor.n : '1'}`, '        return resultado');
        } else if (mc.tipo === 'porcentaje') {
          ls.push(`        if not self.${L}:`, '            return 0', `        return len([${v} for ${v} in self.${L}${donde(f)}]) * 100 / len(self.${L})`);
        } else if (mc.tipo === 'existe') {
          ls.push(f.length ? `        return any(${f.map(cond).join(' and ')} for ${v} in self.${L})` : `        return len(self.${L}) > 0`);
        } else if (mc.tipo === 'todos') {
          const dom = f.filter(x => x.t === 'es'), pr = f.filter(x => x.t !== 'es');
          ls.push(`        return all(${pr.length ? pr.map(cond).join(' and ') : 'True'} for ${v} in self.${L}${donde(dom)})`);
        }
      }
      if (M.strPartes && !M.strFmt) ls.push('', '    def __str__(self):', `        lineas = [${datosCol.length ? `str(self.${datosCol[0]})` : JSON.stringify(M.colectorN)}]`, `        lineas += [str(${v}) for ${v} in self.${L}]`, '        return "\\n".join(lineas)');
      poner(M.colectorN, ls.join('\n'));
    }
    // el main: lee el CSV y muestra cada resultado
    const conv = (c, x) => c.tipo === 'int' ? `int(${x})` : c.tipo === 'float' ? `float(${x})` : c.tipo === 'bool' ? `${x}.strip().lower() in ("1", "true", "si", "sí", "s", "verdadero")` : `${x}.strip()`;
    const archivoCsv = M.csvPrincipal || 'datos.csv';
    const lee = [`def leer_${M.listaN}(nombre_archivo, ${palabrasDe(M.colectorN).join('_')}):`, '    with open(nombre_archivo, encoding="utf-8") as archivo:'];
    if (M.conEncabezado) lee.push('        archivo.readline()   # la primera línea son los títulos');
    lee.push('        for linea in archivo:', '            if not linea.strip():', '                continue', `            datos = linea.strip().split("${M.sep}")`);
    const tipos = Object.entries(M.tipoDeSub);
    const todosConCodigo = M.subsN.every(n => Object.values(M.tipoDeSub).includes(n));
    if (tipos.length > 1) lee.push(`            tipo = datos[${M.colTipo || 0}].strip()`);
    tipos.forEach(([k, sub], i) => {
      const args = M.campos[sub].map(c => conv(c, `datos[${c.col}]`));
      const ultimo = i === tipos.length - 1 && i > 0, sinCond = ultimo && !todosConCodigo;
      const cond = tipos.length > 1 ? `tipo == "${k}"` : `datos[${M.colTipo || 0}].strip() == "${k}"`;
      lee.push(`            ${i === 0 ? 'if' : sinCond ? 'else' : 'elif'}${sinCond ? '' : ' ' + cond}:`, `                ${palabrasDe(M.colectorN).join('_')}.${M.agregarN}(${sub}(${args.join(', ')}))`);
    });
    if (!tipos.length && M.subsN.length) lee.push(`            ${palabrasDe(M.colectorN).join('_')}.${M.agregarN}(${M.subsN[0]}(${M.campos[M.subsN[0]].map(c => conv(c, `datos[${c.col}]`)).join(', ')}))`);
    const rutaCsv = M.carpeta ? `os.path.join(os.path.dirname(os.path.abspath(__file__)), "${M.carpeta}", "${archivoCsv}")` : `"${archivoCsv}"`;
    // si no entra («no quedan lugares libres»), se avisa y se sigue con el resto
    if (M.limiteAgregar) {
      const vc = palabrasDe(M.colectorN).join('_'), re = new RegExp('^(\\s+)' + vc + '\\.' + M.agregarN + '\\((.*)\\)$');
      const i0 = lee.findIndex(l => /^\s+datos = /.test(l));
      for (let i = 0; i < lee.length; i++) { const m = lee[i].match(re); if (m) lee[i] = `${m[1]}objeto = ${m[2]}`; }
      lee.splice(i0 + 1, 0, '            objeto = None');
      lee.push('            if objeto is not None:', '                try:', `                    ${vc}.${M.agregarN}(objeto)`, '                except ValueError as error:', '                    print("No se pudo agregar:", error)');
    }
    const ejCol = (M.argsMain || []).some(a => !a.dicho && a.k !== 'none');
    const main = ['def main():', `    ${palabrasDe(M.colectorN).join('_')} = ${M.colectorN}(${(M.argsMain || []).map(a => a.k === 'none' ? 'None' : TestLee.texto(a)).join(', ')})${ejCol ? '   # valores de ejemplo' : ''}`, `    leer_${M.listaN}(${rutaCsv}, ${palabrasDe(M.colectorN).join('_')})`];
    // el punto de polimorfismo: cada objeto con su importe (su __str__)
    if (M.mostrarCada) { const v = snake(M.baseN)[0]; main.push(`    print("${M.mostrarCada}:")`, `    for ${v} in ${palabrasDe(M.colectorN).join('_')}.${M.listaN}:`, `        print(${v})`); }
    main.push(`    print("Cantidad de ${M.listaN.replace(/_/g, ' ')}:", len(${palabrasDe(M.colectorN).join('_')}.${M.listaN}))`);
    for (const mc of M.metCol) main.push(...lineasMain(M, mc, palabrasDe(M.colectorN).join('_')));
    main.push('', '', 'if __name__ == "__main__":', '    main()');
    // armar los archivos: uno solo (si el test importa todo de un módulo) o uno por clase
    const orden = [...new Set([M.baseN, ...M.subsN, ...(M.componentes || []), M.colectorN])];
    const modulos = [...new Set(orden.map(modulo))];
    const claseDeMod = m => orden.filter(n => modulo(n) === m);
    for (const m of modulos) {
      const ns = claseDeMod(m);
      const deps = new Set();
      for (const n of ns) {
        if (M.subsN.includes(n) && modulo(M.baseN) !== m) deps.add(M.baseN);
        if (n === M.colectorN) for (const f of M.metCol.flatMap(x => x.filtro || [])) if (f.t === 'es' && modulo(f.n) !== m) deps.add(f.n);
        if (n === M.colectorN && M.contenedor && modulo(M.baseN) !== m) deps.add(M.baseN);
      }
      const cab = [];
      const tieneABC = ns.includes(M.baseN) && !M.baseConcreta;
      for (const d of deps) cab.push(`from ${modulo(d)} import ${d}`);
      let cuerpo = ns.map(n => bloques[m].find(b => b.n === n).t).join('\n\n\n');
      if (!tieneABC) cuerpo = cuerpo;
      else cuerpo = cuerpo.replace('from abc import ABC, abstractmethod\n\n\n', '');
      const top = (/\bmath\.ceil\(/.test(cuerpo) ? ['import math'] : []).concat(/date\.fromisoformat/.test(cuerpo) ? ['from datetime import date'] : /datetime\.strptime/.test(cuerpo) ? ['from datetime import datetime'] : []).concat(tieneABC ? ['from abc import ABC, abstractmethod'] : []).concat(cab);
      const cts = ns.flatMap(constantesDe);
      archivos[m + '.py'] = (top.length ? top.join('\n') + '\n\n' + (cts.length ? '' : '\n') : '') + (cts.length ? cts.join('\n') + '\n\n\n' : '') + cuerpo + '\n';
    }
    // el main va en el mismo archivo si es uno solo; si no, en main.py
    const usa = [...new Set([M.colectorN, ...M.subsN])];
    if (M.variosCsv || M.contenedor || Object.keys(M.mainUsa || {}).length) { archivos['main.py'] = mainConFunciones(M, modulo); return archivos; }
    const conOs = M.carpeta ? 'import os\n\n' : '';
    if (M.unArchivo) archivos[M.unArchivo + '.py'] = (conOs && !/^import os/m.test(archivos[M.unArchivo + '.py']) ? conOs : '') + archivos[M.unArchivo + '.py'].replace(/\n$/, '') + '\n\n\n' + lee.join('\n') + '\n\n\n' + main.join('\n') + '\n';
    else archivos['main.py'] = conOs + usa.map(n => `from ${modulo(n)} import ${n}`).sort().join('\n') + '\n\n\n' + lee.join('\n') + '\n\n\n' + main.join('\n') + '\n';
    return archivos;
  }

  // ───────── El main con una función por cosa que se carga (lo que pide el test o, si no, lo que hace falta)
  // cómo muestra el main un pedido: el título sin tildes, las sumas y los promedios con 2 decimales (multiplicar por 1.15
  // deja restos como 2256160.0000000005) y una lista, renglón por renglón
  // el título de un pedido, como lo muestran el main y la página: sin tildes ni aclaraciones entre paréntesis
  const tituloDe = mc => capital((mc.pedido && mc.pedido.titulo ? sinTildes(mc.pedido.titulo) : mc.n).replace(/_/g, ' ').replace(/\s*\([^)]*\)/g, '')).replace(/"/g, '');
  function lineasMain(M, mc, vc, args = '') {
    const tit = tituloDe(mc);
    if (mc.tipo === 'retirar') return [];   // (saca algo: el main no lo hace con valores inventados)
    if (!args && (mc.params || []).length) args = mc.params.map((x, i) => (mc.ejemplos || [])[i] || ((M.llamadasCol || {})[mc.n] || [])[i] || '0').join(', ');
    const llamada = `${vc}.${mc.n}(${args})`, ej = args ? '   # valores de ejemplo' : '';
    if (mc.tipo === 'lista' || mc.tipo === 'ordenar') { const v = snake(M.baseN)[0]; return [`    print("${tit}:")${ej}`, `    for ${v} in ${llamada}:`, `        print(${v})`]; }
    return [((['suma', 'promedio', 'porcentaje'].includes(mc.tipo) || mc.decimales) && !(mc.params || []).length ? `    print(f"${tit}: {${llamada}:.2f}")` : `    print("${tit}:", ${llamada})`) + ej];
  }
  function mainConFunciones(M, modulo) {
    const mismo = (a, b) => a === b || a === b + 's' || b === a + 's' || a === plural(b) || b === plural(a) || mismaPal(a, b);
    const igualNombre = (ws, n) => { const cw = palabrasDe(n); return ws.length === cw.length && ws.every((w, i) => mismo(w, cw[i])); };
    const fns = Object.keys(M.mainUsa || {});
    const resto = f => palabrasDe(f.replace(/^(cargar|leer|crear|armar|obtener|get|load)_?/i, ''));
    const clases = M.subsN.concat(M.componentes || []);
    const fnDe = n => fns.find(f => igualNombre(resto(f), n)) || 'cargar' + palabrasDe(n).map(w => capital(plural(w))).join('');
    const fnCol = fns.find(f => igualNombre(resto(f), M.colectorN)) || 'cargar' + M.colectorN;
    const fnBool = fns.find(f => /bool/i.test(f)) || 'a_booleano';
    const var_ = n => { const f = fns.find(f => igualNombre(resto(f), n)); if (f) { const r = f.replace(/^(cargar|leer|crear|armar|obtener|get|load)_?/i, ''); return r[0].toLowerCase() + r.slice(1); } return palabrasDe(n).map((w, i) => i ? capital(plural(w)) : plural(w)).join(''); };
    const posFn = n => { const i = fns.findIndex(f => igualNombre(resto(f), n)); return i < 0 ? 1e9 : i; };
    M = { ...M, subsN: M.subsN.slice().sort((a, b) => posFn(a) - posFn(b)) };
    const info = n => M.csvDe[n] ? M.infoCsv[M.csvDe[n]] : null;
    const conv = (c, x) => c.tipo === 'int' ? `int(${x})` : c.tipo === 'float' ? `float(${x})` : c.tipo === 'bool' ? `${fnBool}(${x})` : `${x}.strip()`;
    // la clase de adentro se carga en un diccionario por la columna que la une con la de afuera («codigo_atencion» ↔ «codigo»)
    const clave = {};
    for (const n of M.componentes || []) {
      const ic = info(n); if (!ic) continue;
      const usadas = new Set((M.campos[n] || []).map(c => c.col));
      const libres = ic.primera.map((h, i) => ({ h, i })).filter(x => !usadas.has(x.i));
      const duenios = M.subsN.filter(sb => (M.campos[sb] || []).some(c => c.tipo === 'obj' && c.clase === n));
      for (const sb of duenios) {
        const is = info(sb); if (!is) continue;
        let mejor = null;
        // la columna que une los dos archivos: una que no es un dato de la clase de adentro; si no hay, también una que sí lo es
        // («legajo» es dato del alumno y también está en inscripciones.csv)
        for (const cols of [libres, ic.primera.map((h, i) => ({ h, i }))]) {
          for (const l of cols) for (const [j, h] of is.primera.entries()) { if (M.delTipo && j === (M.colTipo || 0) && is.n === M.csvPrincipal) continue; const p = palabrasDe(l.h).filter(w => palabrasDe(h).some(x => mismo(x, w))).length; if (p && (!mejor || p > mejor.p)) mejor = { p, i: l.i, j }; }
          if (mejor) break;
        }
        if (mejor) { clave[n] = { i: mejor.i, tipo: /^-?\d+$/.test((ic.filas[0] || [])[mejor.i] || '') ? 'int' : 'str' }; clave[sb + '>' + n] = mejor.j; }
      }
    }
    const ls = ['import os', ''];
    const imp = {};
    for (const n of clases.concat([M.colectorN])) (imp[modulo(n)] || (imp[modulo(n)] = [])).push(n);
    ls.push(...Object.keys(imp).sort().map(m => `from ${m} import ${imp[m].sort().join(', ')}`), '');
    ls.push(M.carpeta ? `CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "${M.carpeta}")` : 'CARPETA = os.path.dirname(os.path.abspath(__file__))', '', '');
    if (fns.includes(fnBool) || clases.some(n => (M.campos[n] || []).some(c => c.tipo === 'bool'))) ls.push(`def ${fnBool}(texto):`, '    return str(texto).strip().lower() in ("true", "1", "si", "sí", "s", "verdadero")', '', '');
    ls.push('def leer_filas(nombre, separador=",", con_titulos=True):', '    with open(os.path.join(CARPETA, nombre), encoding="utf-8") as archivo:', '        filas = [linea.strip().split(separador) for linea in archivo if linea.strip()]', '    return filas[1:] if con_titulos else filas', '', '');
    const cargables = clases.filter(n => info(n));
    const orden = (M.componentes || []).filter(n => info(n)).concat(M.subsN.filter(n => info(n)));
    const recibe = n => (M.campos[n] || []).filter(c => c.tipo === 'obj' && clave[c.clase]).map(c => c.clase);
    for (const n of orden) {
      const ic = info(n), lee = `leer_filas("${ic.n}"${ic.sep !== ',' ? `, "${ic.sep}"` : ''}${ic.conEncabezado ? '' : ', con_titulos=False'})`;
      const pide = recibe(n), conParam = M.mainUsa[fnDe(n)] > 0;
      ls.push(`def ${fnDe(n)}(${conParam ? pide.map(var_).join(', ') : ''}):`);
      if (!conParam) for (const c of pide) ls.push(`    ${var_(c)} = ${fnDe(c)}()`);
      const args = (M.campos[n] || []).map(c => c.tipo === 'obj' ? (clave[c.clase] ? `${var_(c.clase)}[${clave[c.clase].tipo === 'int' ? `int(datos[${clave[n + '>' + c.clase]}])` : `datos[${clave[n + '>' + c.clase]}].strip()`}]` : 'None') : c.col == null ? valorPyTxtM(c.defecto) : conv(c, `datos[${c.col}]`));
      const obj = `${n}(${args.join(', ')})`;
      if (clave[n]) {
        const k = clave[n].tipo === 'int' ? `int(datos[${clave[n].i}])` : `datos[${clave[n].i}].strip()`;
        ls.push(`    ${var_(n)} = {}`, `    for datos in ${lee}:`, `        ${var_(n)}[${k}] = ${obj}`, `    return ${var_(n)}`, '', '');
      } else {
        const cod = M.delTipo && M.subsN.includes(n) ? Object.keys(M.tipoDeSub).find(k => M.tipoDeSub[k] === n) : null;
        ls.push(`    ${var_(n)} = []`, `    for datos in ${lee}:`, ...(cod != null ? [`        if datos[${M.colTipo || 0}].strip() != "${cod}":`, '            continue'] : []), `        ${var_(n)}.append(${obj})`, `    return ${var_(n)}`, '', '');
      }
    }
    if (M.contenedor) return ls.concat(mainContenedor(M, fns, resto, igualNombre, fnDe, conv)).join('\n');
    // el colector: con sus datos (de ejemplo: el nombre de la clase) y todo lo cargado
    const vc = palabrasDe(M.colectorN).join('_'), datosCol = M.campos[M.colectorN] || [];
    ls.push(`def ${fnCol}():`, `    ${vc} = ${M.colectorN}(${datosCol.map(c => c.tipo === 'str' ? JSON.stringify(M.colectorN) : c.tipo === 'bool' ? 'False' : '0').join(', ')})`);
    const cargados = new Set();
    for (const n of M.subsN.filter(n => info(n))) for (const c of recibe(n)) if (!cargados.has(c) && M.mainUsa[fnDe(n)] > 0) { ls.push(`    ${var_(c)} = ${fnDe(c)}()`); cargados.add(c); }
    for (const n of M.subsN.filter(n => info(n))) ls.push(`    for ${snake(M.baseN)} in ${fnDe(n)}(${M.mainUsa[fnDe(n)] > 0 ? recibe(n).map(var_).join(', ') : ''}):`, `        ${vc}.${M.agregarN}(${snake(M.baseN)})`);
    ls.push(`    return ${vc}`, '', '');
    // lo que la función principal muestra: los métodos pedidos (los que reciben valores, con los del test, de ejemplo)
    ls.push('def main():', `    ${vc} = ${fnCol}()`, `    print("Cantidad de ${palabrasDe(M.listaN).join(' ')}:", len(${vc}.${M.listaN}))`);
    for (const mc of M.metCol) {
      const ej = (M.llamadasCol || {})[mc.n] || [];
      ls.push(...lineasMain(M, mc, vc, (mc.params || []).map((x, i) => (mc.ejemplos || [])[i] || ej[i] || '0').join(', ')));
    }
    ls.push('', '', 'if __name__ == "__main__":', '    main()', '');
    void cargables;
    return ls.join('\n');
  }
  // el main de un contenedor: todas las cargas juntas, los camiones (de ejemplo), repartirlas y mostrar cada uno
  function mainContenedor(M, fns, resto, igualNombre, fnDe, conv) {
    const L = M.listaN, x = snake(M.baseN), C0 = M.colectorN, c1 = snake(C0), cs = plural(c1), K = M.contenedor;
    // la que carga todo: «cargar_todas_las_cargas», o «cargar_entradas» (el nombre de la lista)
    const fnTodas = fns.find(f => /\btod[oa]s\b|_tod[oa]s_/.test(f)) || fns.find(f => /^(cargar|leer|obtener|get|load)/i.test(f) && resto(f).join('_') === L) || `cargar_todas_las_${L}`;
    const fnCrear = fns.find(f => /^(crear|armar|generar)/i.test(f) && igualNombre(resto(f), C0)) || `crear_${cs}`;
    const fnRep = fns.find(f => /^(distribuir|repartir|asignar|ubicar)/i.test(f)) || `distribuir_${L}`;
    const cargables = M.subsN.filter(n => M.csvDe && M.csvDe[n]);
    const out = [];
    // un solo CSV con la columna del tipo («general», «3d», «vip»): cada renglón, de la subclase de su tipo
    const tipos = Object.entries(M.tipoDeSub || {});
    if (!cargables.length && tipos.length && M.csvPrincipal) {
      const lee = `leer_filas("${M.csvPrincipal}"${M.sep !== ',' ? `, "${M.sep}"` : ''}${M.conEncabezado ? '' : ', con_titulos=False'})`;
      out.push(`def ${fnTodas}():`, `    ${L} = []`, `    for datos in ${lee}:`, `        tipo = datos[${M.colTipo || 0}].strip()`);
      tipos.forEach(([k, sub], i) => out.push(`        ${i ? 'elif' : 'if'} tipo == "${k}":`, `            ${L}.append(${sub}(${(M.campos[sub] || []).map(c => conv(c, `datos[${c.col}]`)).join(', ')}))`));
      out.push(`    return ${L}`, '', '');
    } else out.push(`def ${fnTodas}():`, `    ${L} = []`, ...cargables.map(n => `    ${L}.extend(${fnDe(n)}())`), `    return ${L}`, '', '');
    // los contenedores de ejemplo: con los datos del test, numerados («AA001AA», «AA002AA», …)
    const ej = K.ejemplo || [], lit = (a, i) => !a ? 'None' : a.k === 'str' ? JSON.stringify(/\d+/.test(a.v) ? a.v.replace(/(\d+)(?!.*\d)/, d => String(+d + i).padStart(d.length, '0')) : `${a.v} ${i + 1}`) : a.k === 'num' ? (a.real && Number.isInteger(a.v) ? a.v.toFixed(1) : String(a.v)) : a.k === 'bool' ? (a.v ? 'True' : 'False') : 'None';
    const litN = (a, i, j) => j === 0 && a && a.k === 'num' && !a.real ? String(a.v + i) : lit(a, i);
    out.push(`def ${fnCrear}():`, `    return [${Array.from({ length: K.cuantos }, (_, i) => `${C0}(${ej.map((a, j) => litN(a, i, j)).join(', ')})`).join(', ')}]`, '', '');
    const nC = (K.colector || palabrasDe(C0).join(' ')).replace(/^(el|la)\s+/, ''), fem = /^la\s/.test(K.colector || '');
    // sin un máximo ni estados que lo impidan, se reparten de a uno (si no, todo iría al primero)
    if (!K.agregar.limite && !K.paraCargar && !(K.agregar.estados || []).length) out.push(`def ${fnRep}(${cs}, ${L}):`, `    # sin un máximo, ${/a$/.test(palabrasDe(M.baseN)[0]) ? 'las' : 'los'} ${palabrasDe(L).join(' ')} se reparten de a uno entre ${fem ? 'las' : 'los'} ${palabrasDe(cs).join(' ')}, en orden`,
      `    for i, ${x} in enumerate(${L}):`, `        ${cs}[i % len(${cs})].${M.agregarN}(${x})`, '    return []', '', '');
    else out.push(`def ${fnRep}(${cs}, ${L}):`, `    # cada ${palabrasDe(M.baseN).join(' ')} va ${fem ? 'a la primera' : 'al primer'} ${nC} donde entra; devuelve ${/a$/.test(palabrasDe(M.baseN)[0]) ? 'las' : 'los'} que no entraron en ${fem ? 'ninguna' : 'ninguno'}`,
      '    afuera = []', `    for ${x} in ${L}:`, '        subida = False', `        for ${c1} in ${cs}:`, '            try:', `                ${c1}.${M.agregarN}(${x})`, '                subida = True', '                break', '            except ValueError:', '                pass',
      '        if not subida:', `            afuera.append(${x})`, '    return afuera', '', '');
    out.push('def main():', `    ${L} = ${fnTodas}()`, `    ${cs} = ${fnCrear}()`, `    afuera = ${fnRep}(${cs}, ${L})`, `    print("Cantidad de ${palabrasDe(L).join(' ')}:", len(${L}))`, `    for ${c1} in ${cs}:`, `        print(${c1})`);
    const tit = n => capital(n.replace(/_/g, ' '));
    for (const mc of M.metCol) {
      if (mc.especial === 'cuenta') out.push(`        print("   ${tit(mc.n)}:", ${c1}.${mc.n}())`);
      else if (mc.especial === 'suma') out.push(`        print(f"   ${tit(mc.n)}: {${c1}.${mc.n}():.2f}")`);
      else if (mc.especial === 'condicion') out.push(`        print("   ${tit(mc.n)}:", "sí" if ${c1}.${mc.n}() else "no")`);
    }
    // el que sale primero, de cada uno
    const sg = M.metCol.find(mc => mc.especial === 'siguiente');
    if (sg) out.push('        try:', `            print("   ${tit(sg.n)}:", ${c1}.${sg.n}())`, '        except ValueError as error:', `            print("   ${tit(sg.n)}:", error)`);
    const ls = M.metCol.find(mc => mc.especial === 'listado');
    out.push(`    print("No entraron en ${fem ? 'ninguna' : 'ningún'} ${nC}:", len(afuera))`, `    for ${x} in afuera:`, `        print("  ", ${x})`);
    if (ls) out.push(`    print("${tit(ls.n)} ${fem ? 'de la primera' : 'del primer'} ${nC}:")`, `    print(${cs}[0].${ls.n}())`);
    out.push('', '', 'if __name__ == "__main__":', '    main()', '');
    return out;
  }
  const valorPyTxtM = d => !d ? 'None' : d.k === 'bool' ? (d.v ? 'True' : 'False') : d.k === 'str' ? JSON.stringify(d.v) : d.k === 'num' ? String(d.v) : 'None';

  return { resolver, limpiar, items, testDesdeEnunciado };
});
