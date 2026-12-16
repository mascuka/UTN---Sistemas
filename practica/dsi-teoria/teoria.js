/* Generado por herramientas/dsi-teoria/armar.py: no se edita a mano. */
(function () { if (document.getElementById("dst-estilos")) return; const s = document.createElement("style"); s.id = "dst-estilos";
  s.textContent = "/* Teoría jugando: todo adentro de .dst. Usa los colores de la web (--bg, --card, --text, --accent…) y suma los suyos;\n   el modo oscuro sigue a la web (html[data-tema=\"oscuro\"]). */\n.dst{--ok-c:#2f7d4f;--ok-s:#e3f2e8;--mal-c:#b4493a;--mal-s:#f8e6e2;--oro:#e0a21f;--plata:#8f9aa6;--bronce:#b87333;\n  --q-mono:ui-monospace,\"Cascadia Code\",\"SF Mono\",Menlo,Consolas,monospace;\n  position:relative;font-size:14.5px;line-height:1.5;color:var(--text);max-width:1500px;margin:0 auto}\nhtml[data-tema=\"oscuro\"] .dst{--ok-c:#8cc7a0;--ok-s:#1f3326;--mal-c:#f0a08c;--mal-s:#41292a;--oro:#f2c46b;--plata:#b9c2cc;--bronce:#d9955a}\n.dst *{box-sizing:border-box}\n.dst .c-teal{--c:#0e7490;--cs:#dff3f7} .dst .c-violeta{--c:#6d4fc2;--cs:#efeafb} .dst .c-azul{--c:#2b5fb4;--cs:#e7eefb}\n.dst .c-naranja{--c:#c2560c;--cs:#fdeee3} .dst .c-verde{--c:#2f7d4f;--cs:#e4f3e9} .dst .c-rosa{--c:#b23a6b;--cs:#fbe8f0} .dst .c-rojo{--c:#b4493a;--cs:#f8e6e2}\nhtml[data-tema=\"oscuro\"] .dst .c-teal{--c:#67d3e6;--cs:#17343b} html[data-tema=\"oscuro\"] .dst .c-violeta{--c:#b9a3e6;--cs:#2d2640}\nhtml[data-tema=\"oscuro\"] .dst .c-azul{--c:#8fb4f0;--cs:#1f2a40} html[data-tema=\"oscuro\"] .dst .c-naranja{--c:#fb923c;--cs:#3d2a1c}\nhtml[data-tema=\"oscuro\"] .dst .c-verde{--c:#7fd39a;--cs:#1d3324} html[data-tema=\"oscuro\"] .dst .c-rosa{--c:#f08cb5;--cs:#42232f} html[data-tema=\"oscuro\"] .dst .c-rojo{--c:#f0a08c;--cs:#41292a}\n.dst .dsti{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;vertical-align:-3px}\n.dst .dsti.on{fill:var(--oro);stroke:var(--oro)}\n.dst .ic-uml,.dst .ic-rel,.dst .ic-me{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;vertical-align:middle}\n.dst .ic-uml{width:38px;height:25px} .dst .ic-rel{width:84px;height:19px} .dst .ic-me{width:26px;height:26px}\n.dst .ic-me text{stroke:none;fill:currentColor;font:600 10px var(--sans,system-ui)} .dst .lleno{fill:currentColor}\n.dst code{font-family:var(--q-mono);font-size:.9em;background:var(--hover);padding:0 4px;border-radius:4px}\n.dst kbd{font-family:var(--q-mono);font-size:11.5px;border:1px solid var(--line2);border-bottom-width:2px;border-radius:5px;padding:0 5px;background:var(--card)}\n.dst .btn{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line2);background:var(--card);color:var(--text);border-radius:9px;padding:7px 13px;font:inherit;font-size:13.5px;cursor:pointer;transition:background .15s,border-color .15s,transform .1s}\n.dst .btn:hover:not(:disabled){background:var(--hover)} .dst .btn:active:not(:disabled){transform:scale(.97)} .dst .btn:disabled{opacity:.45;cursor:default}\n.dst .btn.prim{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:600} .dst .btn.prim:hover:not(:disabled){filter:brightness(1.07);background:var(--accent)}\nhtml[data-tema=\"oscuro\"] .dst .btn.prim{color:#10292c}\n.dst .btn.grande{font-size:16px;padding:11px 22px;border-radius:12px}\n.dst .linkb{border:0;background:none;padding:0;color:var(--accent);font:inherit;text-decoration:underline;cursor:pointer}\n.dst .chip{display:inline-block;background:var(--accent-soft);color:var(--accent);border-radius:20px;padding:1px 9px;font-size:12px;font-weight:650}\n.dst .intro{color:var(--text2);margin:0 0 14px} .dst .pie{color:var(--muted);font-size:12.5px;margin:18px 0 0;text-align:center}\n.dst .ayuda{color:var(--muted);font-size:12.5px}\n.dst .progreso{display:block;height:7px;border-radius:9px;background:var(--hover);overflow:hidden}\n.dst .progreso i{display:block;height:100%;background:var(--c,var(--accent));border-radius:9px;transition:width .5s}\n/* migas */\n.dst .migas{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin-bottom:12px}\n.dst .miga{border:0;background:none;padding:2px 4px;color:var(--accent);font:inherit;cursor:pointer;border-radius:6px} .dst .miga:hover{background:var(--hover)}\n.dst .migas .sep{color:var(--line2)} .dst .migas .aqui{color:var(--text2)}\n/* inicio */\n.dst .perfil{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin-bottom:14px}\n.dst .pf-nivel{display:flex;align-items:center;gap:12px;flex:1;min-width:240px}\n.dst .pf-num{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--accent);color:#fff;font:700 19px var(--sans,system-ui);flex:none;box-shadow:0 0 0 4px var(--accent-soft)}\nhtml[data-tema=\"oscuro\"] .dst .pf-num{color:#10292c}\n.dst .pf-txt{flex:1;display:flex;flex-direction:column;gap:3px;min-width:0} .dst .pf-txt b{font-size:16px} .dst .pf-txt small{color:var(--muted);font-size:12.5px}\n.dst .pf-datos{display:flex;gap:16px;flex-wrap:wrap;color:var(--text2);font-size:13px}\n.dst .pf-datos span{display:inline-flex;align-items:center;gap:5px} .dst .pf-datos b{font-size:16px;color:var(--text)}\n.dst .seguir{margin-bottom:14px}\n.dst .temas{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}\n.dst .tema,.dst .desafio-card{position:relative;display:grid;grid-template-columns:auto 1fr;gap:6px 12px;align-items:start;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;font:inherit;color:inherit;cursor:pointer;transition:border-color .15s,transform .15s,box-shadow .15s}\n.dst .tema:hover,.dst .desafio-card:hover{border-color:var(--c,var(--accent));transform:translateY(-2px);box-shadow:0 6px 18px rgba(0,0,0,.06)}\n.dst .t-ico{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--cs,var(--accent-soft));color:var(--c,var(--accent));grid-row:span 2}\n.dst .t-ico .dsti{width:24px;height:24px}\n.dst .t-txt{display:flex;flex-direction:column;gap:3px;min-width:0} .dst .t-txt b{font-size:15.5px} .dst .t-txt small{color:var(--text2);font-size:12.8px;line-height:1.45}\n.dst .t-prog{grid-column:2;display:flex;gap:14px;font-size:12.5px;color:var(--muted)} .dst .t-prog span{display:inline-flex;align-items:center;gap:4px} .dst .t-prog .dsti{width:15px;height:15px}\n.dst .tema .progreso{grid-column:1 / -1;margin-top:4px}\n.dst .t-med{position:absolute;top:12px;right:12px} .dst .t-med .dsti{width:24px;height:24px;stroke-width:2}\n.dst .t-med.oro{color:var(--oro)} .dst .t-med.plata{color:var(--plata)} .dst .t-med.bronce{color:var(--bronce)}\n.dst .desafio-card{--c:#b4493a;--cs:#f8e6e2;margin-top:12px;width:100%;grid-template-columns:auto 1fr auto;align-items:center;background:linear-gradient(120deg,var(--card) 55%,var(--cs))}\nhtml[data-tema=\"oscuro\"] .dst .desafio-card{--c:#f0a08c;--cs:#41292a}\n.dst .desafio-card .t-ico{grid-row:auto} .dst .desafio-card .btn{pointer-events:none}\n/* tema */\n.dst .t-cab{display:flex;gap:14px;align-items:center;margin-bottom:16px} .dst .t-cab .t-ico{width:52px;height:52px;border-radius:14px}\n.dst .t-cab h2{font-size:21px;margin:0} .dst .t-cab p{margin:2px 0 0;color:var(--text2)}\n.dst .paso{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin-bottom:14px}\n.dst .paso h3{display:flex;align-items:center;gap:10px;font-size:16px;margin:0 0 12px} .dst .paso h3 small{color:var(--muted);font-weight:400;font-size:12.5px;margin-left:auto}\n.dst .p-n{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--accent);color:#fff;font-size:13.5px} html[data-tema=\"oscuro\"] .dst .p-n{color:#10292c}\n.dst .chips-t{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}\n.dst .chip-t{display:inline-flex;align-items:center;gap:4px;border:1px solid var(--line2);background:var(--card);color:var(--text2);border-radius:20px;padding:3px 11px;font:inherit;font-size:12.5px;cursor:pointer}\n.dst .chip-t:hover{border-color:var(--accent);color:var(--text)} .dst .chip-t.vista{background:var(--ok-s);border-color:transparent;color:var(--ok-c)} .dst .chip-t .dsti{width:14px;height:14px}\n.dst .juegos{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}\n.dst .juego{display:flex;align-items:center;gap:11px;text-align:left;border:1px solid var(--line);background:var(--card);border-radius:13px;padding:11px 13px;font:inherit;color:inherit;cursor:pointer;transition:border-color .15s,transform .15s}\n.dst .juego:hover{border-color:var(--c);transform:translateY(-1px)}\n.dst .j-ico{display:grid;place-items:center;width:38px;height:38px;border-radius:10px;background:var(--cs);color:var(--c);flex:none} .dst .j-ico .dsti{width:21px;height:21px}\n.dst .j-txt{flex:1;display:flex;flex-direction:column;min-width:0} .dst .j-txt small{color:var(--c);font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em} .dst .j-txt b{font-size:13.8px;line-height:1.35}\n.dst .estrellas{display:inline-flex;gap:1px;flex:none} .dst .estrellas .dsti{width:16px;height:16px;stroke:var(--line2);stroke-width:1.5} .dst .estrellas .dsti.on{stroke:var(--oro)}\n/* tarjetas */\n.dst .flash{max-width:860px;margin:0 auto}\n.dst .f-cab{display:flex;align-items:center;justify-content:space-between;gap:10px;color:var(--muted);font-size:13px;margin-bottom:8px}\n.dst .puntos{display:flex;flex-wrap:wrap;gap:5px;justify-content:flex-end}\n.dst .pt{width:10px;height:10px;border-radius:50%;border:0;padding:0;background:var(--line2);cursor:pointer}\n.dst .pt.vista{background:var(--ok-c);opacity:.55} .dst .pt.on{background:var(--c);opacity:1;transform:scale(1.35)}\n.dst .tarj{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;animation:dst-entra .28s ease-out;box-shadow:0 10px 30px rgba(0,0,0,.06)}\n.dst .tj-cab{display:flex;align-items:center;gap:14px;padding:18px 22px 16px;background:linear-gradient(120deg,var(--cs) 0%,var(--cs) 35%,transparent 100%);border-bottom:1px solid var(--line)}\n.dst .tj-ico{display:grid;place-items:center;flex:none;width:48px;height:48px;border-radius:14px;background:var(--card);color:var(--c);box-shadow:0 0 0 1px var(--line),0 4px 10px rgba(0,0,0,.05)}\n.dst .tj-ico .dsti{width:26px;height:26px} .dst .tj-ico .ic-uml{width:36px;height:24px} .dst .tj-ico .ic-rel{width:40px;height:16px} .dst .tj-ico .ic-me{width:26px;height:26px}\n.dst .tj-cab small{display:block;color:var(--c);font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.06em}\n.dst .tj-cab h2{font-size:23px;line-height:1.2;margin:2px 0 0}\n.dst .tj-cuerpo{padding:18px 22px 22px}\n.dst .tj-que{font-size:16.5px;line-height:1.6;margin:0;color:var(--text)}\n.dst .tj-fig{--fig:#fbfaf6;--punto:rgba(0,0,0,.07);margin:16px 0;padding:16px 14px 12px;border-radius:14px;border:1px solid var(--line);background-color:var(--fig);background-image:radial-gradient(var(--punto) 1px,transparent 1.3px);background-size:18px 18px}\nhtml[data-tema=\"oscuro\"] .dst .tj-fig{--fig:#2b2b29;--punto:rgba(255,255,255,.06)}\n.dst .tj-lienzo{overflow-x:auto}\n.dst .tj-fig figcaption{text-align:center;color:var(--text2);font-size:13.5px;margin-top:10px;line-height:1.45}\n.dst .tj-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}\n.dst .tj-b{border:1px solid var(--line);border-radius:13px;padding:12px 15px;background:var(--card)}\n.dst .tj-b p,.dst .tj-truco p,.dst .tj-ojo p{margin:3px 0 0;line-height:1.5}\n.dst .tj-l{display:flex;align-items:center;gap:7px;font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--c)}\n.dst .tj-l .dsti{width:16px;height:16px}\n.dst .tj-truco,.dst .tj-ojo{display:flex;gap:12px;align-items:flex-start;margin-top:12px;padding:12px 15px;border-radius:13px}\n.dst .tj-truco > .dsti,.dst .tj-ojo > .dsti{width:22px;height:22px;margin-top:1px}\n.dst .tj-truco{background:#fff6dc;border:1px dashed #d8b75e} .dst .tj-truco b{color:#8a6a1c} .dst .tj-truco > .dsti{color:#c79a1e}\nhtml[data-tema=\"oscuro\"] .dst .tj-truco{background:#3d3520;border-color:#8a7232} html[data-tema=\"oscuro\"] .dst .tj-truco b,html[data-tema=\"oscuro\"] .dst .tj-truco > .dsti{color:#f2dfa6}\n.dst .tj-ojo{background:var(--mal-s);border-left:4px solid var(--mal-c)} .dst .tj-ojo b,.dst .tj-ojo > .dsti{color:var(--mal-c)}\n.dst .f-nav{display:flex;justify-content:space-between;gap:10px;margin-top:14px}\n/* dibujos de las tarjetas */\n.dst .dib{display:block;width:100%;max-width:580px;height:auto;margin:0 auto;overflow:visible}\n.dst .dib text{font:14px var(--sans,system-ui);fill:var(--text)}\n.dst .dib .tb{font-weight:650} .dst .dib .ts{font-size:12px;fill:var(--text2)} .dst .dib .tm{font-family:var(--q-mono);font-size:12px} .dst .dib .tt{font-size:24px;font-weight:800}\n.dst .dib .chico{font-size:12px} .dst .dib text.c,.dst .dib tspan.c{fill:var(--c)} .dst .dib text.m,.dst .dib tspan.m{fill:var(--muted)}\n.dst .dib .tok{fill:var(--ok-c);font-weight:650;font-size:13px} .dst .dib .tmal{fill:var(--mal-c);font-weight:650;font-size:13px}\n.dst .dib .et{paint-order:stroke;stroke:var(--fig);stroke-width:5px;stroke-linejoin:round}\n.dst .dib .l{fill:none;stroke:var(--text2);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}\n.dst .dib .l.c{stroke:var(--c)} .dst .dib .l.m{stroke:var(--muted)} .dst .dib .l.ok{stroke:var(--ok-c)} .dst .dib .l.mal{stroke:var(--mal-c)}\n.dst .dib .l.pun{stroke-dasharray:6 5} .dst .dib .l.g,.dst .dib .l.grueso{stroke-width:3.4} .dst .dib .l.fino{stroke-width:1.1} .dst .dib .l.blanco{stroke:#fff;stroke-width:2.2}\n.dst .dib .p{stroke:var(--text2);stroke-width:1.6;stroke-linejoin:round;fill:var(--text2)} .dst .dib .p.abierta{fill:none} .dst .dib .p.tri,.dst .dib .p.rombo{fill:var(--fig)}\n.dst .dib .p.c{stroke:var(--c);fill:var(--c)} .dst .dib .p.m{stroke:var(--muted);fill:var(--muted)} .dst .dib .p.ok{stroke:var(--ok-c);fill:var(--ok-c)} .dst .dib .p.mal{stroke:var(--mal-c);fill:var(--mal-c)}\n.dst .dib .p.abierta.c,.dst .dib .p.abierta.m,.dst .dib .p.abierta.ok,.dst .dib .p.abierta.mal{fill:none} .dst .dib .p.tri.c,.dst .dib .p.rombo.c,.dst .dib .p.tri.m,.dst .dib .p.rombo.m{fill:var(--fig)}\n.dst .dib .b{fill:var(--card);stroke:var(--line2);stroke-width:1.4} .dst .dib .bc{fill:var(--cs);stroke:var(--c);stroke-width:1.6}\n.dst .dib .bs{fill:var(--hover);stroke:none} .dst .dib .bok{fill:var(--ok-s);stroke:var(--ok-c);stroke-width:1.5} .dst .dib .bmal{fill:var(--mal-s);stroke:var(--mal-c);stroke-width:1.5}\n.dst .dib .bn{fill:none;stroke:var(--c);stroke-width:1.5;stroke-dasharray:6 5} .dst .dib .zebra{fill:var(--hover)} .dst .dib .tenue{fill:var(--hover);stroke:var(--line2);stroke-width:1}\n.dst .dib .frag{fill:none;stroke:var(--text2);stroke-width:1.3} .dst .dib .frag.c{stroke:var(--c)}\n.dst .dib .nota{fill:#fff6dc;stroke:#d8b75e;stroke-width:1.2} html[data-tema=\"oscuro\"] .dst .dib .nota{fill:#3d3520;stroke:#8a7232}\n.dst .dib .lleno{fill:var(--text);stroke:none} .dst .dib .area{fill:var(--cs);stroke:var(--c);stroke-width:1.6} .dst .dib .hito{fill:var(--oro)}\n.dst .dib .marca-ok{fill:var(--ok-c)} .dst .dib .marca-mal{fill:var(--mal-c)}\n.dst .dib .est{fill:var(--card);stroke:var(--text2);stroke-width:1.7} .dst .dib .est path{fill:none} .dst .dib .est.c{stroke:var(--c);fill:var(--cs)} .dst .dib .est.chico{stroke-width:1.3}\n.dst .dib .act{fill:none;stroke:var(--text2);stroke-width:1.7;stroke-linecap:round} .dst .dib .act circle{fill:var(--card)} .dst .dib .act.c{stroke:var(--c)} .dst .dib .act.c circle{fill:var(--cs)}\n.dst .dib .ico{color:var(--text2);fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round} .dst .dib .ico.c{color:var(--c)} .dst .dib .ico.m{color:var(--muted)}\n@keyframes dst-entra{from{opacity:0;transform:translateX(14px)}to{opacity:1;transform:none}}\n/* juego */\n.dst .jg{max-width:860px;margin:0 auto}\n.dst .j-cab{margin-bottom:10px} .dst .j-tipo{display:inline-flex;align-items:center;gap:6px;color:var(--c);font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em}\n.dst .j-tipo .dsti{width:16px;height:16px} .dst .j-cab h2{font-size:20px;margin:2px 0} .dst .consigna{color:var(--text2);margin:0}\n.dst .hud{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--text2);margin-top:12px}\n.dst .h-ronda{flex:1;min-width:120px} .dst .h-ronda .m-int,.dst .h-ronda .m-par{font-weight:700;color:var(--text)}\n.dst .h-pts,.dst .h-racha{position:relative;display:inline-flex;align-items:center;gap:4px;font-weight:600}\n.dst .h-pts .dsti{color:var(--oro);fill:var(--oro)} .dst .h-pts b{font-size:15px;color:var(--text)}\n.dst .h-racha{color:var(--muted)} .dst .h-racha.on{color:#e0631f;animation:dst-late 1s ease-in-out infinite} .dst .h-racha.on .dsti{fill:#f59e0b;stroke:#e0631f}\n@keyframes dst-late{50%{transform:scale(1.12)}}\n.dst .vidas{display:inline-flex;gap:2px} .dst .vidas .dsti{width:19px;height:19px;stroke:var(--line2)} .dst .vidas .dsti.on{fill:#e0474c;stroke:#e0474c}\n.dst .h-barra{height:6px;background:var(--hover);border-radius:9px;overflow:hidden;margin:8px 0 16px} .dst .h-barra i{display:block;height:100%;background:var(--c);border-radius:9px;transition:width .4s}\n.dst .flota{position:absolute;left:100%;top:-6px;color:var(--ok-c);font-weight:800;font-size:15px;pointer-events:none;animation:dst-flota 1s ease-out forwards;white-space:nowrap}\n@keyframes dst-flota{from{opacity:1;transform:translateY(0)}to{opacity:0;transform:translateY(-24px)}}\n.dst .j-cuerpo{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px}\n.dst .j-bot{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:14px}\n.dst .fb{display:flex;align-items:flex-start;gap:10px;margin-top:14px;padding:12px 14px;border-radius:12px;animation:dst-pop .25s ease-out}\n.dst .fb > .dsti{width:22px;height:22px;margin-top:1px;stroke-width:2.6} .dst .fb > div{flex:1;min-width:0} .dst .fb p{margin:3px 0 0;color:var(--text2)}\n.dst .fb.ok{background:var(--ok-s)} .dst .fb.ok > .dsti,.dst .fb.ok b{color:var(--ok-c)} .dst .fb.mal{background:var(--mal-s)} .dst .fb.mal > .dsti,.dst .fb.mal b{color:var(--mal-c)}\n.dst .fb .sig{align-self:center;flex:none}\n.dst .par-ok{display:block;margin-top:4px;color:var(--text)} .dst .par-ok small{color:var(--muted)}\n@keyframes dst-pop{from{opacity:0;transform:scale(.97)}to{opacity:1;transform:none}}\n/* opciones */\n.dst .ops{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:8px;margin-top:12px}\n.dst .op{display:flex;align-items:center;gap:10px;text-align:left;border:1.5px solid var(--line2);background:var(--card);color:var(--text);border-radius:11px;padding:10px 12px;font:inherit;cursor:pointer;transition:border-color .12s,background .12s,transform .1s}\n.dst .op:hover:not(:disabled){border-color:var(--c);background:var(--cs)} .dst .op:active:not(:disabled){transform:scale(.98)}\n.dst .op-l{display:grid;place-items:center;width:24px;height:24px;border-radius:7px;background:var(--hover);font-size:12px;font-weight:700;color:var(--muted);flex:none}\n.dst .op.marcada{border-color:var(--c);background:var(--cs)} .dst .op.marcada .op-l{background:var(--c);color:#fff}\n.dst .op.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .op.ok .op-l{background:var(--ok-c);color:#fff}\n.dst .op.mal{border-color:var(--mal-c);background:var(--mal-s);animation:dst-sacude .35s} .dst .op.mal .op-l{background:var(--mal-c);color:#fff}\n.dst .op.apagada{opacity:.5} .dst .op:disabled{cursor:default}\n@keyframes dst-sacude{20%,60%{transform:translateX(-5px)}40%,80%{transform:translateX(5px)}}\n/* ¿quién soy? */\n.dst .pistas{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}\n.dst .pistas li{background:var(--cs);border-radius:11px;padding:10px 13px;font-size:15px}\n.dst .pistas li.nueva{animation:dst-pop .3s ease-out}\n.dst .p-k{display:block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--c)}\n.dst .pista-b{margin-top:10px} .dst .pista-b small{color:var(--muted)}\n/* escribilo */\n.dst .defi{font-size:16.5px;background:var(--cs);border-radius:12px;padding:14px 16px}\n.dst .mascara{display:flex;flex-wrap:wrap;gap:4px;margin:14px 0;min-height:30px;align-items:flex-end}\n.dst .m-l{display:inline-grid;place-items:end center;width:19px;height:28px;border-bottom:2px solid var(--line2);font:700 16px var(--q-mono);color:var(--c)}\n.dst .m-esp{width:12px} .dst .m-cant{color:var(--muted);font-size:13px}\n.dst .mascara.llena.ok .m-l{color:var(--ok-c);border-color:var(--ok-c)} .dst .mascara.llena.mal .m-l{color:var(--mal-c);border-color:var(--mal-c)}\n.dst .esc-fila{display:flex;gap:8px} .dst .esc-fila.sacudir{animation:dst-sacude .35s}\n.dst .esc-in{flex:1;min-width:0;font:inherit;font-size:16px;padding:9px 12px;border:1.5px solid var(--line2);border-radius:10px;background:var(--bg);color:var(--text)}\n.dst .esc-in:focus{outline:none;border-color:var(--c);box-shadow:0 0 0 3px var(--cs)}\n.dst .esc-bot{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:10px} .dst .aviso{color:var(--mal-c);font-size:13px;font-weight:600}\n/* unir */\n.dst .unir{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:10px clamp(34px,9vw,90px)}\n.dst .u-lineas{position:absolute;left:0;top:0;pointer-events:none;overflow:visible;z-index:2}\n.dst .u-col{display:flex;flex-direction:column;gap:8px;justify-content:space-around}\n.dst .u-it{position:relative;display:flex;align-items:center;min-height:48px;text-align:left;border:1.5px solid var(--line2);background:var(--card);color:var(--text);border-radius:11px;padding:8px 14px;font:inherit;font-size:13.8px;cursor:pointer;user-select:none;transition:border-color .12s,background .12s}\n.dst .u-col.der .u-it{justify-content:flex-start}\n.dst .u-it:hover:not(:disabled){border-color:var(--c)} .dst .u-it.sel{border-color:var(--c);background:var(--cs);box-shadow:0 0 0 3px var(--cs)}\n.dst .u-txt{flex:1;min-width:0}\n.dst .u-pt{position:absolute;top:50%;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:var(--card);border:2px solid var(--line2)}\n.dst .u-col:not(.der) .u-pt{right:-7px} .dst .u-col.der .u-pt{left:-7px}\n.dst .u-l{fill:none;stroke-width:3;stroke-linecap:round} .dst .u-l.temp{stroke:var(--c);stroke-dasharray:6 6;opacity:.8}\n.dst .u-c0{--u:#0e7490} .dst .u-c1{--u:#c2560c} .dst .u-c2{--u:#6d4fc2} .dst .u-c3{--u:#2f7d4f} .dst .u-c4{--u:#b23a6b} .dst .u-c5{--u:#2b5fb4}\nhtml[data-tema=\"oscuro\"] .dst .u-c0{--u:#67d3e6} html[data-tema=\"oscuro\"] .dst .u-c1{--u:#fb923c} html[data-tema=\"oscuro\"] .dst .u-c2{--u:#b9a3e6}\nhtml[data-tema=\"oscuro\"] .dst .u-c3{--u:#7fd39a} html[data-tema=\"oscuro\"] .dst .u-c4{--u:#f08cb5} html[data-tema=\"oscuro\"] .dst .u-c5{--u:#8fb4f0}\n.dst path.u-l[class*=\"u-c\"]{stroke:var(--u)} .dst .u-it.unido{border-color:var(--u)} .dst .u-it.unido .u-pt{background:var(--u);border-color:var(--u)}\n.dst path.u-l.ok{stroke:var(--ok-c)} .dst path.u-l.mal{stroke:var(--mal-c);stroke-dasharray:7 5}\n.dst .u-it.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .u-it.mal{border-color:var(--mal-c);background:var(--mal-s)}\n.dst .u-it.ok .u-pt{background:var(--ok-c);border-color:var(--ok-c)} .dst .u-it.mal .u-pt{background:var(--mal-c);border-color:var(--mal-c)}\n.dst .u-it:disabled{cursor:default;color:var(--text)}\n.dst .u-it .ic-rel{width:100%;max-width:110px;height:22px}\n@media (pointer:fine){ .dst .u-it{touch-action:none} }\n/* fichas, clasificar, ordenar, completar */\n.dst .ficha{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap;border:1.5px solid var(--line2);background:var(--card);color:var(--text);border-radius:10px;padding:7px 12px;font:inherit;font-size:13.5px;cursor:grab;text-align:left;box-shadow:0 1px 0 var(--line);transition:transform .1s,border-color .12s}\n.dst .ficha:hover:not(:disabled){border-color:var(--c);transform:translateY(-1px)} .dst .ficha.sel{border-color:var(--c);background:var(--cs);box-shadow:0 0 0 3px var(--cs);transform:translateY(-2px)}\n.dst .ficha.usada{opacity:.25;cursor:default} .dst .ficha:disabled{cursor:default}\n.dst .ficha.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .ficha.mal{border-color:var(--mal-c);background:var(--mal-s)}\n.dst .ficha .va{display:block;width:100%;color:var(--mal-c);font-size:11.5px}\n.dst .ficha .ic-uml{width:30px;height:20px}\n.dst .pozo,.dst .o-pozo{display:flex;flex-wrap:wrap;gap:8px;padding:12px;border:1.5px dashed var(--line2);border-radius:12px;min-height:56px;margin-bottom:12px;background:var(--bg)}\n.dst .o-pozo{margin:14px 0 0}\n.dst .vacio{color:var(--muted);font-size:12.5px;align-self:center}\n.dst .cajas{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:10px}\n.dst .caja{border:1.5px solid var(--line2);border-radius:13px;padding:10px;min-height:120px;background:var(--card);cursor:pointer;transition:border-color .12s,background .12s}\n.dst .caja.abierta{border-color:var(--c);border-style:dashed;background:var(--cs)} .dst .caja h4{display:flex;align-items:center;gap:6px;margin:0 0 8px;font-size:13.5px;color:var(--c)}\n.dst .caja h4 .ic-uml{width:32px;height:21px}\n.dst .c-fichas{display:flex;flex-wrap:wrap;gap:6px}\n.dst .o-tit{font-size:15.5px;margin:0 0 10px}\n.dst .o-lista{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}\n.dst .slot{display:flex;align-items:center;gap:10px;min-height:44px;border:1.5px dashed var(--line2);border-radius:11px;padding:4px 8px 4px 6px}\n.dst .slot.lleno{border-style:solid;border-color:var(--line)} .dst .slot.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .slot.mal{border-color:var(--mal-c);background:var(--mal-s)}\n.dst .o-n{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--cs);color:var(--c);font-weight:700;font-size:13px;flex:none}\n.dst .o-f{flex:1;text-align:left;border:0;background:none;color:var(--text);font:inherit;padding:6px 4px;cursor:pointer;border-radius:7px} .dst .o-f:hover:not(:disabled){background:var(--hover)} .dst .o-f:disabled{cursor:default}\n.dst .o-bien{margin:4px 0 6px 20px;padding:0;color:var(--text)}\n.dst .frase{font-size:16.5px;line-height:2.3;margin:0}\n.dst .hueco{display:inline-flex;align-items:center;min-width:90px;min-height:32px;vertical-align:middle;border:0;border-bottom:2.5px solid var(--line2);background:var(--hover);color:var(--text);border-radius:7px 7px 2px 2px;padding:0 10px;font:inherit;font-size:15px;cursor:pointer;line-height:1.4}\n.dst .hueco.sel{border-color:var(--c);background:var(--cs);animation:dst-pulso 1.2s ease-in-out infinite} .dst .hueco.lleno{font-weight:650;color:var(--c)}\n.dst .hueco.ok{border-color:var(--ok-c);background:var(--ok-s);color:var(--ok-c)} .dst .hueco.mal{border-color:var(--mal-c);background:var(--mal-s);color:var(--mal-c);text-decoration:line-through}\n.dst .hueco:disabled{cursor:default;animation:none}\n.dst .corr{display:inline-block;margin:0 4px;color:var(--ok-c);font-weight:700;font-size:14px}\n/* contrarreloj */\n.dst .vf-reloj{position:relative;height:26px;border-radius:13px;background:var(--hover);overflow:hidden;margin-bottom:14px}\n.dst .vf-reloj i{position:absolute;inset:0 auto 0 0;background:var(--c);opacity:.85;border-radius:13px;transition:width .1s linear}\n.dst .vf-reloj.poco i{background:var(--mal-c);animation:dst-titila .6s infinite alternate}\n.dst .vf-reloj span{position:relative;display:block;text-align:center;font:700 13px/26px var(--sans,system-ui);color:var(--text)}\n@keyframes dst-titila{to{opacity:.55}}\n.dst .vf-intro{text-align:center;padding:10px 0} .dst .vf-intro p{margin:0 0 10px}\n.dst .vf-carta{font-size:18px;line-height:1.45;text-align:center;padding:26px 20px;border-radius:14px;background:var(--cs);border:2px solid transparent;min-height:110px;display:grid;place-items:center;animation:dst-entra .22s ease-out}\n.dst .vf-carta.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .vf-carta.mal{border-color:var(--mal-c);background:var(--mal-s);animation:dst-sacude .35s}\n.dst .vf-bot{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}\n.dst .vf-bot .btn{justify-content:center;font-size:16px;font-weight:700;padding:13px;border-width:2px;border-radius:12px}\n.dst .vf-v{border-color:var(--ok-c)!important;color:var(--ok-c)!important} .dst .vf-v:hover:not(:disabled){background:var(--ok-s)!important}\n.dst .vf-f{border-color:var(--mal-c)!important;color:var(--mal-c)!important} .dst .vf-f:hover:not(:disabled){background:var(--mal-s)!important}\n/* casos */\n.dst .caso-s{font-size:15.5px;background:var(--cs);border-left:4px solid var(--c);border-radius:4px 12px 12px 4px;padding:12px 14px}\n.dst .caso-q{font-weight:650;font-size:15.5px;margin:12px 0 0} .dst .caso-q small{color:var(--muted);font-weight:400}\n.dst .p-tema{display:inline-block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--c);background:var(--cs);border-radius:20px;padding:2px 10px;margin-bottom:8px}\n/* memotest */\n.dst .memo{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;perspective:900px}\n.dst .carta{position:relative;height:104px;border:0;padding:0;background:none;cursor:pointer;font:inherit;color:var(--text);transform-style:preserve-3d;transition:transform .45s}\n.dst .carta.abierta,.dst .carta.hecha{transform:rotateY(180deg)}\n.dst .cara{position:absolute;inset:0;display:grid;place-items:center;border-radius:12px;backface-visibility:hidden;-webkit-backface-visibility:hidden;padding:8px 10px;text-align:center;font-size:13px;line-height:1.35}\n.dst .dorso{background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 70%,#000));color:#fff;box-shadow:0 2px 0 rgba(0,0,0,.12)}\n.dst .dorso .dsti{width:30px;height:30px;opacity:.85}\n.dst .frente{transform:rotateY(180deg);background:var(--card);border:1.5px solid var(--c)} .dst .carta.lado0 .frente{font-weight:700;color:var(--c)}\n.dst .carta.hecha .frente{border-color:var(--ok-c);background:var(--ok-s);color:var(--text);animation:dst-brilla .5s ease-out}\n.dst .carta.hecha{cursor:default}\n.dst .frente .ic-uml{width:30px;height:20px}\n@keyframes dst-brilla{50%{box-shadow:0 0 0 6px var(--ok-s)}}\n.dst .m-ult{margin:14px 0 0;color:var(--text2);min-height:22px} .dst .m-ult .dsti{color:var(--ok-c)}\n/* mapa */\n.dst .mapa-scroll{overflow-x:auto;margin:-4px;padding:4px} .dst .mapa-hint{display:none;margin:0 0 6px;color:var(--muted);font-size:12.5px}\n.dst .mapa{position:relative;min-width:660px}\n.dst .m-aristas{position:absolute;inset:0;width:100%;height:100%;overflow:visible}\n.dst .m-a{stroke:var(--muted);stroke-width:1.6} .dst .m-punta{fill:var(--muted)}\n.dst .m-et{font:600 11.5px var(--sans,system-ui);fill:var(--text2);paint-order:stroke;stroke:var(--card);stroke-width:5px;stroke-linejoin:round}\n.dst .nodo{position:absolute;transform:translate(-50%,-50%);z-index:1;display:flex;flex-direction:column;align-items:center}\n.dst .nodo > span,.dst .nodo > button{display:flex;align-items:center;justify-content:center;gap:4px;flex-wrap:wrap;width:100%;min-height:40px;text-align:center;font:inherit;font-size:12.8px;line-height:1.3;padding:6px 8px;border-radius:10px;border:1.5px solid var(--line2);background:var(--card);color:var(--text)}\n.dst .nodo > span{font-weight:600}\n.dst .nodo.oculto > button{border-style:dashed;border-color:var(--c);background:var(--cs);color:var(--c);font-weight:700;cursor:pointer}\n.dst .nodo.oculto.lleno > button{border-style:solid;background:var(--card);color:var(--text);font-weight:600}\n.dst .nodo.sel > button{box-shadow:0 0 0 3px var(--c);animation:dst-pulso 1.2s ease-in-out infinite}\n@keyframes dst-pulso{50%{box-shadow:0 0 0 6px var(--cs),0 0 0 3px var(--c)}}\n.dst .nodo.ok > button{border-color:var(--ok-c);background:var(--ok-s)} .dst .nodo.mal > button{border-color:var(--mal-c);background:var(--mal-s);text-decoration:line-through}\n.dst .nodo .corr{font-size:12px;margin-top:2px;background:var(--card);border-radius:6px;padding:0 4px}\n.dst .nodo .ic-uml{width:28px;height:19px}\n/* resultado */\n.dst .res{position:relative;overflow:hidden;max-width:720px;margin:0 auto;text-align:center;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px 22px}\n.dst .res h2{font-size:24px;margin:6px 0 4px} .dst .res-n{color:var(--text2);margin:0} .dst .res-n .xp{color:var(--ok-c)}\n.dst .res-est{display:flex;justify-content:center;gap:8px}\n.dst .res-est .re .dsti{width:54px;height:54px;stroke:var(--line2);stroke-width:1.4}\n.dst .res-est .re.on .dsti{fill:var(--oro);stroke:var(--oro)} .dst .res-est .re.on{animation:dst-estrella .5s cubic-bezier(.3,1.6,.5,1) both;animation-delay:var(--d)}\n.dst .res-est .re:nth-child(2) .dsti{width:66px;height:66px;margin-top:-10px}\n@keyframes dst-estrella{from{transform:scale(0) rotate(-40deg);opacity:0}to{transform:none;opacity:1}}\n.dst .res-grande{font:800 64px/1 var(--sans,system-ui);color:var(--c);animation:dst-estrella .5s cubic-bezier(.3,1.6,.5,1) both}\n.dst .res-nivel{display:inline-flex;align-items:center;gap:6px;margin:12px 0 0;background:#fff3c4;color:#6b5210;border-radius:20px;padding:4px 14px;font-weight:600}\nhtml[data-tema=\"oscuro\"] .dst .res-nivel{background:#4a4020;color:#f2dfa6}\n.dst .res-perf{color:var(--ok-c);font-weight:600;margin:16px 0 0}\n.dst .res-err{text-align:left;margin-top:18px} .dst .res-err h3{font-size:15px;margin:0 0 8px}\n.dst .err{border:1px solid var(--line);border-left:4px solid var(--mal-c);border-radius:6px 11px 11px 6px;padding:9px 12px;margin-bottom:8px}\n.dst .err b{display:block;font-size:13.8px} .dst .err p{margin:5px 0 0;color:var(--text2);font-size:13px}\n.dst .err-tema{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}\n.dst .err-r{display:flex;flex-direction:column;gap:2px;margin-top:5px;font-size:13px}\n.dst .err-r span{display:flex;align-items:flex-start;gap:5px} .dst .err-r .dsti{width:15px;height:15px;margin-top:2px;stroke-width:2.6}\n.dst .err-r .mal{color:var(--mal-c)} .dst .err-r .bien{color:var(--ok-c)}\n.dst .res-bot{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-top:20px}\n.dst .confeti{position:absolute;inset:0;pointer-events:none;overflow:hidden}\n.dst .confeti i{position:absolute;top:-12px;width:8px;height:13px;border-radius:2px;animation:dst-cae 2.2s ease-in forwards}\n@keyframes dst-cae{to{transform:translate(var(--x),520px) rotate(var(--r));opacity:0}}\n@media (prefers-reduced-motion:reduce){ .dst *{animation:none!important;transition:none!important} }\n/* celular */\n@media (max-width:640px){\n  .dst{font-size:14px}\n  .dst .j-cuerpo{padding:13px} .dst .tj-cab{padding:14px 15px 12px} .dst .tj-cab h2{font-size:19px} .dst .tj-cuerpo{padding:14px 15px 16px} .dst .tj-que{font-size:15.5px}\n  .dst .tj-fig{margin:14px -8px;padding:10px 4px 8px;background-size:14px 14px} .dst .tj-fig figcaption{font-size:13px;padding:0 6px}\n  .dst .cajas{grid-template-columns:1fr}\n  .dst .caja{min-height:70px}\n  .dst .unir{gap:8px 30px} .dst .u-it{font-size:12.5px;padding:7px 10px;min-height:44px}\n  .dst .memo{grid-template-columns:repeat(3,minmax(0,1fr));gap:7px} .dst .carta{height:96px} .dst .cara{font-size:11.5px;padding:5px}\n  .dst .vf-carta{font-size:16px;padding:20px 14px}\n  .dst .fb{flex-wrap:wrap} .dst .fb .sig{width:100%;justify-content:center}\n  .dst .f-nav .btn{flex:1;justify-content:center}\n  .dst .desafio-card{grid-template-columns:auto 1fr} .dst .desafio-card .btn{grid-column:1 / -1;justify-content:center}\n}\n@media (max-width:760px){ .dst .mapa-hint{display:block} }\n/* ===== inicio: el templo de los 4 pilares ===== */\n.dst .templo{max-width:1280px;margin:0 auto 14px}\n.dst .tp-techo{position:relative;text-align:center;padding:46px 20px 14px;margin:0 2px}\n.dst .tp-techo::before{content:\"\";position:absolute;inset:0;background:linear-gradient(180deg,var(--accent-soft),var(--hover));clip-path:polygon(50% 0,100% 74%,100% 100%,0 100%,0 74%)}\n.dst .tp-techo small{position:relative;display:block;color:var(--accent);font-size:12px;letter-spacing:.1em;text-transform:uppercase;font-weight:800}\n.dst .tp-techo b{position:relative;display:block;font:600 27px/1.2 var(--serif,Georgia);margin-top:3px}\n.dst .tp-viga{height:12px;margin:0 2px 14px;border-radius:3px;background:var(--line2)}\n.dst .tp-cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px;padding:0 26px}\n.dst .tp-col{display:flex;flex-direction:column;border:0;background:none;padding:0;font:inherit;color:inherit;cursor:pointer;text-align:center}\n.dst .tp-capitel,.dst .tp-basa{height:15px;margin:0 -9px;background:var(--c);border-radius:6px 6px 2px 2px}\n.dst .tp-basa{border-radius:2px 2px 6px 6px;height:13px}\n.dst .tp-fuste{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;padding:18px 12px 16px;min-height:clamp(270px,38vh,380px);border-left:1px solid var(--line);border-right:1px solid var(--line);\n  background:repeating-linear-gradient(90deg,var(--cs) 0 13px,color-mix(in srgb,var(--cs) 72%,var(--card)) 13px 17px);transition:transform .25s,box-shadow .25s}\n.dst .tp-col:hover .tp-fuste{transform:translateY(-5px);box-shadow:0 12px 24px rgba(0,0,0,.08)}\n.dst .tp-num{font-size:12.5px;font-weight:800;color:var(--c);background:var(--card);border-radius:20px;padding:1px 11px;box-shadow:0 0 0 1px var(--line)}\n.dst .tp-ico{display:grid;place-items:center;flex:none;width:58px;height:58px;border-radius:17px;background:var(--card);color:var(--c);box-shadow:0 5px 14px rgba(0,0,0,.08)}\n.dst .tp-ico .dsti{width:30px;height:30px}\n.dst .tp-col b{font-size:17px;line-height:1.2} .dst .tp-col small{color:var(--text2);font-size:12.8px;line-height:1.4}\n.dst .tp-meta{margin-top:auto;color:var(--muted);font-size:12px}\n.dst .tp-col .progreso{width:82%}\n.dst .tp-play{display:inline-flex;align-items:center;gap:6px;margin-top:2px;background:var(--c);color:#fff;border-radius:20px;padding:6px 15px;font-weight:700;font-size:13.5px;box-shadow:0 4px 12px color-mix(in srgb,var(--c) 35%,transparent)}\n.dst .tp-play .dsti{width:15px;height:15px}\nhtml[data-tema=\"oscuro\"] .dst .tp-play{color:#17181a}\n.dst .tp-col.pronto .tp-fuste{filter:saturate(.35);opacity:.72} .dst .tp-col.pronto .tp-meta{font-weight:700}\n.dst .tp-col.visto .tp-num{background:var(--ok-c);color:#fff;box-shadow:none}\n.dst .tp-base{display:flex;align-items:center;gap:14px;width:100%;margin:0;padding:16px 22px;font:inherit;color:inherit;text-align:left;cursor:pointer;border:1px solid var(--line);border-radius:6px 6px 12px 12px;\n  background:linear-gradient(90deg,var(--cs),var(--card) 60%);box-shadow:0 7px 0 -1px var(--line2),0 14px 0 -2px var(--line);margin-bottom:16px;transition:transform .2s}\n.dst .tp-base:hover{transform:translateY(-2px)} .dst .tp-base .tp-ico{width:46px;height:46px;border-radius:14px}\n.dst .tp-btxt{flex:1;display:flex;flex-direction:column} .dst .tp-btxt b{font-size:17px} .dst .tp-btxt small{color:var(--text2);font-size:13px}\n.dst .tp-base .tp-meta{margin:0;font-weight:700} .dst .tp-base.pronto{opacity:.8}\n.dst .tp-aviso{display:flex;gap:12px;align-items:flex-start;max-width:1280px;margin:8px auto 14px;padding:14px 18px;border-radius:14px;background:var(--cs);border:1px solid var(--c);animation:dst-pop .25s}\n.dst .tp-aviso > .dsti{width:22px;height:22px;color:var(--c);margin-top:2px} .dst .tp-aviso p{margin:3px 0 8px;color:var(--text2)} .dst .tp-aviso-b{display:flex;gap:8px;flex-wrap:wrap}\n.dst .tp-pie{display:flex;justify-content:center;align-items:center;gap:18px;flex-wrap:wrap;color:var(--muted);font-size:13px;margin-top:6px}\n.dst .tp-pie span{display:inline-flex;align-items:center;gap:5px} .dst .tp-pie .dsti{width:15px;height:15px;color:var(--oro)}\n/* ===== portada de un pilar ===== */\n.dst .fpd{position:relative;overflow:hidden;max-width:1100px;margin:0 auto;text-align:center;padding:34px 26px 26px;border-radius:22px;border:1px solid var(--line);\n  background:radial-gradient(110% 80% at 50% 0%,var(--cs),transparent 70%),var(--card)}\n.dst .fpd-ico{display:inline-grid;place-items:center;width:78px;height:78px;border-radius:22px;background:var(--card);color:var(--c);box-shadow:0 8px 22px rgba(0,0,0,.09);animation:fl-pop .6s both}\n.dst .fpd-ico .dsti{width:40px;height:40px}\n.dst .fpd small{display:block;margin-top:12px;color:var(--c);font-weight:800;letter-spacing:.09em;text-transform:uppercase;font-size:12px}\n.dst .fpd h2{font-size:34px;margin:2px 0 8px} .dst .fpd > p{max-width:580px;margin:0 auto;color:var(--text2)}\n.dst .fpd-meta{display:inline-block;margin:12px 0 2px;color:var(--muted);font-size:13px}\n.dst .fpd-bot{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin:16px 0 12px}\n.dst .fpd .btn.grande .dsti{width:20px;height:20px}\n.dst .fpd-ayuda{font-size:13px!important;color:var(--muted)!important;margin-top:12px!important}\n.dst .fpd-seguir{font-size:13.5px;color:var(--text2)}\n.dst .fpd-lista{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:18px}\n.dst .fpd-it{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line2);background:var(--card);border-radius:20px;padding:3px 12px 3px 3px;font:inherit;font-size:12.5px;color:var(--text2);cursor:pointer}\n.dst .fpd-it:hover{border-color:var(--c)} .dst .fpd-it i{display:grid;place-items:center;width:21px;height:21px;border-radius:50%;background:var(--hover);font-style:normal;font-size:11px;font-weight:700}\n.dst .fpd-it.visto i{background:var(--ok-c);color:#fff}\n/* ===== el reproductor ===== */\n.dst .fl{max-width:1400px;margin:0 auto}\n.dst .fl-barra{display:flex;align-items:center;gap:10px;margin-bottom:8px} .dst .fl-barra b{flex:1;text-align:center;font-size:15px}\n.dst .fl-n{color:var(--muted);font-size:13px;font-variant-numeric:tabular-nums}\n.dst .fl-ic{display:grid;place-items:center;border:0;background:none;color:var(--muted);cursor:pointer;padding:5px;border-radius:7px} .dst .fl-ic:hover{background:var(--hover);color:var(--text)}\n.dst .fl-prog{display:flex;gap:4px;margin-bottom:10px}\n.dst .fl-seg{flex:1;height:6px;border:0;padding:0;border-radius:4px;background:var(--line2);cursor:pointer;overflow:hidden}\n.dst .fl-seg i{display:block;height:100%;width:0;background:var(--c);transition:width .4s} .dst .fl-seg.lleno i{width:100%!important}\n.dst .fl-escena{--fig:var(--card);position:relative;min-height:clamp(440px,56vh,720px);display:flex;flex-direction:column;padding:24px 28px 26px;border-radius:22px;border:1px solid var(--line);overflow:hidden;\n  background:radial-gradient(120% 90% at 100% 0%,var(--cs) 0%,transparent 55%),radial-gradient(90% 80% at 0% 100%,var(--cs) 0%,transparent 50%),var(--card);animation:fl-entra .4s ease-out}\n.dst .fl-t{font-size:26px;margin:0 0 10px;text-align:center;letter-spacing:-.01em}\n.dst .fl-cuerpo{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:18px}\n.dst .fl-sub{display:flex;align-items:center;gap:12px;min-height:68px;margin-top:12px;padding:12px 20px;border-radius:16px;background:#1d2127;color:#f2f3f5;transition:background .3s}\nhtml[data-tema=\"oscuro\"] .dst .fl-sub{background:#111316}\n.dst .fl-sub-t{margin:0;flex:1;font-size:17px;line-height:1.45} .dst .fl-sub-t.entra{animation:fl-sube .45s ease-out}\n.dst .fl-sub-ico{display:none} .dst .fl-sub-ico .dsti{width:26px;height:26px}\n.dst .fl-sub.espera{background:var(--c);color:#fff} .dst .fl-sub.espera .fl-sub-ico{display:block;animation:fl-toca 1s ease-in-out infinite}\nhtml[data-tema=\"oscuro\"] .dst .fl-sub.espera{color:#141518}\n.dst .fl-sub.sacudir{animation:dst-sacude .4s}\n.dst .fl-ctrl{display:flex;align-items:center;justify-content:center;gap:14px;margin-top:12px;flex-wrap:wrap}\n.dst .fl-b{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;border:1px solid var(--line2);background:var(--card);color:var(--text);cursor:pointer;transition:transform .12s,opacity .2s}\n.dst .fl-b:hover{transform:scale(1.06)} .dst .fl-b:active{transform:scale(.95)} .dst .fl-b .dsti{width:22px;height:22px}\n.dst .fl-b.play{width:62px;height:62px;background:var(--c);border-color:var(--c);color:#fff;box-shadow:0 6px 18px color-mix(in srgb,var(--c) 40%,transparent)} .dst .fl-b.play .dsti{width:26px;height:26px}\nhtml[data-tema=\"oscuro\"] .dst .fl-b.play{color:#141518}\n.dst .fl-b.sig.bloq{opacity:.35}\n.dst .fl-voz{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line2);background:var(--card);color:var(--text2);border-radius:20px;padding:7px 13px;font:inherit;font-size:13px;cursor:pointer}\n.dst .fl-voz .dsti{width:17px;height:17px} .dst .fl-voz.on{border-color:var(--c);color:var(--c);background:var(--cs)}\n.dst .fpd .fl-voz{margin-top:2px}\n.dst .fl:fullscreen{max-width:none;padding:18px 28px;background:var(--bg);overflow:auto;display:flex;flex-direction:column}\n.dst .fl:fullscreen .fl-escena{flex:1}\n/* piezas de las filminas */\n.dst .fl-oc{opacity:0!important;pointer-events:none!important} .dst .fl-fuera{display:none!important}\n.dst .fl-escena g[data-p]{transform-box:fill-box;transform-origin:center}\n.dst .an-fade{animation:fl-fade .6s ease both} .dst .an-pop{animation:fl-pop .55s cubic-bezier(.3,1.5,.5,1) both}\n.dst .an-izq{animation:fl-izq .6s cubic-bezier(.2,.8,.3,1) both} .dst .an-der{animation:fl-der .6s cubic-bezier(.2,.8,.3,1) both}\n.dst .an-arriba{animation:fl-arriba .55s ease-out both} .dst .an-abajo{animation:fl-abajo .55s ease-out both}\n.dst .an-crecer{animation:fl-crecer .6s ease-out both} .dst .an-salir{animation:fl-salir .75s cubic-bezier(.3,1.4,.5,1) both}\n@keyframes fl-fade{from{opacity:0}to{opacity:1}}\n@keyframes fl-pop{0%{opacity:0;transform:scale(.5)}100%{opacity:1;transform:none}}\n@keyframes fl-izq{from{opacity:0;transform:translateX(-50px)}to{opacity:1;transform:none}}\n@keyframes fl-der{from{opacity:0;transform:translateX(50px)}to{opacity:1;transform:none}}\n@keyframes fl-arriba{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:none}}\n@keyframes fl-abajo{from{opacity:0;transform:translateY(-28px)}to{opacity:1;transform:none}}\n@keyframes fl-crecer{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}\n@keyframes fl-salir{from{opacity:0;transform:translateY(-80px) scale(.3)}to{opacity:1;transform:none}}\n@keyframes fl-entra{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}\n@keyframes fl-sube{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}\n@keyframes fl-toca{50%{transform:scale(1.25) rotate(-8deg)}}\n@keyframes fl-late{50%{transform:scale(1.15)}}\n.dst .fl-p{max-width:100%}\n.dst .fl-fila{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:16px} .dst .fl-fila.tope{align-items:stretch}\n.dst .fl-col{display:flex;flex-direction:column;align-items:center;gap:16px}\n.dst .fl-caja{background:var(--card);border:1.5px solid var(--line2);border-radius:12px;padding:10px 18px;font-weight:650;font-size:16px;text-align:center;box-shadow:0 4px 14px rgba(0,0,0,.06);transition:all .45s}\n.dst .fl-caja small{display:block;font-weight:400;font-size:12.5px;color:var(--text2);margin-top:2px}\n.dst .fl-caja.c{background:var(--cs);border-color:var(--c);color:var(--c)} .dst .fl-caja.grande{font-size:19px;padding:14px 24px} .dst .fl-caja.chico{font-size:14px;padding:8px 13px}\n.dst .fl-caja.mono{font-family:var(--q-mono);font-size:14px;font-weight:600}\n.dst .fl-chip{display:inline-block;background:var(--card);border:1.5px solid var(--line2);border-radius:20px;padding:5px 13px;font-size:14.5px;font-weight:600}\n.dst .fl-chip.c{background:var(--cs);border-color:var(--c);color:var(--c)} .dst .fl-chip.mono{font-family:var(--q-mono)}\n.dst .fl-txt{font-size:15.5px;color:var(--text2)}\n.dst .fl-nota{display:flex;align-items:flex-start;gap:10px;max-width:640px;padding:12px 16px;border-radius:14px;background:#fff6dc;border:1px solid #e6cf8a;font-size:15px;text-align:left}\n.dst .fl-nota .dsti{flex:none;width:22px;height:22px;color:#c79a1e} .dst .fl-nota.mal{background:var(--mal-s);border-color:var(--mal-c)} .dst .fl-nota.mal .dsti{color:var(--mal-c)}\nhtml[data-tema=\"oscuro\"] .dst .fl-nota{background:#3d3520;border-color:#8a7232} html[data-tema=\"oscuro\"] .dst .fl-nota.mal{background:var(--mal-s);border-color:var(--mal-c)}\n.dst .fl-icog{display:flex;flex-direction:column;align-items:center;gap:6px} .dst .fl-icog span{display:grid;place-items:center;width:66px;height:66px;border-radius:50%;background:var(--cs);color:var(--c)}\n.dst .fl-icog .dsti{width:31px;height:31px} .dst .fl-icog b{font-size:15px}\n.dst .fl-mega{font:800 100px/1 var(--sans,system-ui);letter-spacing:-.04em;text-align:center;color:var(--c);background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 45%,#8b5cf6));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}\n.dst .fl-mega.chico{font-size:64px} .dst .fl-mega-sub{font-size:18px;color:var(--text2);text-align:center;margin-top:6px}\n.dst .fl-clase{background:var(--card);border:1.5px solid var(--text2);border-radius:6px;min-width:150px;font-size:14.5px;box-shadow:0 4px 14px rgba(0,0,0,.06)}\n.dst .fc-n{display:flex;align-items:center;justify-content:center;gap:6px;flex-wrap:wrap;padding:8px 12px;font-weight:700}\n.dst .fc-n small{width:100%;text-align:center;font-weight:400;font-size:12px;color:var(--text2)} .dst .fc-n .ic-uml{width:28px;height:19px}\n.dst .fc-a,.dst .fc-m{display:flex;flex-direction:column;gap:1px;padding:6px 12px;border-top:1.5px solid var(--text2);font-family:var(--q-mono);font-size:13px;text-align:left}\n.dst .fl-clase.c{border-color:var(--c)} .dst .fl-clase.c .fc-n{color:var(--c)} .dst .fl-clase.c .fc-a,.dst .fl-clase.c .fc-m{border-color:var(--c)}\n.dst .fl-fl{display:inline-flex;flex-direction:column;align-items:center} .dst .fl-fl small{font-size:13px;font-weight:700;color:var(--c)}\n.dst .fl-fl .dib{width:var(--w);max-width:none;height:auto;display:block}\n.dst .fl-vert{display:flex;align-items:center;justify-content:center;height:74px} .dst .fl-vert .fl-fl{transform:rotate(-90deg)}\n.dst .fl-modelo{position:relative;border:2px dashed var(--c);border-radius:18px;padding:30px 18px 18px;background:color-mix(in srgb,var(--cs) 55%,transparent)}\n.dst .fl-etq{position:absolute;top:-11px;left:16px;background:var(--c);color:#fff;font-size:11.5px;font-weight:800;letter-spacing:.06em;padding:2px 10px;border-radius:20px;white-space:nowrap}\nhtml[data-tema=\"oscuro\"] .dst .fl-etq{color:#141518}\n.dst .fl-vista{position:relative;border:1.5px solid var(--line2);border-radius:14px;padding:26px 14px 14px;background:var(--card);min-width:210px;height:100%}\n.dst .fl-vista .fl-etq{background:var(--text2)} html[data-tema=\"oscuro\"] .dst .fl-vista .fl-etq{color:var(--bg)}\n.dst .fl-hoja{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;padding:8px 12px 12px;background:var(--card);border:1.5px solid var(--line2);border-radius:4px 16px 4px 4px;box-shadow:3px 4px 0 var(--line)}\n.dst .fl-hoja small{font-size:11.5px;color:var(--muted)}\n.dst .brilla .fl-caja,.dst .fl-caja.brilla,.dst .brilla > .fl-caja{border-color:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 30%,transparent);transform:scale(1.06)}\n.dst .tachado .fl-caja{opacity:.42;text-decoration:line-through;text-decoration-thickness:2px;text-decoration-color:var(--mal-c);filter:grayscale(1);transform:scale(.93)}\n.dst .apagado .fl-caja{opacity:.5}\n.dst .fl-grilla{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;max-width:720px}\n.dst .fl-est{display:flex;flex-direction:column;align-items:center;gap:4px;min-width:132px;padding:14px 16px;border-radius:14px;background:var(--cs);border:1.5px solid var(--c);color:var(--c)}\n.dst .fl-est .ic-uml{width:46px;height:31px} .dst .fl-est b{font-family:var(--q-mono);font-size:14px} .dst .fl-est small{color:var(--text2)}\n.dst .fl-familia{flex:1;min-width:260px;max-width:430px;padding:14px;border-radius:16px;background:var(--card);border:1.5px solid var(--line2)}\n.dst .ff-cab{display:flex;flex-direction:column;align-items:center;gap:2px;margin-bottom:10px} .dst .ff-cab .dsti{width:36px;height:36px;color:var(--c)}\n.dst .ff-cab b{font-size:19px} .dst .ff-cab small{color:var(--text2)} .dst .ff-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:7px}\n.dst .fl-subfam{margin-top:12px;padding:10px;border:2px dashed var(--c);border-radius:12px;background:var(--cs)} .dst .fl-subfam b{display:block;text-align:center;color:var(--c);margin-bottom:6px}\n.dst .fl-panel{flex:1;display:flex;flex-direction:column;align-items:center;gap:10px;min-width:260px;max-width:450px;padding:12px;border-radius:16px;background:var(--card);border:1px solid var(--line)}\n.dst .fl-pt{font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}\n.dst .fl-svg{width:100%;max-width:400px}\n.dst .fl-rels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 34px} .dst .fl-rel{display:flex;align-items:center;gap:12px} .dst .fl-rel b{font-size:16px}\n.dst .fl-signo{font:800 36px var(--sans,system-ui);color:var(--c);animation:fl-late 1.4s ease-in-out infinite}\n.dst .fl-viaje{position:relative;display:inline-block}\n.dst .fl-token{position:absolute;left:6px;bottom:9px;width:12px;height:12px;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px var(--cs);animation:fl-viaja 2.6s ease-in-out infinite}\n@keyframes fl-viaja{0%{transform:translateX(0);opacity:0}15%,85%{opacity:1}100%{transform:translateX(124px);opacity:0}}\n.dst .fl-pila{position:relative;z-index:0} .dst .fl-sombras{position:absolute;inset:0;z-index:-1}\n.dst .fl-sombras i{position:absolute;inset:0;border:1.5px solid var(--text2);border-radius:6px;background:var(--card)} .dst .fl-sombras i:nth-child(1){transform:translate(8px,8px)} .dst .fl-sombras i:nth-child(2){transform:translate(16px,16px)}\n.dst .fl-todo{display:flex;flex-direction:column;align-items:center;gap:12px;min-width:290px;max-width:440px;padding:16px;border-radius:16px;background:var(--card);border:1px solid var(--line)} .dst .fl-todo .fl-nota{max-width:100%;font-size:14px}\n.dst .fl-partes{display:flex;flex-direction:column;gap:6px} .dst .fl-todo .fl-caja.parte{font-size:14px;padding:6px 12px}\n.dst .fl-todo.borrado .todo{animation:fl-cae .8s ease-in forwards} .dst .fl-todo.borrado .fl-fl{animation:fl-desvanece .5s .2s forwards}\n.dst .fl-todo[data-tipo=\"agr\"].borrado .parte{animation:fl-salta .6s .7s both;border-color:var(--ok-c);background:var(--ok-s)}\n.dst .fl-todo[data-tipo=\"com\"].borrado .parte{animation:fl-cae .8s ease-in forwards}\n.dst .fl-todo[data-tipo=\"com\"].borrado .parte:nth-child(1){animation-delay:.35s} .dst .fl-todo[data-tipo=\"com\"].borrado .parte:nth-child(2){animation-delay:.5s} .dst .fl-todo[data-tipo=\"com\"].borrado .parte:nth-child(3){animation-delay:.65s}\n@keyframes fl-cae{to{transform:translateY(10px) rotate(7deg);opacity:.16;filter:grayscale(1)}}\n@keyframes fl-desvanece{to{opacity:.15}}\n@keyframes fl-salta{0%,100%{transform:none}40%{transform:translateY(-12px)}}\n.dst .fl-accion.hecho{opacity:.45}\n.dst .fl-hereda{color:var(--c)}\n.dst .fl-carta{position:relative;width:210px;height:156px;border:0;padding:0;background:none;cursor:pointer;perspective:900px;font:inherit;color:inherit}\n.dst .fl-cara{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:14px;border-radius:16px;text-align:center;backface-visibility:hidden;-webkit-backface-visibility:hidden;transition:transform .65s cubic-bezier(.3,1.3,.5,1)}\n.dst .fl-cara.fr{background:var(--card);border:1.5px solid var(--c);box-shadow:0 6px 18px rgba(0,0,0,.08)}\n.dst .fl-cara.fr .dsti{width:32px;height:32px;color:var(--c)} .dst .fl-cara.fr b{font-size:16px;line-height:1.25}\n.dst .fl-cara.fr small{display:inline-flex;align-items:center;gap:4px;color:var(--muted);font-size:12px} .dst .fl-cara.fr small .dsti{width:15px;height:15px;color:var(--muted)}\n.dst .fl-cara.ds{background:var(--c);color:#fff;font-size:14.5px;line-height:1.42;transform:rotateY(180deg)} .dst .fl-dorso{display:block}\nhtml[data-tema=\"oscuro\"] .dst .fl-cara.ds{color:#141518}\n.dst .fl-carta.vuelta .fr{transform:rotateY(180deg)} .dst .fl-carta.vuelta .ds{transform:rotateY(360deg)}\n.dst .fl-carta:not(.vuelta):hover .fr{transform:rotateY(-12deg)}\n.dst .fl-cartas{display:grid;grid-template-columns:repeat(3,210px);gap:14px;justify-content:center}\n.dst .fl-preg{display:flex;flex-direction:column;align-items:center;gap:12px;max-width:680px}\n.dst .fl-q{margin:0;font-size:19px;font-weight:650;text-align:center}\n.dst .fl-ops{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}\n.dst .fl-op{position:relative;display:inline-flex;align-items:center;gap:8px;border:2px solid var(--line2);background:var(--card);color:var(--text);border-radius:14px;padding:12px 18px;font:inherit;font-size:16px;font-weight:600;cursor:pointer;transition:transform .12s,border-color .12s}\n.dst .fl-op:hover:not(:disabled){border-color:var(--c);transform:translateY(-2px)}\n.dst .fl-op.ok{border-color:var(--ok-c);background:var(--ok-s)} .dst .fl-op.mal{border-color:var(--mal-c);background:var(--mal-s);animation:dst-sacude .35s} .dst .fl-op.apagada{opacity:.45}\n.dst .fl-op .fl-fl .dib{width:58px}\n.dst .fl-ex{display:none;margin:0;font-size:15px;color:var(--text2);text-align:center} .dst .fl-preg.resp .fl-ex{display:block;animation:fl-sube .4s}\n.dst .fl-preg.bien .fl-ex::before{content:\"¡Bien! \";font-weight:700;color:var(--ok-c)} .dst .fl-preg.malr .fl-ex::before{content:\"No. \";font-weight:700;color:var(--mal-c)}\n.dst .fl-op .flota,.dst .fl-ficha .flota{left:50%;top:-14px}\n.dst .fl-clasif{display:flex;flex-direction:column;gap:14px;width:100%;max-width:780px}\n.dst .fl-pozo{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;min-height:46px}\n.dst .fl-ficha{position:relative;border:2px solid var(--line2);background:var(--card);color:var(--text);border-radius:12px;padding:8px 14px;font:inherit;font-size:15px;font-weight:600;cursor:pointer;box-shadow:0 2px 0 var(--line);transition:transform .12s}\n.dst .fl-ficha.sel{border-color:var(--c);background:var(--cs);transform:translateY(-3px);box-shadow:0 0 0 3px var(--cs)}\n.dst .fl-ficha.puesta{border-color:var(--ok-c);background:var(--ok-s);cursor:default;font-size:13.5px;padding:5px 10px}\n.dst .fl-ficha.nop,.dst .fl-cajita.nop{animation:dst-sacude .35s} .dst .fl-cajita.nop{border-color:var(--mal-c)}\n.dst .fl-cajitas{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:10px}\n.dst .fl-cajita{min-height:116px;padding:10px;border:2px dashed var(--c);border-radius:14px;background:color-mix(in srgb,var(--cs) 60%,transparent);cursor:pointer}\n.dst .fl-cajita b{display:block;text-align:center;color:var(--c);margin-bottom:8px} .dst .fl-dentro{display:flex;flex-wrap:wrap;justify-content:center;gap:6px}\n.dst .fl-listo{display:inline-flex;align-items:center;gap:6px;color:var(--ok-c);font-weight:700;align-self:center}\n.dst .fl-juegos{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;width:100%;max-width:780px}\n.dst .fl-juego{display:flex;align-items:center;gap:12px;text-align:left;border:1.5px solid var(--line2);background:var(--card);border-radius:14px;padding:12px 14px;font:inherit;color:inherit;cursor:pointer;transition:transform .15s,border-color .15s}\n.dst .fl-juego:hover{border-color:var(--c);transform:translateY(-2px)}\n.dst .fj-ico{display:grid;place-items:center;flex:none;width:42px;height:42px;border-radius:12px;background:var(--cs);color:var(--c)} .dst .fj-ico .dsti{width:22px;height:22px}\n.dst .fl-juego small{display:block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--c)} .dst .fl-juego b{font-size:14px}\n@media (max-width:760px){\n  .dst .tp-cols{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 14px;padding:0 12px}\n  .dst .tp-fuste{min-height:220px;padding:14px 8px} .dst .tp-techo b{font-size:22px}\n  .dst .fl-escena{min-height:420px;padding:16px 12px 18px;border-radius:18px} .dst .fl-t{font-size:20px}\n  .dst .fl-mega{font-size:72px} .dst .fl-mega.chico{font-size:50px}\n  .dst .fl-sub{padding:10px 14px;min-height:60px} .dst .fl-sub-t{font-size:15px}\n  .dst .fl-cartas{width:100%;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px} .dst .fl-cartas .fl-carta{width:100%;height:178px}\n  .dst .fl-carta{width:min(300px,80vw);height:146px} .dst .fl-cara{padding:10px} .dst .fl-cara.ds{font-size:13px;line-height:1.35} .dst .fl-cara.fr b{font-size:14.5px}\n  .dst .fl-cajitas{grid-template-columns:1fr} .dst .fl-cajita{min-height:70px}\n  .dst .fl-rels{grid-template-columns:1fr} .dst .fl-familia,.dst .fl-panel,.dst .fl-todo{min-width:0;width:100%}\n  .dst .fl-modelo > .fl-fila{flex-direction:column;align-items:stretch} .dst .fl-vista{min-width:0}\n  .dst .fl-caja.grande{font-size:16px;padding:10px 16px} .dst .fl-q{font-size:17px} .dst .fl-op{font-size:15px;padding:10px 14px}\n  .dst .fpd h2{font-size:28px}\n}\n/* pantallas anchas: la filmina se agranda para llenar el espacio */\n@media (min-width:1350px){ .dst .fl-cuerpo{zoom:1.12} .dst .fl-t{font-size:29px} .dst .fl-sub-t{font-size:18.5px} .dst .tp-col b{font-size:19px} .dst .tp-techo b{font-size:31px} }\n@media (min-width:1650px){ .dst .fl-cuerpo{zoom:1.25} .dst .fl-t{font-size:32px} .dst .fl-sub-t{font-size:20px} }\n.dst .fpd-vozsel{display:flex;justify-content:center;align-items:center;gap:8px;flex-wrap:wrap;margin-top:10px;font-size:13.5px;color:var(--text2)}\n.dst .fpd-vozsel select{font:inherit;font-size:13.5px;max-width:min(360px,80vw);padding:5px 8px;border-radius:8px;border:1px solid var(--line2);background:var(--card);color:var(--text)}\n.dst .fpd-vozsel .linkb{font-size:13.5px}\n.dst .fpd-vozaviso{max-width:560px;margin:8px auto 0!important;font-size:12.5px!important;color:var(--muted)!important}\n"; document.head.appendChild(s); })();
window.DST_DATOS = {"temas": [{"id": "pud", "titulo": "PUD y flujo de análisis", "color": "teal", "ico": "ciclo", "corto": "Fases, flujos de trabajo, para qué sirve el análisis, trabajadores y actividades.", "tarjetas": [{"id": "pud", "nombre": "Proceso Unificado de Desarrollo (PUD)", "que": "Un marco de proceso para desarrollar software: dice quién hace qué, cuándo y cómo. Se adapta a cada proyecto y usa UML en todos sus modelos.", "para": "Ordenar el desarrollo en ciclos, fases, iteraciones y flujos de trabajo, cada uno con sus trabajadores y artefactos.", "ej": "Cada iteración es un miniproyecto que pasa por requerimientos, análisis, diseño, implementación y prueba.", "truco": "Tres rasgos: <b>dirigido por casos de uso</b>, <b>centrado en la arquitectura</b> e <b>iterativo e incremental</b>.", "ojo": "No es en cascada: los flujos se repiten en cada iteración.", "ico": ""}, {"id": "dirigido", "nombre": "Dirigido por casos de uso", "que": "Los casos de uso son el hilo de todo el proceso: se especifican, se analizan, se diseñan y de ellos salen las pruebas.", "para": "Que todo lo que se construye responda a algo que el usuario necesita.", "ej": "En el análisis, cada caso de uso tiene su realización de caso de uso–análisis, con trazabilidad hacia él.", "truco": "", "ojo": "Los casos de uso guían la arquitectura, y la arquitectura influye en qué casos de uso se eligen.", "ico": ""}, {"id": "arquitectura", "nombre": "Centrado en la arquitectura", "que": "La arquitectura es una vista del diseño completo con lo más importante resaltado y sin los detalles.", "para": "Dar una estructura estable sobre la que crecen las iteraciones.", "ej": "El arquitecto arranca con los casos de uso clave; la arquitectura se descubre a medida que maduran.", "truco": "", "ojo": "Los casos de uso tienen que encajar en la arquitectura, y la arquitectura tiene que permitir todos los casos de uso, los de ahora y los futuros.", "ico": ""}, {"id": "iterativo", "nombre": "Iterativo e incremental", "que": "El trabajo se divide en miniproyectos. Cada <b>iteración</b> es una pasada por los flujos de trabajo y deja un <b>incremento</b>: el producto crece.", "para": "Bajar el riesgo: si algo sale mal, se pierde un incremento y no el proyecto.", "ej": "", "truco": "Iteración = los pasos del flujo. Incremento = lo que crece el producto.", "ojo": "Las iteraciones se planifican y se controlan: no son improvisadas.", "ico": ""}, {"id": "fases", "nombre": "Las cuatro fases", "que": "Cada ciclo del PUD tiene cuatro fases, y cada una termina con un hito: <b>Inicio</b>, <b>Elaboración</b>, <b>Construcción</b> y <b>Transición</b>.", "para": "Saber en qué momento está el proyecto y qué se espera de él.", "ej": "Inicio: alcance, análisis de negocio y riesgos. Elaboración: la mayoría de los casos de uso y la línea base de la arquitectura. Construcción: el sistema completo. Transición: versión beta con usuarios.", "truco": "", "ojo": "El análisis pesa más en <b>Elaboración</b>: ahí se analizan la mayoría de los casos de uso para llegar a una arquitectura estable.", "ico": ""}, {"id": "workflows", "nombre": "Flujos de trabajo", "que": "Lo que se hace en cada iteración: <b>Requerimientos</b>, <b>Análisis</b>, <b>Diseño</b>, <b>Implementación</b> y <b>Prueba</b>. Cada uno deja su modelo.", "para": "Repartir el trabajo: cada flujo toma el modelo anterior y lo acerca un paso más al código.", "ej": "Requerimientos deja el modelo de casos de uso; análisis, el modelo de análisis; diseño, el de diseño.", "truco": "", "ojo": "El peso de cada flujo cambia según la fase.", "ico": ""}, {"id": "analisis", "nombre": "El flujo de trabajo de análisis", "que": "Toma los requerimientos y los refina y estructura en el lenguaje del desarrollador.", "para": "Tener una especificación más precisa de los requerimientos, fácil de mantener, que ayuda a dar forma al sistema: es una primera aproximación al diseño.", "ej": "De un caso de uso escrito para el cliente sale una realización con pantalla, gestor y entidades.", "truco": "", "ojo": "Trampa del parcial 2026: entender los requerimientos no funcionales y las restricciones de la plataforma, capturar interfaces entre subsistemas y crear una abstracción sin costuras de la implementación son propósitos del <b>diseño</b>.", "ico": ""}, {"id": "cu-vs-an", "nombre": "Modelo de casos de uso y modelo de análisis", "que": "El de casos de uso habla el lenguaje del cliente y mira el sistema desde afuera; el de análisis habla el del desarrollador y lo mira desde adentro.", "para": "Separar el contrato con el cliente de la estructura interna que después se diseña.", "ej": "Casos de uso: estructurado por casos de uso, puede tener redundancias. Análisis: estructurado por clases estereotipadas y paquetes, sin redundancias.", "truco": "", "ojo": "El que puede tener redundancias e inconsistencias es el de <b>casos de uso</b>, no el de análisis.", "ico": ""}, {"id": "trabajadores", "nombre": "Trabajadores del análisis", "que": "Tres roles: <b>Arquitecto</b>, <b>Ingeniero de casos de uso</b> e <b>Ingeniero de componentes</b>.", "para": "Saber quién responde por cada artefacto.", "ej": "Arquitecto: la integridad del modelo de análisis y su arquitectura. Ingeniero de CU: las realizaciones de CU–análisis. Ingeniero de componentes: las clases y los paquetes del análisis.", "truco": "", "ojo": "El especificador de casos de uso y el diseñador de interfaz son de <b>requerimientos</b>.", "ico": ""}, {"id": "actividades", "nombre": "Actividades del análisis", "que": "<b>Análisis de la arquitectura</b> (arquitecto), <b>Analizar un caso de uso</b> (ingeniero de CU), <b>Analizar una clase</b> y <b>Analizar un paquete</b> (ingeniero de componentes).", "para": "Ordenar el trabajo del análisis.", "ej": "Al analizar un caso de uso se arma su realización: se encuentran las clases y se reparte el comportamiento (ahí entran los GRASP).", "truco": "", "ojo": "«Implementar un subsistema» es de implementación, no del análisis.", "ico": ""}, {"id": "dominio", "nombre": "Dominio del problema y de la solución", "que": "El dominio del problema es el negocio que se quiere resolver: sus conceptos, reglas y restricciones, sin tecnología. El de la solución son las decisiones técnicas.", "para": "Saber dónde está parado cada modelo.", "ej": "Requerimientos y análisis están en el dominio del problema; diseño e implementación, en el de la solución.", "truco": "", "ojo": "Por eso el análisis no decide lenguaje ni base de datos.", "ico": ""}, {"id": "opciones", "nombre": "Tres opciones para el modelo de análisis", "que": "1) Mantenerlo consistente toda la vida del sistema. 2) Usarlo como herramienta transitoria y dejarlo al empezar el diseño. 3) No usarlo y analizar dentro de requerimientos o del diseño.", "para": "Elegir según el costo y el beneficio.", "ej": "Mantenerlo conviene en sistemas complejos y de vida larga; trabajar sin modelo, solo en sistemas simples.", "truco": "", "ojo": "", "ico": ""}], "juegos": [{"id": "pud-quien", "tipo": "quien", "titulo": "¿Quién soy? Fases, rasgos y trabajadores", "consigna": "Leé las pistas y elegí. Con menos pistas, más puntos.", "items": [{"r": "Inicio", "g": "fase", "pistas": ["Soy la primera fase del ciclo.", "Defino el alcance y el análisis de negocio del proyecto.", "Identifico y priorizo los riesgos más importantes."], "ex": ""}, {"r": "Elaboración", "g": "fase", "pistas": ["Soy una fase del PUD.", "Al terminarme queda la línea base de la arquitectura.", "En mí, el flujo de análisis tiene más peso."], "ex": "En elaboración se analiza la mayoría de los casos de uso para llegar a una arquitectura estable."}, {"r": "Construcción", "g": "fase", "pistas": ["Soy una fase del PUD.", "La arquitectura crece hasta ser el sistema completo.", "Al final, el producto tiene todos los casos de uso acordados."], "ex": ""}, {"r": "Transición", "g": "fase", "pistas": ["Soy la última fase del ciclo.", "Un grupo chico de usuarios prueba una versión beta.", "Se corrigen defectos y se entrega el producto."], "ex": ""}, {"r": "Arquitecto", "g": "trab", "pistas": ["Soy un trabajador del flujo de análisis.", "Respondo por la integridad del modelo de análisis.", "Hago el análisis de la arquitectura."], "ex": ""}, {"r": "Ingeniero de casos de uso", "g": "trab", "pistas": ["Soy un trabajador del análisis.", "Respondo por las realizaciones de caso de uso–análisis.", "Mi actividad es «Analizar un caso de uso»."], "ex": ""}, {"r": "Ingeniero de componentes", "g": "trab", "pistas": ["Soy un trabajador del análisis.", "Respondo por las clases y los paquetes del análisis.", "Analizo una clase y analizo un paquete."], "ex": ""}, {"r": "Iterativo e incremental", "g": "rasgo", "pistas": ["Soy uno de los tres rasgos del PUD.", "Divido el trabajo en miniproyectos.", "Cada vuelta deja el producto un poco más grande."], "ex": ""}, {"r": "Dirigido por casos de uso", "g": "rasgo", "pistas": ["Soy uno de los tres rasgos del PUD.", "Soy el hilo que une requerimientos, análisis, diseño y pruebas.", "Gracias a mí, cada caso de uso tiene su realización en el análisis."], "ex": ""}], "distr": [["Especificador de casos de uso", "trab"], ["Diseñador de interfaz de usuario", "trab"], ["Centrado en la arquitectura", "rasgo"]]}, {"id": "pud-orden", "tipo": "ordenar", "titulo": "Ponelo en orden", "consigna": "Tocá las fichas en el orden correcto. Si te equivocás, tocá la ficha puesta para sacarla.", "rondas": [{"t": "Las fases de un ciclo del PUD", "items": ["Inicio", "Elaboración", "Construcción", "Transición"], "ex": "Cada fase termina con un hito. El análisis pesa más en elaboración."}, {"t": "Los flujos de trabajo, del cliente al código", "items": ["Requerimientos", "Análisis", "Diseño", "Implementación", "Prueba"], "ex": "Cada flujo toma el modelo del anterior."}, {"t": "Los modelos, del cliente al código", "items": ["Modelo de casos de uso", "Modelo de análisis", "Modelo de diseño", "Modelo de implementación"], "ex": "El análisis está entre los casos de uso (lenguaje del cliente) y el diseño (la solución)."}]}, {"id": "pud-clasif", "tipo": "clasificar", "titulo": "¿Análisis, diseño o requerimientos?", "consigna": "Mandá cada propósito al flujo de trabajo que le corresponde. Tocá una ficha y después la caja (o arrastrala).", "cajas": ["Análisis", "Diseño", "Requerimientos"], "items": [["Refinar y estructurar los requerimientos", 0, "Es el propósito principal del análisis."], ["Dar una especificación más precisa de los requerimientos", 0, "Propósito del análisis (pregunta del parcial 2026)."], ["Describir el sistema en el lenguaje del desarrollador", 0, "El análisis usa el lenguaje del desarrollador; requerimientos, el del cliente."], ["Hacer una primera aproximación al diseño", 0, "El análisis es un primer corte del diseño."], ["Comprender los requerimientos no funcionales y las restricciones de la plataforma", 1, "Es del diseño: el análisis los deja como requisitos especiales."], ["Capturar las interfaces entre subsistemas", 1, "Es del diseño (trampa del parcial 2026)."], ["Crear una abstracción sin costuras de la implementación", 1, "Es del diseño (trampa del parcial 2026)."], ["Elegir el lenguaje de programación y la base de datos", 1, "Son decisiones de la solución: diseño."], ["Escribir los casos de uso con el cliente", 2, "Es del flujo de requerimientos."], ["Hablar en el lenguaje del cliente", 2, "El modelo de casos de uso usa el lenguaje del cliente."]]}, {"id": "pud-cuvsan", "tipo": "clasificar", "titulo": "¿Casos de uso o análisis?", "consigna": "¿De qué modelo es cada característica?", "cajas": ["Modelo de casos de uso", "Modelo de análisis"], "items": [["Usa el lenguaje del cliente", 0, ""], ["Da una vista externa del sistema", 0, ""], ["Se estructura por casos de uso", 0, ""], ["Funciona como contrato con el cliente", 0, ""], ["Puede tener redundancias e inconsistencias", 0, "El de análisis no debería tenerlas: los estructura y los precisa."], ["Usa el lenguaje del desarrollador", 1, ""], ["Da una vista interna del sistema", 1, ""], ["Se estructura por clases estereotipadas y paquetes", 1, ""], ["Es un primer corte del diseño", 1, ""]]}, {"id": "pud-mapa", "tipo": "mapa", "titulo": "Quién hace qué en el análisis", "consigna": "Completá el mapa: tocá un cuadro vacío y después la ficha que va ahí.", "ancho": 1000, "alto": 470, "nodos": [["arq", "Arquitecto", 120, 60, false], ["icu", "Ingeniero de casos de uso", 120, 200, false], ["ico", "Ingeniero de componentes", 120, 360, false], ["a1", "Análisis de la arquitectura", 500, 60, true], ["a2", "Analizar un caso de uso", 500, 200, true], ["a3", "Analizar una clase", 500, 320, true], ["a4", "Analizar un paquete", 500, 420, true], ["r1", "Descripción de la arquitectura", 870, 60, false], ["r2", "Realización de CU–análisis", 870, 200, true], ["r3", "Clase del análisis", 870, 320, false], ["r4", "Paquete del análisis", 870, 420, true]], "aristas": [["arq", "a1", "hace"], ["icu", "a2", "hace"], ["ico", "a3", "hace"], ["ico", "a4", "hace"], ["a1", "r1", "produce"], ["a2", "r2", "produce"], ["a3", "r3", "produce"], ["a4", "r4", "produce"]], "extra": ["Implementar un subsistema", "Especificar un caso de uso"], "ex": "Arquitecto → análisis de la arquitectura; ingeniero de CU → analizar un caso de uso (deja la realización); ingeniero de componentes → analizar una clase y analizar un paquete."}, {"id": "pud-vf", "tipo": "vf", "titulo": "Contrarreloj del PUD", "consigna": "Verdadero o falso, rápido. Si le pegás varias seguidas, sumás más.", "items": [["El PUD es un proceso en cascada.", false, "Es iterativo e incremental: los flujos se repiten en cada iteración."], ["El análisis pesa más en la fase de elaboración.", true, "Ahí se analizan la mayoría de los casos de uso para lograr una arquitectura estable."], ["Elegir el lenguaje de programación es parte del análisis.", false, "Es del diseño: el análisis está en el dominio del problema."], ["El modelo de análisis está en el lenguaje del desarrollador.", true, "El de casos de uso es el que usa el lenguaje del cliente."], ["El modelo de análisis puede tener redundancias e inconsistencias.", false, "Eso le pasa al de casos de uso; el análisis los estructura y los precisa."], ["El especificador de casos de uso es un trabajador del análisis.", false, "Es de requerimientos. Los del análisis son arquitecto, ingeniero de CU e ingeniero de componentes."], ["Cada fase del PUD termina con un hito.", true, "El hito dice si se puede pasar a la fase siguiente."], ["Por cada caso de uso hay una realización de caso de uso–análisis.", true, "Es lo que significa «dirigido por casos de uso» en el análisis."], ["Capturar las interfaces entre subsistemas es un propósito del análisis.", false, "Es del diseño (trampa del parcial 2026)."], ["En sistemas simples se puede trabajar sin modelo de análisis.", true, "Es una de las tres opciones del PUD: analizar dentro de requerimientos o del diseño."], ["Iteración e incremento son lo mismo.", false, "La iteración son los pasos del flujo; el incremento, lo que crece el producto."], ["El ingeniero de componentes analiza clases y paquetes.", true, "Sus actividades son «Analizar una clase» y «Analizar un paquete»."], ["El dominio del problema incluye la base de datos elegida.", false, "La base de datos es del dominio de la solución."], ["Los casos de uso guían la arquitectura y la arquitectura influye en qué casos de uso se eligen.", true, "Se desarrollan juntos."]]}, {"id": "pud-escribir", "tipo": "escribir", "titulo": "Escribilo", "consigna": "Leé la definición y escribí el nombre. Si no te sale, pedí una pista.", "items": [{"d": "La fase del PUD en la que el análisis tiene más peso.", "r": "Elaboración", "alt": [], "ex": ""}, {"d": "El trabajador que responde por la integridad del modelo de análisis.", "r": "Arquitecto", "alt": [], "ex": ""}, {"d": "La actividad del análisis que hace el ingeniero de casos de uso.", "r": "Analizar un caso de uso", "alt": ["analizar caso de uso", "analizar un cu"], "ex": ""}, {"d": "El ámbito del negocio que se quiere resolver, con sus conceptos y reglas, sin tecnología.", "r": "Dominio del problema", "alt": [], "ex": ""}, {"d": "Lo que crece el producto en cada iteración.", "r": "Incremento", "alt": [], "ex": ""}, {"d": "El flujo de trabajo que deja el modelo de casos de uso.", "r": "Requerimientos", "alt": ["captura de requerimientos", "requisitos", "captura de requisitos"], "ex": ""}, {"d": "La última fase de un ciclo del PUD, con una versión beta para usuarios.", "r": "Transición", "alt": [], "ex": ""}]}]}, {"id": "modelo", "titulo": "Modelo de análisis", "color": "violeta", "ico": "clases", "corto": "Artefactos del análisis y las tres clases de análisis: interfaz, control y entidad.", "tarjetas": [{"id": "modelo", "nombre": "Modelo de análisis", "que": "Una jerarquía de paquetes del análisis que contienen clases del análisis y realizaciones de casos de uso. El paquete de más alto nivel es el sistema de análisis.", "para": "Describir los casos de uso con objetos, en el lenguaje del desarrollador.", "ej": "Sus artefactos: clase del análisis, realización de CU–análisis, paquete del análisis y descripción de la arquitectura.", "truco": "", "ojo": "Componente y nodo no son del análisis: son de implementación y despliegue.", "ico": ""}, {"id": "clase", "nombre": "Clase del análisis", "que": "Una abstracción de una o más clases (o subsistemas) del diseño, centrada en los requerimientos funcionales.", "para": "Pensar el sistema sin atarse a la tecnología.", "ej": "Tiene atributos conceptuales, responsabilidades (no operaciones con firma) y relaciones conceptuales.", "truco": "", "ojo": "Los requerimientos no funcionales se posponen como <b>requisitos especiales</b>. Siempre es de uno de tres estereotipos: interfaz, control o entidad.", "ico": ""}, {"id": "boundary", "nombre": "Clase de interfaz «boundary»", "que": "Modela la interacción entre el sistema y sus actores: pantallas, formularios, interfaces con otros sistemas o con dispositivos.", "para": "Que un cambio en la interfaz quede aislado en ella.", "ej": "PantallaRegistrarPago, InterfazSistemaBancario, ImpresoraTicket… y los documentos que emite el caso de uso (PdfReceta).", "truco": "", "ojo": "Describe <i>qué</i> se intercambia, no cómo se dibuja. Cada una se asocia con al menos un actor.", "ico": "bnd"}, {"id": "control", "nombre": "Clase de control «control»", "que": "Coordina, secuencia y controla a otros objetos; encapsula el control de un caso de uso y la lógica de negocio compleja.", "para": "Hacer de intermediaria entre la interfaz y las entidades: si cambia la lógica, cambian pocas clases.", "ej": "GestorRegistrarPago: recibe lo que manda la pantalla y les pide cosas a las entidades.", "truco": "En la cátedra se llama <b>Gestor</b> y es el patrón Controlador.", "ojo": "", "ico": "ctl"}, {"id": "entity", "nombre": "Clase de entidad «entity»", "que": "Modela información de vida larga, casi siempre persistente, y el comportamiento que va con ella.", "para": "Representar los conceptos del negocio que maneja el sistema.", "ej": "Préstamo, Cuota, Cliente, Estado, CambioEstado.", "truco": "", "ojo": "Sale del modelo de dominio: tiene trazabilidad hacia el dominio del problema.", "ico": "ent"}, {"id": "fabpura", "nombre": "Fabricación pura", "que": "Una clase que no viene del dominio del problema: se inventa para construir mejor la solución.", "para": "Ganar calidad (cohesión, poco acoplamiento) sin cargar a las entidades con lo que no les toca.", "ej": "Las de interfaz y las de control son fabricaciones puras: aparecen por primera vez en el análisis.", "truco": "", "ojo": "Las de entidad no lo son: tienen traza hacia el dominio.", "ico": ""}, {"id": "realizacion", "nombre": "Realización de caso de uso–análisis", "que": "Una colaboración que cuenta cómo se lleva a cabo un caso de uso con clases del análisis y sus objetos.", "para": "Pasar del caso de uso (qué hace el sistema) a los objetos que lo hacen.", "ej": "Incluye diagramas de clases (vista estática), diagramas de interacción por escenario (secuencia o comunicación), el flujo de sucesos–análisis y los requisitos especiales.", "truco": "", "ojo": "Tiene una dependencia «trace» hacia el caso de uso. Su vista estática lleva <b>solo las clases del escenario</b>.", "ico": ""}, {"id": "paquete", "nombre": "Paquete del análisis", "que": "Agrupa clases del análisis, realizaciones y otros paquetes.", "para": "Dividir el sistema en piezas manejables.", "ej": "Por proceso del negocio o por actor.", "truco": "", "ojo": "Alta cohesión adentro y poco acoplamiento con los otros paquetes.", "ico": ""}, {"id": "arqdesc", "nombre": "Descripción de la arquitectura", "que": "La vista del modelo de análisis con lo que es significativo para la arquitectura.", "para": "Mostrar lo esencial: la división en paquetes, las clases clave y las realizaciones de la funcionalidad crítica.", "ej": "La arma el arquitecto en el análisis de la arquitectura.", "truco": "", "ojo": "", "ico": ""}], "juegos": [{"id": "modelo-clasif", "tipo": "clasificar", "titulo": "¿Interfaz, control o entidad?", "consigna": "Mandá cada clase (o cada tarea) a su estereotipo.", "cajas": ["@{bnd} Interfaz «boundary»", "@{ctl} Control «control»", "@{ent} Entidad «entity»"], "items": [["PantallaRegistrarPago", 0, "Las pantallas son de interfaz."], ["GestorRegistrarPago", 1, "El gestor de un caso de uso es la clase de control."], ["Préstamo", 2, "Concepto del negocio con información que dura: entidad."], ["Cuota", 2, ""], ["InterfazSistemaBancario", 0, "La comunicación con otro sistema también es interfaz."], ["ImpresoraTicket", 0, "Un dispositivo con el que el sistema interactúa: interfaz."], ["Estado", 2, ""], ["CambioEstado", 2, "Guarda la historia de estados: es información persistente."], ["PdfReceta", 0, "Los documentos que emite el caso de uso se modelan como interfaz."], ["GestorEvaluarSolicitud", 1, ""], ["Coordina el orden de los pasos del caso de uso", 1, ""], ["Muestra datos y toma lo que ingresa el actor", 0, ""], ["Guarda información que dura en el tiempo", 2, ""]]}, {"id": "modelo-quien", "tipo": "quien", "titulo": "¿Quién soy? Clases y artefactos", "consigna": "Adiviná con la menor cantidad de pistas.", "items": [{"r": "Clase de interfaz", "g": "clase", "pistas": ["Soy un estereotipo de clase del análisis.", "Si cambia la pantalla, el cambio queda en mí.", "En la cátedra me llamo PantallaX."], "ex": ""}, {"r": "Clase de control", "g": "clase", "pistas": ["Soy un estereotipo de clase del análisis.", "Coordino y secuencio a otros objetos.", "En la cátedra me llamo GestorX."], "ex": ""}, {"r": "Clase de entidad", "g": "clase", "pistas": ["Soy un estereotipo de clase del análisis.", "Guardo información de vida larga.", "Vengo del modelo de dominio: Préstamo, Cuota, Cliente."], "ex": ""}, {"r": "Realización de CU–análisis", "g": "art", "pistas": ["Soy un artefacto del análisis.", "Soy una colaboración.", "Tengo una dependencia «trace» hacia un caso de uso."], "ex": ""}, {"r": "Paquete del análisis", "g": "art", "pistas": ["Soy un artefacto del análisis.", "Agrupo clases y realizaciones.", "Me piden alta cohesión adentro y poco acoplamiento afuera."], "ex": ""}, {"r": "Descripción de la arquitectura", "g": "art", "pistas": ["Soy un artefacto del análisis.", "Muestro solo lo significativo para la arquitectura.", "Me arma el arquitecto."], "ex": ""}, {"r": "Fabricación pura", "g": "concepto", "pistas": ["No vengo del dominio del problema.", "Me inventan para que la solución tenga más calidad.", "Las pantallas y los gestores lo son."], "ex": ""}, {"r": "Requisito especial", "g": "concepto", "pistas": ["Soy un requerimiento que el análisis deja para después.", "Soy no funcional: rendimiento, seguridad, persistencia…", "Viajo en la realización hasta el diseño."], "ex": ""}], "distr": [["Componente", "art"], ["Nodo", "art"], ["Clase de utilidad", "clase"], ["Trazabilidad", "concepto"]]}, {"id": "modelo-unir", "tipo": "unir", "titulo": "Cada artefacto con lo que es", "consigna": "Uní con flechas: tocá uno de la izquierda y después su pareja (o arrastrá).", "pares": [["Modelo de análisis", "Jerarquía de paquetes con clases y realizaciones"], ["Clase del análisis", "Abstracción con atributos conceptuales y responsabilidades"], ["Realización de CU–análisis", "Colaboración que cuenta cómo se hace un caso de uso"], ["Paquete del análisis", "Agrupa elementos con alta cohesión"], ["Descripción de la arquitectura", "Lo significativo para la arquitectura"]]}, {"id": "modelo-caso", "tipo": "caso", "titulo": "¿Qué estereotipo le ponés?", "consigna": "Leé la situación y elegí.", "items": [{"s": "El caso de uso tiene que imprimir un comprobante de pago para el cliente.", "q": "¿Cómo modelás el comprobante?", "op": ["Clase de interfaz («boundary»)", "Clase de entidad", "Clase de control", "No se modela"], "r": 0, "ex": "Lo que el sistema emite hacia afuera (documentos, impresiones) se modela con clases de interfaz, como PdfReceta."}, {"s": "El sistema le consulta el saldo a un sistema bancario externo.", "q": "¿Qué clase representa esa comunicación?", "op": ["Una clase de interfaz", "Una clase de entidad", "Una clase de control", "Ninguna: es un actor"], "r": 0, "ex": "El sistema bancario es un actor, y la comunicación con él es una clase de interfaz."}, {"s": "Hay que guardar los pagos para consultarlos años después.", "q": "¿Qué es Pago?", "op": ["Una clase de entidad", "Una clase de interfaz", "Una clase de control", "Un requisito especial"], "r": 0, "ex": "Información de vida larga y persistente: entidad."}, {"s": "Alguien tiene que decidir el orden: buscar el préstamo, calcular la mora y registrar el pago.", "q": "¿Qué clase lo hace?", "op": ["La de control (el gestor)", "La pantalla", "El Préstamo", "El actor"], "r": 0, "ex": "La clase de control coordina y secuencia: es el patrón Controlador."}, {"s": "En la vista estática de «Registrar pago» dibujás todas las clases del dominio, aunque el escenario use tres.", "q": "¿Está bien?", "op": ["No: van solo las clases que usa el escenario", "Sí: la vista estática es todo el dominio", "Sí, pero sin la pantalla", "No: no van las entidades"], "r": 0, "ex": "El parcial pide «las clases necesarias», no todo el dominio."}, {"s": "La pantalla busca los préstamos en la base y calcula el saldo ella misma.", "q": "¿Qué está mal?", "op": ["La interfaz tiene lógica de negocio: eso va en el gestor", "Nada", "Falta una entidad Saldo", "La pantalla debería ser de entidad"], "r": 0, "ex": "La interfaz solo muestra y toma datos; la lógica va en la clase de control."}, {"s": "Te preguntan qué tiene una realización de caso de uso–análisis.", "q": "Marcá todo lo que incluye.", "op": ["Diagramas de clases con las clases que participan", "Diagramas de interacción por escenario", "El flujo de sucesos–análisis y los requisitos especiales", "El código de los métodos", "El diagrama de despliegue"], "r": [0, 1, 2], "ex": "El código es de implementación y el despliegue, de diseño e implementación."}]}, {"id": "modelo-memoria", "tipo": "memoria", "titulo": "Memotest del análisis", "consigna": "Dá vuelta dos cartas por vez y encontrá los pares.", "pares": [["@{bnd} «boundary»", "PantallaRegistrarPago"], ["@{ctl} «control»", "GestorRegistrarPago"], ["@{ent} «entity»", "Préstamo"], ["Fabricación pura", "Sin traza hacia el dominio"], ["Realización de CU–análisis", "«trace» hacia el caso de uso"], ["Requisito especial", "Un no funcional que queda para el diseño"]]}, {"id": "modelo-mapa", "tipo": "mapa", "titulo": "El mapa del modelo de análisis", "consigna": "Completá el mapa con las fichas.", "ancho": 1000, "alto": 600, "nodos": [["ma", "Modelo de análisis", 500, 40, false], ["pa", "Paquete del análisis", 500, 140, true], ["ca", "Clase del análisis", 260, 260, false], ["rc", "Realización de CU–análisis", 760, 260, true], ["b", "@{bnd} «boundary»", 90, 420, false], ["c", "@{ctl} «control»", 260, 420, false], ["e", "@{ent} «entity»", 430, 420, false], ["bx", "PantallaX", 90, 545, true], ["cx", "GestorX", 260, 545, true], ["ex", "Préstamo", 430, 545, true], ["cu", "Caso de uso", 600, 420, false], ["dc", "Diagrama de clases", 760, 420, false], ["di", "Diagrama de secuencia", 920, 420, true]], "aristas": [["ma", "pa", "se organiza en"], ["pa", "ca", "contiene"], ["pa", "rc", "contiene"], ["ca", "b", "puede ser"], ["ca", "c", "puede ser"], ["ca", "e", "puede ser"], ["b", "bx", "ej."], ["c", "cx", "ej."], ["e", "ex", "ej."], ["rc", "cu", "«trace»", 0.4], ["rc", "dc", "vista estática"], ["rc", "di", "vista dinámica", 0.62]], "extra": ["Componente", "Nodo"], "ex": "El modelo se organiza en paquetes, que tienen clases (de interfaz, control o entidad) y realizaciones; cada realización traza a su caso de uso y tiene una vista estática (clases) y una dinámica (secuencia)."}, {"id": "modelo-vf", "tipo": "vf", "titulo": "Contrarreloj del modelo de análisis", "consigna": "Verdadero o falso, rápido.", "items": [["Las clases de control son fabricaciones puras.", true, "Aparecen recién en el análisis; no tienen traza hacia el dominio."], ["Las clases de entidad son fabricaciones puras.", false, "Tienen traza hacia el dominio del problema."], ["Una clase del análisis define operaciones con su firma completa.", false, "Define responsabilidades a alto nivel; las firmas son del diseño."], ["Cada clase de interfaz se asocia con al menos un actor.", true, ""], ["Componente y nodo son artefactos del modelo de análisis.", false, "Son de implementación y despliegue."], ["La realización de CU–análisis tiene una dependencia «trace» hacia su caso de uso.", true, ""], ["Toda clase del análisis es de interfaz, de control o de entidad.", true, "Siempre encaja en uno de esos tres estereotipos."], ["En la vista estática de una realización van todas las clases del dominio.", false, "Solo las que usa el escenario."], ["Los requerimientos no funcionales se resuelven en el análisis.", false, "Se posponen como requisitos especiales."], ["Un paquete del análisis debería tener alta cohesión y poco acoplamiento.", true, ""], ["La pantalla le puede pedir datos directamente a las entidades.", false, "Lo hace a través del gestor (control)."], ["Los estereotipos «boundary», «control» y «entity» están estandarizados en UML.", true, "Especializan el concepto de clase."]]}]}, {"id": "uml", "titulo": "UML 2.0", "color": "azul", "ico": "uml", "corto": "Modelo, vista y diagrama; los diagramas de estructura, comportamiento e interacción; las relaciones.", "tarjetas": [{"id": "uml", "nombre": "UML", "que": "Un lenguaje gráfico para visualizar, especificar, construir y documentar sistemas orientados a objetos.", "para": "Que todos dibujen los modelos de la misma forma.", "ej": "El PUD usa UML en todos sus modelos.", "truco": "", "ojo": "UML es un lenguaje, no un proceso: fases, iteraciones y flujos son del PUD.", "ico": ""}, {"id": "mvd", "nombre": "Modelo, vista y diagrama", "que": "<b>Modelo</b>: una simplificación completa del sistema desde un punto de vista. <b>Vista</b>: una proyección del modelo que muestra un aspecto. <b>Diagrama</b>: el dibujo de un conjunto de elementos y sus relaciones.", "para": "Con los diagramas se construyen vistas que integran un modelo.", "ej": "La clase Préstamo aparece en la vista estática y en varias secuencias.", "truco": "", "ojo": "Un diagrama incompleto no invalida el modelo (se completa iterando) y cada flujo usa varios diagramas.", "ico": ""}, {"id": "bloques", "nombre": "El modelo conceptual de UML", "que": "Tres partes: <b>bloques de construcción</b> (elementos, relaciones y diagramas), <b>reglas</b> para combinarlos y <b>mecanismos comunes</b>.", "para": "Saber de qué está hecho cualquier modelo UML.", "ej": "Elementos: clase, interfaz, caso de uso, estado, paquete, nota. Reglas: nombres, alcance, visibilidad, integridad y ejecución.", "truco": "", "ojo": "", "ico": ""}, {"id": "mecanismos", "nombre": "Mecanismos comunes", "que": "<b>Especificaciones</b>, <b>adornos</b>, <b>divisiones comunes</b> (clase y objeto, interfaz e implementación) y <b>mecanismos de extensibilidad</b>.", "para": "Darle coherencia al lenguaje y poder extenderlo.", "ej": "Los de extensibilidad son tres: estereotipos, valores etiquetados y restricciones.", "truco": "", "ojo": "", "ico": ""}, {"id": "estereotipo", "nombre": "Estereotipo", "que": "Un mecanismo de extensibilidad que crea un tipo nuevo de elemento a partir de uno que ya existe.", "para": "Darle a un elemento un significado propio.", "ej": "«boundary», «control», «entity», «include», «trace».", "truco": "Se escribe entre « » o con un ícono.", "ojo": "", "ico": ""}, {"id": "estructura", "nombre": "Diagramas de estructura", "que": "Muestran lo estático: <b>clases</b>, <b>objetos</b>, <b>componentes</b>, <b>despliegue</b>, <b>paquetes</b>, estructura compuesta y perfiles.", "para": "", "ej": "El diagrama de clases sirve para modelar Cliente, Préstamo y Cuota con sus atributos, responsabilidades y relaciones (pregunta 1 del parcial 2026).", "truco": "", "ojo": "Componentes, despliegue y estructura compuesta describen la solución física: no se usan en el análisis.", "ico": ""}, {"id": "comportamiento", "nombre": "Diagramas de comportamiento", "que": "Muestran lo dinámico: <b>casos de uso</b>, <b>actividad</b>, <b>máquina de estados</b> y los de interacción.", "para": "", "ej": "", "truco": "", "ojo": "Actividad es de comportamiento pero <b>no</b> de interacción.", "ico": ""}, {"id": "interaccion", "nombre": "Diagramas de interacción", "que": "Un subgrupo de los de comportamiento: <b>secuencia</b>, <b>comunicación</b>, <b>tiempos</b> y <b>visión global de la interacción</b>.", "para": "Mostrar cómo se mandan mensajes los objetos.", "ej": "Secuencia destaca el orden temporal; comunicación, los enlaces entre objetos, y numera los mensajes (1, 1.1, 1.2).", "truco": "", "ojo": "Objetos, secuencia y comunicación muestran objetos (instancias), no clases.", "ico": ""}, {"id": "dependencia", "nombre": "Dependencia", "que": "Una relación de uso: si cambia el que se usa, puede afectar al que lo usa. No hay un enlace estable entre los objetos.", "para": "", "ej": "El gestor recibe una Fecha por parámetro y la usa en un método.", "truco": "Flecha punteada con punta abierta.", "ojo": "", "ico": "dep"}, {"id": "asociacion", "nombre": "Asociación", "que": "Una relación estructural: los objetos de una clase están enlazados con los de otra.", "para": "", "ej": "Un Préstamo conoce siempre sus Cuotas.", "truco": "Línea continua; puede tener navegabilidad, multiplicidad y roles.", "ojo": "", "ico": "aso"}, {"id": "agregacion", "nombre": "Agregación", "que": "Una asociación todo–parte en la que la parte puede existir sola o compartirse.", "para": "", "ej": "Equipo ◇— Jugador.", "truco": "Rombo vacío del lado del todo.", "ojo": "", "ico": "agr"}, {"id": "composicion", "nombre": "Composición", "que": "Una agregación fuerte: la parte pertenece a un solo todo y vive y muere con él.", "para": "", "ej": "Factura ◆— DetalleFactura.", "truco": "Rombo lleno del lado del todo.", "ojo": "", "ico": "com"}, {"id": "generalizacion", "nombre": "Generalización", "que": "Una relación «es un»: el hijo hereda la estructura y el comportamiento del padre.", "para": "", "ej": "PréstamoPersonal es un Préstamo.", "truco": "Línea continua con triángulo vacío hacia el padre.", "ojo": "", "ico": "gen"}, {"id": "realizacion-rel", "nombre": "Realización", "que": "Un elemento especifica un contrato y otro se compromete a cumplirlo.", "para": "", "ej": "Una clase realiza una interfaz; una colaboración realiza un caso de uso.", "truco": "Línea punteada con triángulo vacío.", "ojo": "", "ico": "rea"}], "juegos": [{"id": "uml-clasif", "tipo": "clasificar", "titulo": "¿Estructura, comportamiento o interacción?", "consigna": "Mandá cada diagrama a su grupo. Los de interacción también son de comportamiento: ponelos en «Interacción».", "cajas": ["Estructura", "Comportamiento", "Interacción"], "items": [["Clases", 0, ""], ["Objetos", 0, "Muestra instancias en un instante, pero es estático."], ["Componentes", 0, ""], ["Despliegue", 0, ""], ["Paquetes", 0, ""], ["Estructura compuesta", 0, ""], ["Casos de uso", 1, ""], ["Actividad", 1, "Es de comportamiento pero no de interacción."], ["Máquina de estados", 1, ""], ["Secuencia", 2, ""], ["Comunicación", 2, ""], ["Tiempos", 2, ""], ["Visión global de la interacción", 2, ""]]}, {"id": "uml-unir", "tipo": "unir", "titulo": "Cada relación con su dibujo", "consigna": "Uní el nombre con la flecha que le corresponde.", "pares": [["Dependencia", "@{dep}"], ["Asociación", "@{aso}"], ["Agregación", "@{agr}"], ["Composición", "@{com}"], ["Generalización", "@{gen}"], ["Realización", "@{rea}"]], "ex": {"0": "Punteada con punta abierta.", "2": "Rombo vacío.", "3": "Rombo lleno.", "4": "Continua con triángulo vacío.", "5": "Punteada con triángulo vacío."}}, {"id": "uml-caso", "tipo": "caso", "titulo": "¿Qué relación es?", "consigna": "Leé la situación y elegí la relación (o el diagrama).", "items": [{"s": "Factura y DetalleFactura: el detalle no existe sin su factura y pertenece a una sola.", "q": "¿Qué relación es?", "op": ["Composición", "Agregación", "Asociación simple", "Dependencia"], "r": 0, "ex": "Vive y muere con el todo: composición, rombo lleno del lado de Factura."}, {"s": "Equipo y Jugador: el jugador existe sin el equipo y puede cambiarse de equipo.", "q": "¿Qué relación es?", "op": ["Agregación", "Composición", "Generalización", "Realización"], "r": 0, "ex": "Todo–parte, pero la parte vive sola: agregación."}, {"s": "El gestor recibe una Fecha como parámetro y la usa en un método, sin guardarla.", "q": "¿Qué relación es?", "op": ["Dependencia", "Asociación", "Composición", "Generalización"], "r": 0, "ex": "Es una relación de uso, sin enlace estable."}, {"s": "Un Préstamo conoce siempre a su Cliente.", "q": "¿Qué relación es?", "op": ["Asociación", "Dependencia", "Generalización", "Realización"], "r": 0, "ex": "Hay un enlace estable entre los objetos."}, {"s": "PréstamoPersonal y PréstamoHipotecario son tipos de Préstamo.", "q": "¿Qué relación es?", "op": ["Generalización", "Agregación", "Dependencia", "Asociación"], "r": 0, "ex": "Es una relación «es un»."}, {"s": "La clase ServicioMail cumple el contrato de la interfaz Notificador.", "q": "¿Qué relación es?", "op": ["Realización", "Generalización", "Dependencia", "Composición"], "r": 0, "ex": "Un elemento cumple el contrato que especifica otro."}, {"s": "Hay que modelar Cliente, Préstamo y Cuota con sus atributos, responsabilidades y relaciones.", "q": "¿Qué diagrama usás?", "op": ["Diagrama de clases", "Diagrama de casos de uso", "Diagrama de secuencia", "Diagrama de componentes"], "r": 0, "ex": "Pregunta 1 del parcial 2026."}, {"s": "Querés mostrar los objetos con sus enlaces y los mensajes numerados 1, 1.1, 1.2.", "q": "¿Qué diagrama usás?", "op": ["Comunicación", "Secuencia", "Objetos", "Tiempos"], "r": 0, "ex": "Es el que usa el PUD original para la vista dinámica de las realizaciones."}]}, {"id": "uml-quien", "tipo": "quien", "titulo": "¿Qué diagrama soy?", "consigna": "Adiviná el diagrama con las pistas.", "items": [{"r": "Secuencia", "g": "diag", "pistas": ["Soy un diagrama de interacción.", "Destaco el orden temporal de los mensajes.", "Tengo líneas de vida y fragmentos loop, opt y alt."], "ex": ""}, {"r": "Comunicación", "g": "diag", "pistas": ["Soy un diagrama de interacción.", "Muestro los objetos con sus enlaces.", "Numero los mensajes: 1, 1.1, 1.2…"], "ex": ""}, {"r": "Objetos", "g": "diag", "pistas": ["Soy un diagrama de estructura.", "Muestro instancias, no clases.", "Soy una foto del sistema en un instante."], "ex": ""}, {"r": "Máquina de estados", "g": "diag", "pistas": ["Soy un diagrama de comportamiento.", "Cuento la vida de los objetos de una clase.", "De mi círculo negro sale /new()."], "ex": ""}, {"r": "Despliegue", "g": "diag", "pistas": ["Soy un diagrama de estructura.", "Muestro los nodos físicos y qué corre en cada uno.", "No me usan en el análisis."], "ex": ""}, {"r": "Actividad", "g": "diag", "pistas": ["Soy de comportamiento, pero no de interacción.", "Parezco un diagrama de flujo.", "Muestro acciones, decisiones y caminos en paralelo."], "ex": ""}, {"r": "Paquetes", "g": "diag", "pistas": ["Soy un diagrama de estructura.", "Muestro cómo se divide el modelo y las dependencias entre las partes.", "En el análisis agrupo clases y realizaciones."], "ex": ""}, {"r": "Casos de uso", "g": "diag", "pistas": ["Soy de comportamiento.", "Muestro los actores y lo que hacen con el sistema.", "Tengo relaciones «include» y «extend»."], "ex": ""}], "distr": [["Componentes", "diag"], ["Tiempos", "diag"], ["Clases", "diag"]]}, {"id": "uml-mapa", "tipo": "mapa", "titulo": "El mapa de los diagramas", "consigna": "Completá el mapa: fijate en los ejemplos de abajo para saber qué va arriba.", "ancho": 1000, "alto": 470, "nodo_w": 140, "nodos": [["d", "Diagramas de UML 2.0", 470, 40, false], ["es", "Estructura", 235, 150, true], ["co", "Comportamiento", 700, 150, true], ["cl", "Clases", 80, 280, false], ["ob", "Objetos", 235, 280, false], ["de", "Despliegue", 390, 280, false], ["cu", "Casos de uso", 545, 280, false], ["me", "Máquina de estados", 700, 280, true], ["in", "Interacción", 855, 280, true], ["se", "Secuencia", 745, 410, true], ["cm", "Comunicación", 905, 410, false]], "aristas": [["d", "es", "se dividen en"], ["d", "co", "se dividen en"], ["es", "cl", "ej."], ["es", "ob", "ej."], ["es", "de", "ej."], ["co", "cu", "ej."], ["co", "me", "ej."], ["co", "in", "incluye a los de"], ["in", "se", "ej."], ["in", "cm", "ej."]], "extra": ["Requerimientos", "Elaboración"], "ex": "Estructura: clases, objetos, despliegue. Comportamiento: casos de uso, máquina de estados y el subgrupo de interacción (secuencia, comunicación)."}, {"id": "uml-memoria", "tipo": "memoria", "titulo": "Memotest de UML", "consigna": "Encontrá los pares.", "pares": [["Modelo", "Simplificación completa desde un punto de vista"], ["Vista", "Proyección del modelo que muestra un aspecto"], ["Diagrama", "Dibujo de elementos y relaciones"], ["Estereotipo", "«boundary», «control», «entity»"], ["Bloques de construcción", "Elementos, relaciones y diagramas"], ["Extensibilidad", "Estereotipos, valores etiquetados y restricciones"]]}, {"id": "uml-vf", "tipo": "vf", "titulo": "Contrarreloj de UML", "consigna": "Verdadero o falso, rápido.", "items": [["UML es un proceso de desarrollo.", false, "Es un lenguaje; el proceso es el PUD."], ["La máquina de estados es un diagrama de comportamiento.", true, ""], ["El diagrama de actividad es de interacción.", false, "Es de comportamiento, pero no de interacción."], ["El diagrama de secuencia muestra objetos, no clases.", true, ""], ["La misma clase puede aparecer en varias vistas.", true, ""], ["Si un diagrama está incompleto, el modelo deja de valer.", false, "Los modelos se completan iteración a iteración."], ["En la composición, la parte puede compartirse entre varios todos.", false, "Eso es agregación."], ["La dependencia es una relación de uso.", true, ""], ["La generalización se dibuja con un rombo.", false, "Con un triángulo vacío hacia el padre; el rombo es de agregación o composición."], ["Componentes y despliegue se usan para el modelo de análisis.", false, "Describen la solución física: diseño e implementación."], ["Fases e iteraciones son parte del modelo conceptual de UML.", false, "Son del PUD."], ["El diagrama de comunicación numera los mensajes.", true, ""], ["Estereotipos, valores etiquetados y restricciones son mecanismos de extensibilidad.", true, ""]]}, {"id": "uml-escribir", "tipo": "escribir", "titulo": "Escribilo", "consigna": "Escribí el nombre que corresponde.", "items": [{"d": "Relación todo–parte en la que la parte vive y muere con el todo.", "r": "Composición", "alt": [], "ex": ""}, {"d": "Relación de uso: si cambia uno puede afectar al otro, sin enlace estable.", "r": "Dependencia", "alt": [], "ex": ""}, {"d": "Diagrama de interacción que destaca el orden temporal de los mensajes.", "r": "Secuencia", "alt": ["diagrama de secuencia"], "ex": ""}, {"d": "Mecanismo que crea un tipo nuevo de elemento a partir de uno que existe.", "r": "Estereotipo", "alt": [], "ex": ""}, {"d": "Relación «es un»: el hijo hereda del padre.", "r": "Generalización", "alt": ["herencia"], "ex": ""}, {"d": "Proyección de un modelo que muestra uno de sus aspectos.", "r": "Vista", "alt": [], "ex": ""}]}]}, {"id": "me", "titulo": "Máquina de estados", "color": "naranja", "ico": "estados", "corto": "Estados, transiciones, eventos, guardas, acciones, la notación de la cátedra y CambioEstado.", "tarjetas": [{"id": "maquina", "nombre": "Máquina de estados", "que": "Un diagrama de comportamiento que muestra la vida de los objetos de <b>una</b> clase: en qué estados pueden estar y qué los hace cambiar.", "para": "Modelar las clases cuyo comportamiento depende del estado (lo dicen las reglas del negocio). De paso, descubrir métodos y validar los casos de uso.", "ej": "Préstamo: Solicitado → Programado → Vigente → Finalizado.", "truco": "", "ojo": "No todas las entidades la necesitan (Cliente o TipoPréstamo no). Y es de una sola clase: lo que le pasa a otra no va.", "ico": ""}, {"id": "estado", "nombre": "Estado", "que": "Una situación en la vida del objeto en la que cumple una condición, hace algo o espera un evento.", "para": "", "ej": "Pendiente, Vigente, Pagada, Anulada.", "truco": "Se nombra con un adjetivo o participio: cómo <i>está</i> el objeto.", "ojo": "", "ico": "est"}, {"id": "transicion", "nombre": "Transición", "que": "El paso de un estado a otro cuando ocurre un evento (y se cumple la condición, si la hay).", "para": "", "ej": "Pendiente → Pagada cuando se registra el pago.", "truco": "", "ojo": "Va una flecha por cada cambio que permiten las reglas.", "ico": ""}, {"id": "evento", "nombre": "Evento", "que": "Lo que dispara la transición. En la cátedra es el caso de uso, con su número, en el que pasa el cambio.", "para": "", "ej": "«3. Registrar pago de cuota de un préstamo».", "truco": "", "ojo": "", "ico": ""}, {"id": "guarda", "nombre": "Condición de guarda [ ]", "que": "Una condición que tiene que ser verdadera para que ocurra la transición.", "para": "Separar caminos: un mismo caso de uso puede llevar a dos estados distintos.", "ej": "«2. Evaluar solicitud [evaluación exitosa] /programar()» va a Programada; «2. Evaluar solicitud [evaluación negativa] /anular()», a Anulada.", "truco": "", "ojo": "Se pone solo si hace falta.", "ico": ""}, {"id": "accion", "nombre": "Acción /método()", "que": "Lo que se ejecuta durante la transición. En la cátedra, el método de la clase que hace el cambio.", "para": "", "ej": "/pagar(), /anular(), /finalizar().", "truco": "", "ojo": "El método tiene que estar en la clase de la máquina y ser un mensaje que esa clase recibe en alguna secuencia.", "ico": ""}, {"id": "notacion", "nombre": "Cómo escribe la cátedra una transición", "que": "<code>N. Caso de uso [condición] /método()</code>", "para": "", "ej": "<code>3. Registrar pago de cuota de un préstamo [es la última cuota] /pagar()</code>", "truco": "Primero el evento (el CU con su número), después la condición entre corchetes y al final la acción con barra.", "ojo": "", "ico": ""}, {"id": "inicial", "nombre": "Estado inicial", "que": "Un pseudoestado (círculo negro): el objeto nunca está ahí. De él sale la transición que crea el objeto.", "para": "", "ej": "<code>1. Registrar solicitud de préstamo /new()</code> lleva a Solicitado.", "truco": "Su transición lleva el /new().", "ojo": "", "ico": "ini"}, {"id": "final", "nombre": "Estado final", "que": "Un círculo con un punto adentro: el objeto termina su vida útil.", "para": "", "ej": "Desde Finalizado o Anulado se llega al final.", "truco": "", "ojo": "Pueden llegar varias flechas.", "ico": "fin"}, {"id": "auto", "nombre": "Autotransición", "que": "Una transición que sale de un estado y vuelve al mismo.", "para": "", "ej": "Se paga una cuota que no es la última: el préstamo sigue Vigente.", "truco": "", "ojo": "", "ico": ""}, {"id": "cambioestado", "nombre": "CambioEstado", "que": "Una clase para guardar la historia de los estados: fechaHoraInicio y fechaHoraFin, asociada a Estado (y al responsable, si lo piden).", "para": "Cuando una regla pide fecha, hora o responsable de cada cambio de estado.", "ej": "El estado actual es el CambioEstado sin fechaHoraFin: esEstadoActual().", "truco": "", "ojo": "Si solo importa el estado actual, alcanza con una asociación directa a Estado.", "ico": ""}, {"id": "consistencia-me", "nombre": "Consistencia con las clases", "que": "Los métodos de las transiciones tienen que estar en la clase de la máquina, y los estados tienen que poder representarse (con Estado y su ámbito).", "para": "", "ej": "Si la transición dice /pagar(), Cuota tiene pagar() y alguna secuencia le manda pagar() a una Cuota.", "truco": "", "ojo": "", "ico": ""}], "juegos": [{"id": "me-unir", "tipo": "unir", "titulo": "Cada parte con su nombre", "consigna": "Uní cada pedazo de una máquina de estados con su nombre.", "pares": [["@{ini}", "Estado inicial (pseudoestado)"], ["@{fin}", "Estado final"], ["@{est}", "Estado"], ["3. Registrar pago de cuota", "Evento (el caso de uso)"], ["[es la última cuota]", "Condición de guarda"], ["/pagar()", "Acción (el método)"]]}, {"id": "me-orden", "tipo": "ordenar", "titulo": "Ponelo en orden", "consigna": "Tocá las fichas en el orden correcto.", "rondas": [{"t": "Armá la transición como la escribe la cátedra", "items": ["3.", "Registrar pago de cuota de un préstamo", "[es la última cuota]", "/pagar()"], "ex": "N. Caso de uso [condición] /método()"}, {"t": "Cambiar de estado con CambioEstado", "items": ["Buscar el Estado nuevo (esAmbitoX(), esNombre())", "Obtener la fecha y hora actual", "Ponerle fechaHoraFin al CambioEstado actual", "Crear el nuevo CambioEstado: new(fechaHora, estado)"], "ex": "Primero se busca el estado y la hora; después se cierra el actual y se crea el nuevo."}, {"t": "Cómo armar la máquina en el parcial", "items": ["Leer las reglas de negocio de la clase", "Listar los estados que nombran las reglas", "Poner el inicial con /new()", "Unir los estados: CU [condición] /método()", "Marcar los finales"], "ex": "Las reglas dicen los estados; los casos de uso, los eventos."}]}, {"id": "me-caso", "tipo": "caso", "titulo": "¿Cómo lo modelás?", "consigna": "Leé la regla o la situación y elegí.", "items": [{"s": "Regla: «se debe registrar fecha, hora y responsable de cada cambio de estado del préstamo».", "q": "¿Cómo lo modelás?", "op": ["Una clase CambioEstado con fechaHoraInicio y fechaHoraFin, asociada a Estado y al responsable", "Un atributo estado de tipo texto", "Una asociación directa a Estado", "No se modela en el análisis"], "r": 0, "ex": "Si hay historial o trazabilidad, va CambioEstado. El actual es el que no tiene fechaHoraFin."}, {"s": "Regla: solo importa saber en qué estado está la cuota ahora.", "q": "¿Qué alcanza?", "op": ["Una asociación directa de Cuota a Estado", "Una clase CambioEstado", "Un atributo booleano por cada estado", "Una máquina por cada cuota"], "r": 0, "ex": "Sin historial, alcanza con conocer el Estado actual."}, {"s": "Al evaluar una solicitud, si sale bien queda Programada y si no, Anulada.", "q": "¿Cómo separás los dos caminos?", "op": ["Con condiciones de guarda en dos transiciones del mismo CU", "Con dos casos de uso distintos", "Con un estado intermedio Evaluada", "Con un fragmento alt"], "r": 0, "ex": "El fragmento alt es del diagrama de secuencia, no de la máquina de estados."}, {"s": "Se paga una cuota que no es la última: el préstamo sigue Vigente.", "q": "¿Qué podés dibujar?", "op": ["Una autotransición en Vigente", "Una transición a Pagado", "Un estado final", "Un estado nuevo Pagando"], "r": 0, "ex": "Sale de Vigente y vuelve a Vigente."}, {"s": "Los datos del Cliente se modifican, pero ninguna regla dice que se comporte distinto según su situación.", "q": "¿Lleva máquina de estados?", "op": ["No: solo las clases con estados significativos según las reglas", "Sí: toda entidad la lleva", "Sí, con un solo estado", "Solo si tiene CambioEstado"], "r": 0, "ex": ""}, {"s": "Al cobrarse la última cuota de un PlanDePago, el Préstamo pasa a finalizado.", "q": "En la máquina de estados de PlanDePago, ¿va el cambio del Préstamo?", "op": ["No: la máquina es de una sola clase", "Sí, como transición", "Sí, como estado final", "Sí, como condición"], "r": 0, "ex": "Pregunta 4 del parcial 2026."}, {"s": "En una transición pusiste /liquidar(), pero la clase Cuota no tiene ese método.", "q": "¿Qué problema hay?", "op": ["Inconsistencia: el método de la transición tiene que estar en la clase", "Ninguno: la máquina es independiente", "Hay que sacar la transición", "Falta un estado Liquidada"], "r": 0, "ex": ""}, {"s": "Del círculo negro sale la primera flecha.", "q": "¿Qué acción lleva?", "op": ["/new()", "/crear() en el gestor", "/inicializar()", "Ninguna"], "r": 0, "ex": "Es la transición que crea el objeto."}]}, {"id": "me-quien", "tipo": "quien", "titulo": "¿Quién soy? Piezas de la máquina", "consigna": "Adiviná con pocas pistas.", "items": [{"r": "Estado inicial", "g": "pieza", "pistas": ["Soy un pseudoestado.", "El objeto nunca está en mí.", "De mí sale la flecha con /new()."], "ex": ""}, {"r": "Estado final", "g": "pieza", "pistas": ["Soy un círculo con un punto adentro.", "Cuando el objeto llega a mí, termina su vida útil.", "Me pueden llegar varias flechas."], "ex": ""}, {"r": "Condición de guarda", "g": "parte", "pistas": ["Voy entre corchetes.", "Si soy falsa, la transición no ocurre.", "Gracias a mí, un mismo CU lleva a estados distintos."], "ex": ""}, {"r": "Autotransición", "g": "pieza", "pistas": ["Soy una transición.", "Salgo de un estado…", "…y vuelvo al mismo."], "ex": ""}, {"r": "CambioEstado", "g": "clase", "pistas": ["Soy una clase de entidad.", "Tengo fechaHoraInicio y fechaHoraFin.", "El actual soy yo sin fechaHoraFin."], "ex": ""}, {"r": "Evento", "g": "parte", "pistas": ["Disparo transiciones.", "En la cátedra soy un caso de uso con su número.", "Voy primero en la etiqueta de la transición."], "ex": ""}, {"r": "Acción", "g": "parte", "pistas": ["Me escriben con barra: /algo().", "Soy un método de la clase de la máquina.", "Me ejecuto durante la transición."], "ex": ""}, {"r": "Estado", "g": "pieza", "pistas": ["Soy una situación en la vida del objeto.", "Me nombran con un adjetivo: Pendiente, Vigente.", "Soy un rectángulo con las puntas redondeadas."], "ex": ""}], "distr": [["Transición", "pieza"], ["Fragmento loop", "parte"], ["Estado", "clase"]]}, {"id": "me-completar", "tipo": "completar", "titulo": "Completá la regla", "consigna": "Tocá un hueco y después la ficha que va.", "items": [{"t": "Del estado [[inicial]] sale la transición que lleva [[/new()]].", "extra": ["final", "/crear()"], "ex": ""}, {"t": "Un mismo caso de uso puede llevar a dos estados distintos gracias a la [[condición de guarda]].", "extra": ["autotransición", "acción"], "ex": ""}, {"t": "Si las reglas piden fecha y hora de cada cambio, se usa [[CambioEstado]]; el estado actual es el que no tiene [[fechaHoraFin]].", "extra": ["Estado", "fechaHoraInicio"], "ex": ""}, {"t": "En la etiqueta va primero el [[evento]], después la [[condición]] entre corchetes y al final la [[acción]] con barra.", "extra": ["estado"], "ex": ""}, {"t": "La máquina de estados es de [[una sola clase]], y los métodos de sus transiciones tienen que estar en [[esa clase]].", "extra": ["todas las clases", "el gestor"], "ex": ""}]}, {"id": "me-vf", "tipo": "vf", "titulo": "Contrarreloj de máquina de estados", "consigna": "Verdadero o falso, rápido.", "items": [["Todas las clases de entidad necesitan una máquina de estados.", false, "Solo las que tienen estados significativos según las reglas."], ["El objeto puede quedarse en el estado inicial.", false, "Es un pseudoestado: el objeto nunca está ahí."], ["Un mismo caso de uso puede llevar a dos estados distintos.", true, "Con condiciones de guarda distintas."], ["La condición de guarda va entre corchetes.", true, ""], ["El método de una transición puede ser de otra clase.", false, "Tiene que estar en la clase de la máquina."], ["Con CambioEstado, el estado actual es el que no tiene fechaHoraFin.", true, ""], ["En la cátedra, el evento de una transición es el caso de uso en el que pasa el cambio.", true, ""], ["Si solo importa el estado actual, hace falta CambioEstado.", false, "Alcanza con una asociación directa a Estado."], ["La máquina de estados ayuda a descubrir métodos.", true, ""], ["La máquina de PlanDePago puede mostrar que el Préstamo se finaliza.", false, "Es de una sola clase (pregunta 4 del parcial 2026)."], ["Una autotransición sale y vuelve al mismo estado.", true, ""], ["Los estados se nombran con verbos en infinitivo.", false, "Con adjetivos o participios: Pendiente, Pagada."]]}]}, {"id": "sec", "titulo": "Realizaciones y secuencia", "color": "verde", "ico": "secuencia", "corto": "Cómo se arma un diagrama de secuencia en la cátedra, los fragmentos y los controles de consistencia.", "tarjetas": [{"id": "secuencia", "nombre": "Diagrama de secuencia", "que": "Un diagrama de interacción con los mensajes entre objetos ordenados en el tiempo, de arriba hacia abajo.", "para": "Contar cómo se realiza un escenario del caso de uso: es la vista dinámica de la realización.", "ej": "En el parcial es el tema central del práctico.", "truco": "", "ojo": "Muestra objetos (:Clase), no clases.", "ico": ""}, {"id": "lineas", "nombre": "Las líneas de vida", "que": "Siempre en este orden: <b>actor</b>, <b>pantalla</b> (interfaz), <b>gestor</b> (control) y después las <b>entidades</b>.", "para": "", "ej": "", "truco": "", "ojo": "El actor solo le habla a la pantalla, y la pantalla solo al gestor.", "ico": ""}, {"id": "empieza", "nombre": "Cómo empieza", "que": "Actor → Pantalla: <code>opcionX()</code>. La pantalla se habilita con <code>habilitarVentana()</code> y le avisa al gestor: <code>opcionX()</code>.", "para": "", "ej": "", "truco": "", "ojo": "", "ico": ""}, {"id": "tomar", "nombre": "Pedir y tomar datos", "que": "El gestor le pide a la pantalla (<code>solicitarX()</code>), el actor elige o ingresa (<code>tomarX()</code> a la pantalla) y la pantalla se lo pasa al gestor (<code>tomarX()</code>).", "para": "", "ej": "<code>solicitarSeleccionPrestamo()</code> → <code>tomarSeleccionPrestamo()</code>.", "truco": "", "ojo": "", "ico": ""}, {"id": "fragmentos", "nombre": "Fragmentos combinados", "que": "<b>loop</b>: se repite mientras se cumpla la condición. <b>opt</b>: pasa solo si se cumple. <b>alt</b>: dos o más caminos con condiciones. <b>par</b>: en paralelo.", "para": "", "ej": "loop [por cada préstamo del cliente]: getNumero(), getMonto().", "truco": "", "ojo": "", "ico": ""}, {"id": "asterisco", "nombre": "El asterisco *", "que": "Un mismo mensaje que se repite sobre varios objetos.", "para": "", "ej": "<code>*esEstadoActual()</code> a todos los CambioEstado.", "truco": "Un solo mensaje en el ciclo: <b>*</b>. Varios mensajes: fragmento <b>loop</b>.", "ojo": "", "ico": ""}, {"id": "estado-actual", "nombre": "Preguntar el estado actual", "que": "Con historial, el objeto le manda <code>*esEstadoActual()</code> a sus CambioEstado, y al actual le pide <code>esActivo()</code>, que se lo pregunta a su Estado.", "para": "Que cada objeto responda con lo que conoce (patrón Experto).", "ej": "", "truco": "", "ojo": "El gestor no recorre todo ni compara nombres él.", "ico": ""}, {"id": "cambio", "nombre": "Cambiar de estado con historial", "que": "El gestor busca el Estado nuevo (loop con <code>esAmbitoX()</code> y <code>esNombre()</code>), obtiene la fecha y hora y le pide el cambio al objeto. El objeto le pone <code>setFechaHoraFin()</code> al CambioEstado actual y crea el nuevo con <code>new(fecha, estado)</code>.", "para": "", "ej": "", "truco": "", "ojo": "El CambioEstado lo crea el objeto que los contiene (Creador), no el gestor.", "ico": ""}, {"id": "include", "nombre": "Llamar a otro caso de uso", "que": "Si el caso de uso incluye a otro, el gestor se manda <code>llamarCUX()</code> y se pone una nota «include» CU X.", "para": "", "ej": "", "truco": "", "ojo": "No se dibuja el otro caso de uso adentro.", "ico": ""}, {"id": "fin", "nombre": "Cómo termina", "que": "El gestor se manda <code>finCU()</code>.", "para": "", "ej": "", "truco": "", "ojo": "", "ico": ""}, {"id": "consistencia", "nombre": "Controles de consistencia", "que": "1) Cada objeto de la secuencia es de una clase de la vista estática. 2) Cada mensaje es un método de la clase que lo <b>recibe</b>. 3) Si un objeto le manda mensajes a otro, hay una asociación navegable (o una dependencia) entre sus clases.", "para": "", "ej": "", "truco": "", "ojo": "Es lo que piden en «identifique las inconsistencias».", "ico": ""}, {"id": "vista", "nombre": "Vista estática de la realización", "que": "Un diagrama de clases con las clases de interfaz, control y entidad que participan del escenario, con sus atributos, métodos y relaciones.", "para": "", "ej": "", "truco": "", "ojo": "Solo las clases del escenario, y van la pantalla y el gestor.", "ico": ""}], "juegos": [{"id": "sec-orden", "tipo": "ordenar", "titulo": "Los mensajes en orden", "consigna": "Tocá los mensajes en el orden en que aparecen en la secuencia.", "rondas": [{"t": "Las líneas de vida, de izquierda a derecha", "items": ["Actor", ":Pantalla («boundary»)", ":Gestor («control»)", "Las entidades"], "ex": ""}, {"t": "Cómo empieza toda secuencia", "items": ["Actor → Pantalla: opcionX()", "Pantalla → Pantalla: habilitarVentana()", "Pantalla → Gestor: opcionX()"], "ex": ""}, {"t": "Pedirle un dato al actor", "items": ["Gestor → Pantalla: solicitarX()", "Actor → Pantalla: tomarX()", "Pantalla → Gestor: tomarX()"], "ex": ""}, {"t": "Cambiar de estado con historial", "items": ["Gestor → Gestor: getFechaHoraActual()", "Gestor → Objeto: finalizar(fecha, estado)", "Objeto → CambioEstado: *esEstadoActual()", "Objeto → CambioEstado actual: setFechaHoraFin(fecha)", "Objeto → CambioEstado: new(fecha, estado)"], "ex": "El objeto cierra el CambioEstado actual y crea el nuevo (Creador)."}, {"t": "Confirmar, llamar a otro CU y terminar", "items": ["Gestor → Pantalla: solicitarConfirmacion()", "Actor → Pantalla: tomarConfirmacion()", "Pantalla → Gestor: tomarConfirmacion()", "Gestor → Gestor: llamarCUX() «include»", "Gestor → Gestor: finCU()"], "ex": ""}]}, {"id": "sec-caso", "tipo": "caso", "titulo": "¿Qué fragmento o qué mensaje?", "consigna": "Leé la situación y elegí.", "items": [{"s": "Hay que pedirle número y monto a cada préstamo del cliente.", "q": "¿Qué usás?", "op": ["Un fragmento loop con los dos mensajes", "Un * en cada mensaje", "Un fragmento opt", "Un fragmento par"], "r": 0, "ex": "Varios mensajes en el ciclo: loop. Un solo mensaje: *."}, {"s": "Se manda un único mensaje esEstadoActual() a todos los CambioEstado.", "q": "¿Cómo lo dibujás?", "op": ["Con un * delante del mensaje", "Con un fragmento alt", "Con un fragmento opt", "Con un mensaje por cada objeto"], "r": 0, "ex": ""}, {"s": "Si el cliente tiene deuda, se muestra un aviso; si no, no pasa nada.", "q": "¿Qué fragmento usás?", "op": ["opt", "alt", "loop", "par"], "r": 0, "ex": "opt: pasa solo si se cumple la condición."}, {"s": "Si el pago es en efectivo se hace una cosa, y si es con tarjeta, otra.", "q": "¿Qué fragmento usás?", "op": ["alt", "opt", "loop", "par"], "r": 0, "ex": "alt: elige entre varios caminos con condiciones."}, {"s": "Arranca el caso de uso.", "q": "¿Quién recibe el primer mensaje del actor?", "op": ["La pantalla", "El gestor", "La primera entidad", "La sesión"], "r": 0, "ex": "Actor → Pantalla: opcionX()."}, {"s": "Hay que crear el nuevo CambioEstado.", "q": "¿Quién lo crea?", "op": ["El objeto que cambia de estado, que contiene sus CambioEstado", "El gestor", "La pantalla", "El Estado"], "r": 0, "ex": "Patrón Creador: quien contiene, crea. Si lo crea el gestor, se acopla de más."}, {"s": "En la secuencia, la pantalla le manda getMonto() a :Prestamo.", "q": "¿Qué está mal?", "op": ["La pantalla solo le habla al gestor", "Nada", "Falta un *", "Debería ser un loop"], "r": 0, "ex": ""}, {"s": "En la secuencia, :Cuota recibe pagar(), pero Cuota no tiene pagar() en la vista estática.", "q": "¿Qué control falla?", "op": ["Cada mensaje es un método de la clase que lo recibe", "Cada objeto es de una clase de la vista", "Hay asociación entre las clases", "Ninguno"], "r": 0, "ex": ""}, {"s": "Te piden los controles de consistencia entre la secuencia y la vista estática.", "q": "Marcá todos los que hay que hacer.", "op": ["Cada objeto es de una clase de la vista", "Cada mensaje es un método de la clase que lo recibe", "Si un objeto le manda mensajes a otro, sus clases están asociadas (o hay dependencia)", "Cada atributo aparece como mensaje", "Las clases de interfaz no van en la vista"], "r": [0, 1, 2], "ex": "Es lo que se pregunta en «identifique las inconsistencias» (parcial 2023)."}]}, {"id": "sec-unir", "tipo": "unir", "titulo": "Cada fragmento con lo que hace", "consigna": "Uní con flechas.", "pares": [["loop", "Se repite mientras se cumpla la condición"], ["opt", "Pasa solo si se cumple la condición"], ["alt", "Elige uno entre varios caminos"], ["par", "Corre en paralelo"], ["*mensaje()", "Un solo mensaje repetido a varios objetos"], ["«include»", "Llama a otro caso de uso con llamarCUX()"]]}, {"id": "sec-completar", "tipo": "completar", "titulo": "Completá la secuencia", "consigna": "Tocá un hueco y después la ficha.", "items": [{"t": "El actor le manda [[opcionX()]] a la pantalla, que se manda [[habilitarVentana()]] y le avisa al gestor.", "extra": ["finCU()", "tomarX()"], "ex": ""}, {"t": "El gestor le pide un dato a la pantalla con [[solicitarX()]], y la pantalla se lo pasa con [[tomarX()]].", "extra": ["mostrarX()", "getX()"], "ex": ""}, {"t": "Para saber el estado actual, el objeto le manda [[*esEstadoActual()]] a sus CambioEstado.", "extra": ["getEstado()", "new()"], "ex": ""}, {"t": "Si un ciclo tiene varios mensajes va un fragmento [[loop]]; si tiene uno solo, alcanza con un [[*]].", "extra": ["opt", "alt"], "ex": ""}, {"t": "Al terminar, el gestor se manda [[finCU()]].", "extra": ["cerrarVentana()", "salir()"], "ex": ""}]}, {"id": "sec-memoria", "tipo": "memoria", "titulo": "Memotest de mensajes", "consigna": "Encontrá cada mensaje con lo que hace.", "pares": [["opcionX()", "El primer mensaje del actor"], ["habilitarVentana()", "La pantalla se muestra"], ["tomarX()", "El actor elige o ingresa algo"], ["*esEstadoActual()", "Buscar el CambioEstado actual"], ["llamarCUX()", "«include» de otro caso de uso"], ["finCU()", "Termina el caso de uso"]]}, {"id": "sec-vf", "tipo": "vf", "titulo": "Contrarreloj de secuencia", "consigna": "Verdadero o falso, rápido.", "items": [["El actor le puede mandar mensajes al gestor.", false, "Solo a la pantalla."], ["En la secuencia van objetos, no clases.", true, ""], ["Un fragmento opt representa un ciclo.", false, "opt: solo si se cumple. El ciclo es loop."], ["El * indica que el mensaje se repite sobre varios objetos.", true, ""], ["El nuevo CambioEstado lo crea el gestor.", false, "Lo crea el objeto que los contiene (Creador)."], ["Cada mensaje tiene que ser un método de la clase que lo recibe.", true, ""], ["En la vista estática de la realización van la pantalla y el gestor.", true, ""], ["Para llamar a otro caso de uso se dibuja su secuencia adentro.", false, "Se manda llamarCUX() con una nota «include»."], ["El fragmento alt elige entre varios caminos con condiciones.", true, ""], ["Si un objeto le manda mensajes a otro, sus clases tienen que estar relacionadas.", true, "Asociación navegable o dependencia."], ["El gestor compara él mismo los nombres de los estados de cada objeto.", false, "Le pregunta al objeto (Experto)."]]}]}, {"id": "grasp", "titulo": "GRASP y responsabilidades", "color": "rosa", "ico": "grasp", "corto": "Controlador, Experto, Creador, Bajo acoplamiento y Alta cohesión; responsabilidades de hacer y de conocer.", "tarjetas": [{"id": "grasp", "nombre": "Patrones GRASP", "que": "Patrones para <b>asignar responsabilidades</b>: deciden en qué clase va cada método, con criterios de calidad.", "para": "Repartir bien el comportamiento al armar la realización, sobre todo al dibujar la secuencia.", "ej": "La cátedra usa cinco: Controlador, Experto, Creador, Bajo acoplamiento y Alta cohesión.", "truco": "", "ojo": "Se aplican al «Analizar un caso de uso» (y al analizar una clase).", "ico": ""}, {"id": "responsabilidad", "nombre": "Responsabilidad", "que": "Una obligación de un objeto. Hay dos tipos: de <b>hacer</b> y de <b>conocer</b>.", "para": "", "ej": "«Una Venta crea sus DetalleVenta» (hacer); «una Venta conoce su total» (conocer).", "truco": "", "ojo": "No es lo mismo que un método: los métodos se implementan para cumplir responsabilidades.", "ico": ""}, {"id": "hacer", "nombre": "Responsabilidades de hacer", "que": "1) Hacer algo él mismo (crear un objeto, hacer un cálculo). 2) Iniciar una acción en otros objetos. 3) Controlar y coordinar actividades de otros objetos.", "para": "", "ej": "El Préstamo crea su PlanDePago; el gestor le pide a la Película que verifique su nombre; el gestor coordina el caso de uso.", "truco": "", "ojo": "", "ico": ""}, {"id": "conocer", "nombre": "Responsabilidades de conocer", "que": "1) Sus datos privados. 2) Los objetos relacionados. 3) Lo que puede derivar o calcular.", "para": "", "ej": "getNombre(); conocer a su Cliente; calcularEdad() a partir de fechaNacimiento.", "truco": "", "ojo": "Lo que se puede calcular no se guarda como atributo: va un método.", "ico": ""}, {"id": "controlador", "nombre": "Controlador", "que": "<b>Problema:</b> ¿quién atiende un evento del sistema? <b>Solución:</b> una clase que no es de interfaz y representa al sistema (de fachada) o al caso de uso (de caso de uso).", "para": "Que la lógica del negocio quede fuera de la interfaz: se puede cambiar la pantalla sin tocar el negocio.", "ej": "En la cátedra, el GestorX de cada caso de uso (una fabricación pura).", "truco": "Atiende el evento del sistema.", "ojo": "Si la pantalla busca, calcula o decide, se rompe Controlador (y alta cohesión).", "ico": "ctl"}, {"id": "experto", "nombre": "Experto en información", "que": "<b>Problema:</b> ¿cuál es el principio fundamental para asignar responsabilidades? <b>Solución:</b> dársela a la clase que tiene la información necesaria.", "para": "Mantener el encapsulamiento y el bajo acoplamiento: cada objeto hace lo que puede con lo que sabe.", "ej": "El gestor le pregunta a cada Película esTuNombre(n), en vez de pedirle todos los nombres y comparar él.", "truco": "Lo hace quien conoce: el método va cerca de los atributos.", "ojo": "Puede haber expertos parciales que colaboran.", "ico": ""}, {"id": "creador", "nombre": "Creador", "que": "<b>Problema:</b> ¿quién crea las instancias de A? <b>Solución:</b> B, si B contiene o agrega a A, registra a A, usa estrechamente a A o tiene los datos para inicializarlo.", "para": "", "ej": "Pedido crea sus DetallePedido; Préstamo crea su PlanDePago, y PlanDePago crea sus DetallePlanPago.", "truco": "Quien contiene, crea.", "ojo": "Es una especialización de Experto (el experto en la creación). Si lo crea el gestor, se acopla de más.", "ico": ""}, {"id": "bajo", "nombre": "Bajo acoplamiento", "que": "Asignar las responsabilidades para que cada clase dependa de pocas otras.", "para": "Que un cambio no se propague y se pueda reutilizar más.", "ej": "El gestor obtiene el Préstamo y le pide el plan; no crea él los DetallePlanPago que no conoce directamente.", "truco": "", "ojo": "Es un patrón para evaluar: se mira junto con los otros. Experto y Creador suelen llevar a bajo acoplamiento.", "ico": ""}, {"id": "alta", "nombre": "Alta cohesión", "que": "Que las responsabilidades de una clase estén muy relacionadas y enfocadas.", "para": "Clases fáciles de entender, mantener y reutilizar.", "ej": "Una pantalla que solo muestra y toma datos; un gestor que coordina un solo caso de uso.", "truco": "Pocas cosas, muy relacionadas.", "ojo": "Con el bajo acoplamiento son el yin y el yang: se buscan juntos.", "ico": ""}, {"id": "capas", "nombre": "Las capas y las clases de análisis", "que": "Presentación (interfaz), lógica del negocio (control y entidad) y datos.", "para": "Entender por qué el controlador separa la pantalla del negocio.", "ej": "En el análisis se trabaja con las dos primeras capas.", "truco": "", "ojo": "", "ico": ""}], "juegos": [{"id": "grasp-caso", "tipo": "caso", "titulo": "¿Qué patrón aplica?", "consigna": "Leé la situación y elegí.", "items": [{"s": "La pantalla recibe el clic en «Registrar pago».", "q": "¿Quién atiende ese evento del sistema?", "op": ["El GestorRegistrarPago (Controlador)", "La pantalla misma", "El Préstamo", "La Cuota"], "r": 0, "ex": ""}, {"s": "Hay que saber si existe una película con cierto nombre. El gestor les pide el nombre a todas y compara él.", "q": "¿Qué patrón no se está aplicando?", "op": ["Experto", "Creador", "Controlador", "Polimorfismo"], "r": 0, "ex": "Debería preguntarle a cada película esTuNombre(): lo hace quien conoce."}, {"s": "En un sistema de ventas online hay que crear los DetallePedido.", "q": "¿Quién debería crearlos?", "op": ["El Pedido, porque los contiene", "El Producto", "El gestor del caso de uso", "El Cliente"], "r": 0, "ex": "Pedido ◆— DetallePedido. Pregunta del recuperatorio."}, {"s": "Generar plan de pago: Préstamo → PlanDePago → DetallePlanPago.", "q": "Marcá lo que es correcto.", "op": ["PlanDePago crea sus DetallePlanPago", "El Préstamo crea el PlanDePago", "El gestor obtiene el Préstamo para el que se genera el plan", "El gestor crea el PlanDePago y los detalles", "El Préstamo crea el plan y los detalles"], "r": [0, 1, 2], "ex": "Creador (quien contiene, crea), Bajo acoplamiento y Controlador. Pregunta 6 del parcial 2026."}, {"s": "La pantalla busca los préstamos del cliente y calcula el saldo ella misma.", "q": "¿Qué patrón se rompe primero?", "op": ["Controlador (y alta cohesión)", "Creador", "Experto", "Ninguno"], "r": 0, "ex": "La interfaz solo muestra y toma datos."}, {"s": "Una clase Gestor hace su caso de uso, manda mails, imprime reportes y calcula sueldos.", "q": "¿Qué patrón falla?", "op": ["Alta cohesión", "Creador", "Controlador", "Ninguno"], "r": 0, "ex": "Hace demasiadas cosas sin relación."}, {"s": "Hay que saber la edad de una Persona que tiene fechaNacimiento.", "q": "¿Qué hacés?", "op": ["Persona.calcularEdad(): conoce lo que puede derivar (Experto)", "Guardar la edad como atributo", "Que el gestor la calcule", "Que la pantalla la calcule"], "r": 0, "ex": ""}, {"s": "Para comparar dos diseños posibles, mirás de cuántas otras clases depende cada clase.", "q": "¿Qué patrón estás usando?", "op": ["Bajo acoplamiento", "Creador", "Controlador", "Alta cohesión"], "r": 0, "ex": ""}, {"s": "Para saber si un préstamo está activo, el Préstamo les pregunta a sus CambioEstado y el actual le pregunta a su Estado.", "q": "¿Qué patrón es?", "op": ["Experto", "Creador", "Controlador", "Fabricación pura"], "r": 0, "ex": "Cada objeto responde con lo que conoce."}]}, {"id": "grasp-clasif", "tipo": "clasificar", "titulo": "¿Hacer o conocer?", "consigna": "Mandá cada responsabilidad a su tipo.", "cajas": ["Hacer", "Conocer"], "items": [["Una Venta crea sus DetalleVenta", 0, "Hacer algo él mismo: crear un objeto."], ["El gestor coordina los pasos del caso de uso", 0, "Controlar y coordinar a otros."], ["El gestor le pide a la Película que verifique su nombre", 0, "Iniciar una acción en otro objeto."], ["Una Cuota cambia su propio estado", 0, "Hacer algo él mismo."], ["Un Cliente sabe su DNI", 1, "Sus datos privados."], ["Un Préstamo conoce a su Cliente", 1, "Los objetos relacionados."], ["Una Persona sabe su edad a partir de la fecha de nacimiento", 1, "Lo que puede derivar o calcular."], ["Un Pedido conoce sus detalles", 1, "Los objetos relacionados."]]}, {"id": "grasp-unir", "tipo": "unir", "titulo": "Cada patrón con su problema", "consigna": "Uní cada patrón con la pregunta que responde.", "pares": [["Controlador", "¿Quién atiende un evento del sistema?"], ["Experto", "¿Cuál es el principio fundamental para asignar responsabilidades?"], ["Creador", "¿Quién crea las instancias de una clase?"], ["Bajo acoplamiento", "¿Cómo lograr pocas dependencias y más reutilización?"], ["Alta cohesión", "¿Cómo mantener cada clase enfocada y manejable?"]]}, {"id": "grasp-memoria", "tipo": "memoria", "titulo": "Memotest GRASP", "consigna": "Encontrá cada patrón con su frase.", "pares": [["Experto", "Lo hace quien conoce"], ["Creador", "Quien contiene, crea"], ["Controlador", "Atiende el evento del sistema"], ["Bajo acoplamiento", "Depender de pocas clases"], ["Alta cohesión", "Pocas cosas, muy relacionadas"], ["Controlador de fachada", "Representa a todo el sistema"], ["Controlador de caso de uso", "Un GestorX por caso de uso"]]}, {"id": "grasp-mapa", "tipo": "mapa", "titulo": "Cómo se relacionan los GRASP", "consigna": "Completá el mapa con las fichas.", "ancho": 1000, "alto": 470, "nodos": [["co", "Controlador", 160, 50, false], ["ge", "GestorX «control»", 500, 50, true], ["fp", "Fabricación pura", 840, 50, true], ["pa", "La pantalla «boundary»", 160, 170, false], ["cr", "Creador", 160, 300, false], ["ex", "Experto", 500, 300, true], ["inf", "La información necesaria", 500, 420, false], ["ba", "Bajo acoplamiento", 840, 300, true], ["ac", "Alta cohesión", 840, 420, true]], "aristas": [["co", "ge", "lo cumple la clase"], ["ge", "fp", "es una"], ["co", "pa", "saca la lógica del negocio de"], ["cr", "ex", "es un caso especial de"], ["ex", "inf", "se la da a quien tiene"], ["ex", "ba", "favorece el"], ["ba", "ac", "se equilibra con"]], "extra": ["Polimorfismo", "Clase de entidad"], "ex": "Creador es un Experto especial; Experto favorece el bajo acoplamiento, que se equilibra con la alta cohesión; el Controlador lo cumple el Gestor, una fabricación pura."}, {"id": "grasp-quien", "tipo": "quien", "titulo": "¿Quién soy? Patrones", "consigna": "Adiviná con pocas pistas.", "items": [{"r": "Controlador", "g": "pat", "pistas": ["Soy un patrón GRASP.", "Atiendo los eventos del sistema que llegan desde la interfaz.", "Puedo ser de fachada o de caso de uso."], "ex": ""}, {"r": "Experto", "g": "pat", "pistas": ["Soy el GRASP más usado.", "Digo que el método va cerca de los atributos.", "Lo hace quien conoce."], "ex": ""}, {"r": "Creador", "g": "pat", "pistas": ["Soy un patrón GRASP.", "Decido quién invoca el new().", "Quien contiene, crea."], "ex": ""}, {"r": "Bajo acoplamiento", "g": "pat", "pistas": ["Soy un patrón para evaluar.", "Quiero que cada clase dependa de pocas otras.", "Si me cumplís, un cambio no se propaga."], "ex": ""}, {"r": "Alta cohesión", "g": "pat", "pistas": ["Soy un patrón para evaluar.", "Quiero clases enfocadas.", "Con el bajo acoplamiento somos el yin y el yang."], "ex": ""}, {"r": "Responsabilidad de conocer", "g": "resp", "pistas": ["Soy un tipo de responsabilidad.", "Incluyo los datos privados y los objetos relacionados.", "También lo que se puede derivar o calcular."], "ex": ""}, {"r": "Responsabilidad de hacer", "g": "resp", "pistas": ["Soy un tipo de responsabilidad.", "Incluyo crear objetos y hacer cálculos.", "También iniciar acciones en otros y coordinarlos."], "ex": ""}], "distr": [["Polimorfismo", "pat"], ["Indirección", "pat"], ["Fabricación pura", "pat"], ["Método", "resp"]]}, {"id": "grasp-vf", "tipo": "vf", "titulo": "Contrarreloj GRASP", "consigna": "Verdadero o falso, rápido.", "items": [["El patrón Creador es una especialización del Experto.", true, "Elige al experto en la creación."], ["Según Controlador, la pantalla atiende los eventos del sistema y decide qué hacer.", false, "Los atiende una clase que no es de interfaz: el gestor."], ["Bajo acoplamiento y alta cohesión se evalúan junto con los otros patrones.", true, ""], ["Una responsabilidad es lo mismo que un método.", false, "Los métodos se implementan para cumplir responsabilidades."], ["Saber lo que se puede calcular es una responsabilidad de conocer.", true, ""], ["El controlador de fachada representa a todo el sistema.", true, ""], ["Según Creador, conviene que el gestor cree todos los objetos.", false, "Se acopla de más: crea el que contiene."], ["Experto suele llevar a bajo acoplamiento.", true, ""], ["Alta cohesión significa que las clases están muy relacionadas entre sí.", false, "Habla de las responsabilidades de UNA clase. Entre clases, es acoplamiento."], ["Los GRASP se aplican sobre todo al analizar un caso de uso.", true, ""], ["Controlar y coordinar a otros objetos es una responsabilidad de hacer.", true, ""], ["El controlador de caso de uso es una fabricación pura.", true, "No viene del dominio."]]}, {"id": "grasp-escribir", "tipo": "escribir", "titulo": "Escribilo", "consigna": "Escribí el patrón.", "items": [{"d": "Dale la responsabilidad a la clase que tiene la información.", "r": "Experto", "alt": ["experto en informacion"], "ex": ""}, {"d": "Decide quién invoca el new() de otra clase.", "r": "Creador", "alt": [], "ex": ""}, {"d": "Decide quién atiende los eventos del sistema.", "r": "Controlador", "alt": [], "ex": ""}, {"d": "Busca que cada clase dependa de pocas otras.", "r": "Bajo acoplamiento", "alt": [], "ex": ""}, {"d": "Busca que las responsabilidades de una clase estén muy relacionadas.", "r": "Alta cohesión", "alt": [], "ex": ""}, {"d": "Clase que no viene del dominio y se inventa para mejorar la solución.", "r": "Fabricación pura", "alt": [], "ex": ""}]}]}]};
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
