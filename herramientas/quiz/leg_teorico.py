#!/usr/bin/env python3
"""Legislación: el teórico de cada parcial.

Arma:
- p1/teorico/resumen-capitulos-1-a-4.pdf       Las páginas 1 a 15 del resumen 2021 (normas, sistema jurídico, Constitución y persona).
- p2/teorico/resumen-capitulos-5-a-11.pdf      Las páginas 16 a 55 (hechos y actos, obligaciones, derechos reales, contratos,
                                               sociedades, propiedad intelectual, trabajo y actuación profesional).
- p1/teorico/lo-que-se-toma-en-el-1er-parcial.pdf   Lo que el resumen no trae y se toma siempre en el 1º parcial: soberanía,
                                               autonomía y autarquía, las fuentes según el Código Civil y Comercial, las reformas de
                                               la Constitución (y la de 1994 en detalle), la organización administrativa y, de
                                               personas, las categorías, el fin de la persona y la clasificación de la persona jurídica.
- p2/teorico/trabajo-riesgos-y-ejercicio-profesional.pdf   Las unidades 10 a 15 del programa, que en el resumen quedaron a medio
                                               escribir: contrato de trabajo, jornada, licencias, suspensión y extinción, riesgos del
                                               trabajo, ejercicio profesional y el ingeniero como perito.

El resumen 2021 se publica sin metadatos. Los dos complementos están escritos con la Constitución, el Código Civil y Comercial
(CCyC), la Ley de Contrato de Trabajo (LCT) y el apunte de la cátedra.

Desde la raíz: python3 herramientas/quiz/leg_teorico.py RUTA/Resumen-2021.pdf   (necesita Chromium y pymupdf)
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'legislacion')
sys.path.insert(0, AQUI)
import aco          # noqa: E402
import am1_final    # noqa: E402

CSS = am1_final.CSS + """
body { font-size: 9.8pt; }
h2 { margin-top: 14pt; }
h3 { color: #1e3a5f; font-size: 10.6pt; margin: 10pt 0 3pt; break-after: avoid; }
p { margin: 0 0 5pt; text-align: justify; }
ul, ol { margin: 0 0 6pt; padding-left: 15pt; } li { margin: 0 0 2.5pt; }
table.t { width: 100%; border-collapse: collapse; margin: 4pt 0 8pt; font-size: 8.9pt; }
table.t tr { break-inside: avoid; }
table.t th { background: #1e3a5f; color: #fff; text-align: left; padding: 3pt 6pt; font-weight: 700; }
table.t td { border: 1px solid #cbd5e1; padding: 3pt 6pt; vertical-align: top; }
table.t td:first-child { font-weight: 700; color: #0f172a; background: #f1f5f9; white-space: nowrap; }
table.t.libre td:first-child { white-space: normal; }
.clave { background: #ccfbf1; border-left: 3pt solid #0f766e; border-radius: 0 6pt 6pt 0; padding: 6pt 10pt; margin: 5pt 0 8pt; break-inside: avoid; }
.clave b.t { color: #115e59; }
.art { color: #64748b; font-size: 8.4pt; }
.esq { display: grid; grid-template-columns: 1fr 1fr; gap: 8pt; margin: 4pt 0 8pt; }
.esq > div { break-inside: avoid; }
.esq > div { border: 1px solid #cbd5e1; border-radius: 6pt; padding: 6pt 9pt; }
.esq > div > b { display: block; color: #1e3a5f; margin-bottom: 2pt; }
"""


def art(t): return f' <span class="art">({t})</span>'


def tabla(cab, filas, libre=False):
    h = f'<table class="t{" libre" if libre else ""}"><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>'
    return h + '</table>'


def clave(t): return f'<div class="clave"><b class="t">Para el parcial: </b>{t}</div>'


def cabecera(cual, titulo, bajada, chips):
    return (f'<div class="cab"><small>Legislación · {cual}</small><h1>{titulo}</h1><p>{bajada}</p>'
            + ''.join(f'<span class="chip">{c}</span>' for c in chips) + '</div>')


# ═════════════════════════ 1º parcial ═════════════════════════
def p1_html():
    h = cabecera('1º parcial', 'Lo que se toma en el 1º parcial',
                 'Las preguntas de los parciales de 2023 y 2024, explicadas con la Constitución Nacional (CN) y el Código Civil y Comercial (CCyC). '
                 'Completa el resumen: acá está lo que ese resumen no trae.',
                 ['Soberanía, autonomía y autarquía', 'Fuentes del derecho', 'Reformas de la CN', 'Organización administrativa', 'Personas'])
    h += ('<div class="intro"><b class="t">Cómo usarlo</b><p>En 2023 el 1º parcial tomó soberanía, autonomía y autarquía, las fuentes del derecho y personas; '
          'en 2024, como solo se dio la Unidad 1, tomó las reformas de la Constitución, soberanía, autonomía y autarquía, las fuentes y la organización administrativa. '
          'Cada tema termina con lo que hay que poner sí o sí en el examen.</p></div>')

    # 1 ─ soberanía, autonomía y autarquía
    h += '<h2>1 · Soberanía, autonomía y autarquía</h2>'
    h += ('<h3>Soberanía</h3><p>Es el <b>poder supremo e independiente</b> del Estado: decide en última instancia dentro de su territorio (soberanía interior) y no depende '
          'de ningún otro Estado (soberanía exterior). Se manifiesta en el poder constituyente originario: darse su propia Constitución sin que nadie le marque límites. '
          'En la Argentina la tiene <b>solo el Estado nacional</b>, y su titular es el pueblo' + art('CN, art. 33: «soberanía del pueblo»') + '.</p>'
          '<h3>Autonomía</h3><p>Es la facultad de una entidad política de <b>darse sus propias normas</b> (su constitución o carta orgánica y sus leyes), '
          '<b>elegir sus autoridades</b> y gobernarse, pero <b>dentro del marco de la Constitución Nacional</b>, que está por encima. Es un poder derivado y limitado. '
          'La tienen:</p><ul>'
          '<li><b>Las provincias</b>: dictan su constitución respetando el sistema representativo republicano y asegurando la justicia, el régimen municipal y la educación '
          'primaria' + art('art. 5') + '; conservan todo el poder no delegado a la Nación' + art('art. 121') + ' y eligen a sus autoridades sin intervención del gobierno federal' + art('art. 122') + '.</li>'
          '<li><b>La Ciudad Autónoma de Buenos Aires</b>: gobierno autónomo con facultades propias de legislación y jurisdicción, y jefe de gobierno elegido por el pueblo' + art('art. 129') + '.</li>'
          '<li><b>Los municipios</b>: cada provincia asegura la autonomía municipal y regla su alcance en el orden institucional, político, administrativo, económico y financiero' + art('art. 123') + '.</li></ul>'
          '<h3>Autarquía</h3><p>Es la facultad de un ente de <b>administrarse a sí mismo</b>, con personalidad jurídica y patrimonio propios, pero <b>según normas que le dicta otro</b> '
          '(la ley que lo crea), para cumplir un fin público determinado. No se da sus leyes ni es un poder político: es una capacidad solo administrativa, bajo el '
          'control del Estado. Son las <b>entidades autárquicas</b>: el Banco de la Nación Argentina, el Banco Central, el INTA, el INTI, la ANSES, las universidades '
          'nacionales (que además tienen autonomía académica' + art('art. 75 inc. 19') + ').</p>')
    h += tabla(['', 'Soberanía', 'Autonomía', 'Autarquía'], [
        ('Quién la tiene', 'El Estado nacional (su titular es el pueblo)', 'Las provincias, la CABA y los municipios', 'Las entidades autárquicas'),
        ('¿Se da sus normas?', 'Sí, su Constitución, sin límite de otro poder', 'Sí, su constitución y sus leyes, pero dentro de la CN', 'No: se rige por la ley que la crea'),
        ('¿Elige a sus autoridades?', 'Sí', 'Sí, sin intervención federal', 'No: en general las designa el Poder Ejecutivo'),
        ('¿Se administra?', 'Sí', 'Sí', 'Sí: es lo único que tiene, y bajo control'),
        ('Naturaleza', 'Política, suprema e independiente', 'Política, derivada y limitada', 'Administrativa'),
    ])
    h += clave('definir cada una con su titular y un ejemplo, y diferenciarlas: van de mayor a menor. La soberanía no depende de nadie; la autonomía se da sus '
               'normas, pero dentro de la Constitución; la autarquía solo se administra, con normas que le dan otros.')

    # 2 ─ fuentes
    h += '<h2>2 · Fuentes del derecho</h2>'
    h += ('<p>Las fuentes son <b>de dónde nace el derecho</b> y, en la práctica, los lugares a los que hay que ir a buscarlo para resolver un caso. Se dividen en '
          '<b>materiales</b> (los hechos sociales, económicos, políticos y los valores que dan contenido a las normas) y <b>formales</b> (las formas en que el derecho se manifiesta y obliga). '
          'El CCyC dice que los casos se resuelven según las leyes aplicables, conforme con la Constitución y los tratados de derechos humanos, teniendo en cuenta la finalidad de la norma, '
          'y que los usos y costumbres obligan cuando la ley o las partes se refieren a ellos o en situaciones no regladas, si no son contrarios a derecho' + art('CCyC, art. 1') + '.</p>')
    h += tabla(['Fuente', 'Qué es', '¿Obliga?'], [
        ('Ley', 'Toda norma general y obligatoria dictada por la autoridad competente (sentido material: Constitución, tratados, leyes, decretos, ordenanzas). En sentido formal, '
                'la que sanciona el Congreso con el procedimiento de la CN. Es escrita y general; rige desde el octavo día de su publicación oficial o desde el día que diga' + art('CCyC, art. 5') +
                ' y no es retroactiva, salvo que la ley diga otra cosa, y nunca contra derechos amparados por la Constitución' + art('art. 7') + '.', 'Sí: es la fuente principal'),
        ('Costumbre', 'Repetición constante, uniforme y general de una conducta (elemento objetivo) con la convicción de que es obligatoria (elemento subjetivo). '
                      'Puede ser según la ley (la ley remite a ella), fuera de la ley (llena un vacío) o contra la ley (no se admite).', 'Sí, cuando la ley o las partes remiten a ella o no hay ley'),
        ('Jurisprudencia', 'El conjunto de sentencias coincidentes de los tribunales sobre un mismo tema. Unifica la interpretación de la ley.',
                           'En general no; los fallos plenarios obligan a los jueces del mismo fuero, y los de la Corte Suprema se siguen'),
        ('Doctrina', 'La opinión de los juristas en libros, tratados y artículos. Orienta a legisladores y jueces.', 'No'),
        ('Principios generales y valores jurídicos', 'Ideas que fundamentan todo el ordenamiento (buena fe, no dañar a otro, justicia). El juez los usa para interpretar' + art('CCyC, art. 2') + '.', 'Sirven para interpretar e integrar'),
        ('Contrato (negocio jurídico)', 'El acuerdo de las partes crea normas para ellas: el contrato válido es obligatorio para quienes lo celebran' + art('CCyC, art. 959') + '.', 'Sí, entre las partes'),
    ], libre=True)
    h += ('<p><b>Orden de las normas</b>' + art('CN, art. 31 y 75 inc. 22') + ': Constitución y tratados de derechos humanos con jerarquía constitucional → los demás tratados '
          '(superiores a las leyes) → leyes del Congreso → decretos del Poder Ejecutivo → constituciones y leyes provinciales → ordenanzas municipales → sentencias y contratos.</p>')
    h += clave('enunciar las formales (ley, costumbre, jurisprudencia y doctrina) y explicar cada una en dos líneas, con su elemento clave: la ley es general y obligatoria; '
               'la costumbre tiene repetición y convicción de obligatoriedad; la jurisprudencia son fallos coincidentes; la doctrina es la opinión de los juristas.')

    # 3 ─ reformas
    h += '<h2>3 · Las reformas de la Constitución</h2>'
    h += ('<p>La Constitución se sancionó el <b>1 de mayo de 1853</b> en Santa Fe, sin Buenos Aires. Es <b>rígida</b>: para reformarla, el Congreso declara la necesidad de la reforma '
          'con el voto de dos terceras partes de sus miembros y la reforma la hace una <b>Convención</b> elegida para eso' + art('art. 30') + '.</p>')
    h += tabla(['Año', 'Qué cambió'], [
        ('1860', 'Se incorpora Buenos Aires (Pacto de San José de Flores, 1859). Se quita la revisión de las constituciones provinciales por el Congreso, se agregan los derechos implícitos '
                 '(art. 33) y los nombres oficiales del país (art. 35).'),
        ('1866', 'Derechos de exportación: la Nación los puede cobrar sin el plazo que vencía en 1866.'),
        ('1898', 'Cambia la base para elegir diputados (de uno cada 20.000 habitantes a uno cada 33.000, que el Congreso puede subir después de cada censo) y los ministerios pasan de 5 a 8.'),
        ('1949', 'Reforma del gobierno de Perón: derechos del trabajador, de la familia, de la ancianidad y de la educación, función social de la propiedad, elección directa y reelección '
                 'indefinida del presidente. Un gobierno de facto la derogó en 1956 con una proclama.'),
        ('1957', 'Convalida la vuelta al texto de 1853 con las reformas de 1860, 1866 y 1898, y agrega el <b>art. 14 bis</b> (derechos del trabajador, gremiales y de la seguridad social).'),
        ('1972', 'Enmienda de un gobierno de facto: mandatos de 4 años, elección directa con doble vuelta y tercer senador. Rigió para las elecciones de 1973 y caducó en 1981.'),
        ('1994', 'La más amplia: ver abajo.'),
    ])
    h += ('<p>Las reformas que se consideran válidas son las de <b>1860, 1866, 1898, 1957 y 1994</b>: la de 1949 fue derogada y la de 1972 la dictó un gobierno de facto, sin Congreso ni Convención.</p>')
    h += '<h3>La reforma de 1994</h3><p>Salió del acuerdo entre los dos partidos mayoritarios (Pacto de Olivos) y se hizo en Santa Fe y Paraná.</p>'
    h += ('<div class="esq">'
          '<div><b>Nuevos derechos y garantías (arts. 36 a 43)</b><ul>'
          '<li>Defensa del orden constitucional y la democracia (36).</li><li>Derechos políticos: sufragio universal, igual, secreto y obligatorio; igualdad entre varones y mujeres para los cargos (37).</li>'
          '<li>Partidos políticos (38).</li><li>Iniciativa popular (39) y consulta popular (40).</li><li>Ambiente sano (41).</li>'
          '<li>Consumidores y usuarios (42).</li><li>Amparo, hábeas data y hábeas corpus (43).</li></ul></div>'
          '<div><b>Tratados</b><ul><li>Jerarquía constitucional de los tratados de derechos humanos (75 inc. 22).</li><li>Tratados de integración con organizaciones supraestatales (75 inc. 24).</li></ul>'
          '<b style="margin-top:5pt">Federalismo</b><ul><li>Autonomía de la Ciudad de Buenos Aires (129).</li><li>Autonomía municipal (123).</li>'
          '<li>Regiones y dominio originario de los recursos naturales por las provincias (124).</li><li>Coparticipación federal de impuestos (75 inc. 2).</li>'
          '<li>Derechos de los pueblos indígenas (75 inc. 17).</li></ul></div>'
          '<div><b>Poder Ejecutivo</b><ul><li>Mandato de 4 años con una sola reelección inmediata (90).</li><li>Elección directa con doble vuelta (94 a 98).</li>'
          '<li>Se quita el requisito de ser católico.</li><li>Jefe de Gabinete de Ministros, responsable ante el Congreso (100 y 101).</li>'
          '<li>Decretos de necesidad y urgencia, delegación legislativa y promulgación parcial, con límites (99 inc. 3, 76 y 80).</li></ul></div>'
          '<div><b>Congreso, Justicia y control</b><ul><li>Tres senadores por provincia y por la CABA, elegidos en forma directa (dos por la mayoría y uno por la minoría), con mandato de 6 años (54 y 56).</li>'
          '<li>Consejo de la Magistratura y Jurado de Enjuiciamiento (114 y 115).</li><li>Ministerio Público independiente (120).</li>'
          '<li>Auditoría General de la Nación (85) y Defensor del Pueblo (86).</li></ul></div></div>')
    h += clave('nombrar las reformas con su año y una línea de qué cambió; de 1994, los nuevos derechos (36 a 43), la jerarquía de los tratados, el mandato de 4 años con '
               'una reelección, el jefe de gabinete, el tercer senador, el Consejo de la Magistratura y la autonomía de la CABA.')

    # 4 ─ organización administrativa
    h += '<h2>4 · Organización administrativa</h2>'
    h += ('<p>Es el conjunto de normas que regulan la competencia, las relaciones jerárquicas, la situación jurídica, las formas de actuación y el control de los órganos y entes '
          'que ejercen la función administrativa. La CN adopta la forma <b>representativa, republicana y federal</b>' + art('art. 1') + ': el poder se reparte en sentido '
          '<b>vertical</b> (Nación, provincias, CABA y municipios) y <b>horizontal</b> (Legislativo, Ejecutivo y Judicial). Para cumplir sus funciones, el Estado se organiza de tres formas:</p>')
    h += tabla(['', 'Centralizada', 'Descentralizada', 'Desconcentrada'], [
        ('Qué es', 'Las competencias están en los órganos centrales; los inferiores dependen de ellos', 'La ley da competencias, en forma regular y permanente, a un ente con personalidad jurídica propia',
                   'La ley da competencias, en forma regular y permanente, a órganos inferiores dentro de la misma organización'),
        ('¿Personalidad jurídica propia?', 'No', 'Sí, y patrimonio propio', 'No'),
        ('Relación con el poder central', 'Jerarquía: órdenes e instrucciones del superior', 'Control (tutela): actúa en nombre propio', 'Jerarquía: sigue subordinado'),
        ('Cómo se crea', 'Es la estructura del Poder Ejecutivo', 'Por ley', 'Por ley o reglamento que reparte competencias'),
        ('Ejemplo', 'Un ministerio', 'Una entidad autárquica: Banco de la Nación, ANSES, una universidad nacional', 'Las delegaciones o agencias regionales de un organismo'),
    ])
    h += clave('las tres con su diferencia central: la descentralizada crea una persona jurídica nueva y controlada; la desconcentrada solo pasa competencias a un órgano '
               'de abajo, que sigue siendo parte de la misma persona y subordinado; en la centralizada todo depende del órgano central.')

    # 5 ─ personas
    h += '<h2>5 · Personas</h2>'
    h += ('<p>Persona es todo ente al que el derecho reconoce aptitud para ser titular de derechos y deberes. Hay dos clases: la <b>persona humana</b> y la <b>persona jurídica</b>. '
          'La existencia de la persona humana comienza con la concepción' + art('CCyC, art. 19') + ' y toda persona humana tiene capacidad de derecho' + art('art. 22') + '.</p>'
          '<h3>Categorías de la persona humana</h3><ul>'
          '<li><b>Persona por nacer</b>: desde la concepción. Los derechos que adquiere quedan irrevocablemente adquiridos si nace con vida; si no nace con vida, se considera que nunca existió' + art('art. 21') + '.</li>'
          '<li><b>Persona nacida menor de edad</b> (hasta los 18 años' + art('art. 25') + '): <b>menor</b>, si no cumplió 13 años, y <b>adolescente</b>, de 13 a 18. A partir de los 16 años '
          'se la considera adulta para las decisiones sobre el cuidado de su propio cuerpo' + art('art. 26') + '.</li>'
          '<li><b>Persona mayor de edad</b>: desde los 18 años, con plena capacidad de ejercicio. Por excepción, un juez puede restringir la capacidad de una persona mayor de 13 años con '
          'una adicción o una alteración mental permanente o prolongada' + art('art. 32') + ' o inhabilitar a un pródigo' + art('art. 48') + '.</li></ul>'
          '<h3>Fin de la persona humana</h3><ul>'
          '<li><b>Muerte</b>: la existencia de la persona humana termina por su muerte' + art('art. 93') + '. Se comprueba según los estándares médicos aceptados' + art('art. 94') + ' y se prueba con la partida de defunción.</li>'
          '<li><b>Sin cadáver</b>: si la desaparición fue en circunstancias en que la muerte es cierta, el juez puede tenerla por comprobada' + art('art. 98') + '.</li>'
          '<li><b>Conmoriencia</b>: si no se puede saber quién murió primero, se presume que murieron al mismo tiempo' + art('art. 95') + '.</li>'
          '<li><b>Presunción de fallecimiento</b>' + art('arts. 85 a 90') + ': caso ordinario, 3 años de ausencia sin noticias; casos extraordinarios, 2 años desde un incendio, terremoto, acción de guerra '
          'u otro suceso que pudo causar la muerte, o 6 meses desde que se perdió el buque o la aeronave en que viajaba. El juez fija el día presuntivo del fallecimiento.</li></ul>')
    h += '<h3>Persona jurídica: clasificación</h3>'
    h += ('<p>Son personas jurídicas los entes a los que el ordenamiento les confiere aptitud para adquirir derechos y contraer obligaciones para cumplir su objeto' + art('art. 141') + '. '
          'Tienen una personalidad distinta de la de sus miembros. Son públicas o privadas' + art('art. 145') + ':</p>')
    h += ('<div class="esq"><div><b>Públicas' + art('art. 146') + '</b><ul><li>El Estado nacional, las provincias, la CABA, los municipios, las entidades autárquicas y las demás organizaciones '
          'a las que la ley les dé ese carácter.</li><li>Los Estados extranjeros y las organizaciones internacionales.</li><li>La Iglesia Católica.</li></ul></div>'
          '<div><b>Privadas' + art('art. 148') + '</b><ul><li>Las sociedades.</li><li>Las asociaciones civiles y las simples asociaciones.</li><li>Las fundaciones.</li>'
          '<li>Las iglesias, confesiones y entidades religiosas.</li><li>Las mutuales y las cooperativas.</li><li>El consorcio de propiedad horizontal.</li><li>Las demás que establezca la ley.</li></ul></div></div>')
    h += clave('de la persona humana, las categorías (por nacer; menor, adolescente y mayor) y las formas de terminar (muerte comprobada, conmoriencia y presunción de fallecimiento con sus plazos); '
               'de la persona jurídica, el esquema públicas y privadas con sus ejemplos.')
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>'


# ═════════════════════════ 2º parcial ═════════════════════════
def p2_html():
    h = cabecera('2º parcial y final', 'Trabajo, riesgos del trabajo y ejercicio profesional',
                 'Las unidades 10 a 15 del programa, que en el resumen quedaron a medio escribir: contrato de trabajo, jornada y licencias, suspensión y extinción, '
                 'accidentes y ART, el ejercicio de la profesión y el ingeniero como perito.',
                 ['Ley de Contrato de Trabajo (20.744)', 'Jornada (11.544)', 'Riesgos del trabajo (24.557)', 'Perito'])
    h += ('<div class="intro"><b class="t">Cómo usarlo</b><p>Va después del resumen de los capítulos 5 a 11. Los números de artículo son de la Ley de Contrato de Trabajo (LCT), salvo que diga otra ley. '
          'Las cifras de días y meses son las que más se preguntan.</p></div>')

    h += '<h2>1 · Derecho del trabajo y contrato de trabajo</h2>'
    h += ('<p>El derecho del trabajo regula el trabajo <b>en relación de dependencia</b>: el que se hace por cuenta y bajo la dirección de otro, a cambio de una remuneración '
          '(el trabajo autónomo, por cuenta y riesgo propio, se rige por los contratos de obra y de servicios del CCyC). Se divide en derecho individual (el contrato) y colectivo '
          '(sindicatos, convenios colectivos y huelga). La base constitucional es el <b>art. 14 bis</b>.</p>'
          '<p><b>Contrato de trabajo</b>' + art('art. 21') + ': una persona humana se obliga a realizar actos, ejecutar obras o prestar servicios a favor de otra y bajo su dependencia, '
          'por un tiempo determinado o indeterminado, a cambio de una remuneración. La <b>relación de trabajo</b> es la prestación efectiva' + art('art. 22') + ', y el hecho de prestar '
          'servicios hace presumir que hay un contrato de trabajo' + art('art. 23') + '. La dependencia es <b>técnica</b> (se siguen las directivas del empleador), <b>económica</b> '
          '(se trabaja por un salario y el riesgo es del empleador) y <b>jurídica</b> (el empleador organiza, dirige y puede sancionar).</p>'
          '<p><b>Sujetos</b>: el trabajador es siempre una persona humana' + art('art. 25') + '; el empleador puede ser persona humana o jurídica' + art('art. 26') + '. '
          'Desde los 16 años se puede trabajar con autorización de los padres y desde los 18, con plena capacidad' + art('art. 32') + '. El contrato puede ser verbal: no exige forma escrita, salvo algunas modalidades.</p>')
    h += '<h3>Principios</h3>'
    h += tabla(['Principio', 'Qué dice'], [
        ('Protectorio', 'El trabajador es la parte débil: ante la duda sobre la interpretación o la prueba, se resuelve a su favor (in dubio pro operario) y se aplica la norma más favorable' + art('art. 9') + '; '
                        'además, se respeta la condición más beneficiosa que ya tenía.'),
        ('Irrenunciabilidad', 'Es nulo todo acuerdo que reduzca los derechos de la ley, los estatutos o los convenios colectivos' + art('art. 12') + '.'),
        ('Continuidad', 'Ante la duda, el contrato se considera por tiempo indeterminado' + art('art. 10 y 90') + '.'),
        ('Primacía de la realidad', 'Vale lo que pasa en los hechos, no lo que dicen los papeles: un contrato simulado o en fraude a la ley es nulo' + art('art. 14') + '.'),
        ('Buena fe', 'Las dos partes deben obrar de buena fe al celebrar, ejecutar o extinguir el contrato' + art('art. 63') + '.'),
        ('No discriminación', 'Prohibida toda discriminación por sexo, raza, nacionalidad, religión, política, gremio o edad' + art('art. 17') + '.'),
        ('Gratuidad', 'El trabajador no paga los procedimientos administrativos ni judiciales' + art('art. 20') + '.'),
        ('Razonabilidad', 'Los cambios que dispone el empleador (ius variandi) no pueden alterar lo esencial del contrato ni dañar al trabajador' + art('art. 66') + '.'),
    ], libre=True)
    h += '<h3>Modalidades de contratación</h3>'
    h += tabla(['Modalidad', 'Qué es'], [
        ('Por tiempo indeterminado', 'La regla: dura hasta que el trabajador se jubile, salvo las causas de extinción' + art('art. 90') + '. Empieza con un período de prueba, en el que cualquiera de las partes '
                                     'puede terminarlo sin indemnización (con preaviso de 15 días)' + art('art. 92 bis') + '; la Ley 27.742 de 2024 lo llevó de 3 a 6 meses.'),
        ('Plazo fijo', 'Por escrito y con plazo, hasta 5 años, cuando lo justifica la tarea' + art('art. 93') + '.'),
        ('De temporada', 'Por tiempo indeterminado pero discontinuo: se repite cada año en la misma época (una cosecha, la temporada de verano)' + art('art. 96') + '.'),
        ('Eventual', 'Para un resultado concreto o una necesidad extraordinaria y transitoria (reemplazar a quien está de licencia)' + art('art. 99') + '.'),
        ('A tiempo parcial', 'La jornada es menor a las dos terceras partes de la habitual' + art('art. 92 ter') + '.'),
        ('De grupo o equipo', 'El empleador contrata a un grupo que trabaja en conjunto' + art('art. 101') + '.'),
        ('Teletrabajo', 'La tarea se hace total o parcialmente en el domicilio del trabajador con tecnologías de la información' + art('Ley 27.555') + '.'),
    ], libre=True)
    h += ('<p>La <b>pasantía</b> no es un contrato de trabajo: es una práctica educativa' + art('Ley 26.427') + '.</p>')
    h += ('<h3>Derechos y deberes</h3><div class="esq"><div><b>Del empleador</b><ul><li>Organizar y dirigir el trabajo' + art('arts. 64 y 65') + '.</li>'
          '<li>Cambiar formas y modalidades, si es razonable (ius variandi)' + art('art. 66') + '.</li><li>Aplicar sanciones disciplinarias proporcionadas' + art('art. 67') + '.</li>'
          '<li>Pagar la remuneración' + art('art. 74') + ', cuidar la seguridad del trabajador' + art('art. 75') + ', darle ocupación efectiva' + art('art. 78') + ', no discriminar' + art('art. 81') + ' y registrar la relación y hacer los aportes.</li></ul></div>'
          '<div><b>Del trabajador</b><ul><li>Recibir la remuneración, vacaciones, licencias y descansos.</li><li>Agremiarse y participar en la actividad sindical.</li>'
          '<li>Prestar el servicio con diligencia y asistencia regular' + art('art. 84') + '.</li><li>Ser fiel: guardar los secretos de la empresa' + art('art. 85') + ' y no competir con el empleador' + art('art. 88') + '.</li>'
          '<li>Cumplir las órdenes sobre el modo de hacer el trabajo' + art('art. 86') + '.</li></ul></div></div>')
    h += ('<p><b>Remuneración</b>: es lo que el trabajador recibe a cambio del trabajo' + art('art. 103') + ' y no puede ser menor que el salario mínimo, vital y móvil' + art('art. 116') + '. '
          'El <b>sueldo anual complementario</b> (aguinaldo) es el 50 % de la mayor remuneración mensual de cada semestre y se paga en junio y en diciembre' + art('art. 121 y Ley 23.041') + '.</p>')

    h += '<h2>2 · Jornada, descansos y licencias</h2>'
    h += tabla(['Tema', 'Qué dice la ley'], [
        ('Jornada', '8 horas diarias o 48 semanales' + art('Ley 11.544') + '. Nocturna (de 21 a 6 h): 7 horas. Insalubre: 6 horas diarias o 36 semanales.'),
        ('Horas extra', 'Se pagan con un recargo del 50 % en días comunes y del 100 % los sábados después de las 13 h, domingos y feriados' + art('art. 201') + '.'),
        ('Descansos', '12 horas entre una jornada y la siguiente' + art('art. 197') + '; descanso semanal desde el sábado a las 13 h hasta el domingo a las 24 h' + art('art. 204') + '.'),
        ('Vacaciones', '14 días corridos con hasta 5 años de antigüedad; 21 días de 5 a 10 años; 28 días de 10 a 20 años; 35 días con más de 20' + art('art. 150') + '. '
                       'Se dan entre el 1 de octubre y el 30 de abril, avisadas con 45 días' + art('art. 154') + '.'),
        ('Licencias especiales', 'Nacimiento de hijo: 2 días corridos. Matrimonio: 10 días corridos. Fallecimiento de cónyuge o conviviente, hijo o padres: 3 días; de un hermano: 1 día. '
                                 'Examen de la secundaria o la universidad: 2 días corridos por examen, hasta 10 por año' + art('art. 158') + '.'),
        ('Maternidad', '90 días: 45 antes y 45 después del parto (se puede achicar el período anterior a 30 días y pasar el resto al posterior)' + art('art. 177') + '.'),
        ('Enfermedad inculpable', 'Se cobra el sueldo hasta 3 meses por año si la antigüedad es menor de 5 años y hasta 6 meses si es mayor; el doble si el trabajador tiene cargas de familia' + art('art. 208') + '.'),
    ], libre=True)

    h += '<h2>3 · Suspensión y extinción del contrato</h2>'
    h += ('<p>La <b>suspensión</b> interrumpe por un tiempo la prestación del trabajo sin terminar el contrato. Para que sea válida necesita <b>justa causa, plazo fijo y notificación por escrito</b>' + art('art. 218') + '.</p>')
    h += tabla(['Causa', 'Límite'], [
        ('Disciplinaria, o por falta o disminución de trabajo no imputable al empleador', 'Hasta 30 días en un año' + art('arts. 219 y 220') + '.'),
        ('Fuerza mayor debidamente comprobada', 'Hasta 75 días en un año' + art('art. 221') + '.'),
        ('Todas juntas', 'Si superan los 90 días en un año, el trabajador puede considerarse despedido' + art('art. 222') + '.'),
        ('Otras', 'Enfermedad inculpable, desempeño de cargos electivos o gremiales y licencias por maternidad: suspenden el contrato sin terminarlo.'),
    ], libre=True)
    h += tabla(['Forma de extinción', 'Qué pasa'], [
        ('Renuncia', 'La decide el trabajador; debe hacerse por telegrama o ante la autoridad administrativa' + art('art. 240') + '. Sin indemnización.'),
        ('Mutuo acuerdo', 'Por escritura pública o ante la autoridad judicial o administrativa' + art('art. 241') + '.'),
        ('Despido con justa causa', 'Por una injuria grave que impide seguir la relación' + art('art. 242') + ', comunicada por escrito con la causa' + art('art. 243') + '. Sin indemnización.'),
        ('Despido sin justa causa', 'Indemnización por antigüedad: un mes de la mejor remuneración mensual, normal y habitual del último año por cada año de servicio o fracción mayor '
                                    'de 3 meses, nunca menos de un mes' + art('art. 245') + '. Además, el preaviso o su indemnización sustitutiva: 15 días en el período de prueba, '
                                    '1 mes con hasta 5 años de antigüedad y 2 meses con más' + art('art. 231') + ', y la integración del mes de despido' + art('art. 233') + '.'),
        ('Fuerza mayor, o falta o disminución de trabajo', 'La mitad de la indemnización del art. 245' + art('art. 247') + '.'),
        ('Muerte del trabajador', 'Sus herederos cobran la mitad de la indemnización del art. 245' + art('art. 248') + '.'),
        ('Incapacidad absoluta', 'La indemnización del art. 245' + art('art. 212') + '.'),
        ('Jubilación', 'Cuando el trabajador reúne los requisitos, el empleador lo intima a jubilarse y el contrato termina al obtener el beneficio, o al año de la intimación' + art('art. 252') + '.'),
    ], libre=True)

    h += '<h2>4 · Accidentes de trabajo y riesgos del trabajo</h2>'
    h += ('<p>La <b>Ley de Riesgos del Trabajo</b>' + art('Ley 24.557, con las Leyes 26.773 y 27.348') + ' busca prevenir los riesgos, reparar los daños y rehabilitar y recalificar al trabajador. '
          'Todo empleador debe afiliarse a una <b>ART</b> (aseguradora de riesgos del trabajo) o autoasegurarse; las controla la Superintendencia de Riesgos del Trabajo (SRT). '
          'Antes de ir a juicio, el trabajador pasa por las <b>comisiones médicas</b>, que determinan la incapacidad.</p>')
    h += tabla(['Contingencia', 'Qué es'], [
        ('Accidente de trabajo', 'Hecho súbito y violento ocurrido por el hecho o en ocasión del trabajo.'),
        ('Accidente in itinere', 'El que ocurre en el trayecto entre el domicilio y el lugar de trabajo, si el recorrido no se interrumpió ni se cambió por causas ajenas al trabajo.'),
        ('Enfermedad profesional', 'La que está en el listado oficial, con el agente de riesgo y la actividad que la causan.'),
        ('Quedan afuera', 'Lo causado con dolo por el trabajador, la fuerza mayor ajena al trabajo y las incapacidades que ya tenía antes.'),
    ], libre=True)
    h += ('<p><b>Prestaciones</b>: en especie (asistencia médica y farmacéutica, prótesis, rehabilitación, recalificación profesional y servicio funerario) y dinerarias, según la incapacidad: '
          'temporaria, permanente parcial, permanente total, gran invalidez o muerte.</p>')

    h += '<h2>5 · Ejercicio profesional</h2>'
    h += ('<p>Para ejercer la ingeniería hace falta el <b>título habilitante</b> de una universidad y la <b>matrícula</b> en el colegio o consejo profesional de la provincia donde se trabaja. '
          'Ingeniería en Sistemas de Información es una carrera del <b>art. 43 de la Ley de Educación Superior</b>' + art('Ley 24.521') + ': su ejercicio puede comprometer el interés público, '
          'así que tiene actividades reservadas al título y su plan tiene que estar acreditado por la CONEAU.</p>'
          '<p><b>Principios</b>: cumplir las reglas del arte (hacer las cosas como la técnica manda), responder por lo que se hace y cobrar honorarios acordes. '
          'Los <b>colegios y consejos profesionales</b> otorgan y controlan la matrícula, cobran la cuota y las multas, asesoran a los matriculados, dictan cursos y juzgan las faltas de ética. '
          'Las <b>sanciones</b> van de menor a mayor: advertencia, amonestación, censura pública, multa, suspensión y cancelación de la matrícula.</p>'
          '<p>El <b>código de ética</b> fija los deberes del profesional con la sociedad, con la profesión, con los colegas y con sus clientes o empleadores: actuar con honestidad, '
          'guardar el secreto profesional, no firmar trabajos que no hizo o no dirigió, no aceptar tareas para las que no está capacitado y no competir deslealmente.</p>')
    h += tabla(['Responsabilidad', 'Por qué responde'], [
        ('Civil', 'Por los daños que causa al no cumplir lo que se obligó a hacer o por culpa o dolo. Si prometió un resultado (una obra, un sistema que funcione), responde si no lo logra; '
                  'si se obligó a una actividad (asesorar), responde si no puso la diligencia debida' + art('CCyC, art. 774') + '.'),
        ('Penal', 'Por los delitos que comete en su trabajo: por ejemplo, la violación de secretos o los delitos informáticos' + art('Código Penal y Ley 26.388') + '.'),
        ('Ética o disciplinaria', 'Ante el colegio o consejo profesional, por faltar al código de ética.'),
        ('Administrativa y laboral', 'Ante el Estado si es funcionario, o ante su empleador si trabaja en relación de dependencia.'),
    ], libre=True)

    h += '<h2>6 · Procedimiento judicial: el ingeniero como perito</h2>'
    h += ('<p>El proceso civil tiene etapas: demanda, contestación, prueba, alegatos y sentencia, que se puede apelar. La <b>prueba</b> sirve para demostrar los hechos y sus medios son '
          'la documental, la informativa, la confesional, la testimonial, la pericial y el reconocimiento judicial. La <b>prueba pericial</b> procede cuando apreciar los hechos requiere '
          'conocimientos especiales de una ciencia, arte, industria o actividad técnica' + art('CPCCN, art. 457') + '; los códigos de cada provincia la regulan de forma parecida.</p>')
    h += tabla(['', 'Qué es'], [
        ('Perito', 'Auxiliar de la justicia que el juez designa de oficio (por sorteo, de la lista de inscriptos). Tiene que tener título habilitante en la materia y ser idóneo.'),
        ('Consultor técnico', 'El especialista que propone cada parte para controlar la pericia y defender su posición; no es imparcial y lo paga la parte que lo propone' + art('CPCCN, art. 458') + '.'),
        ('Deberes del perito', 'Aceptar el cargo dentro de los 3 días de notificado' + art('art. 469') + ', actuar con imparcialidad, presentar el dictamen en el plazo que fija el juez '
                               '(si no, lo remueven), contestar los pedidos de explicaciones y guardar secreto. Puede excusarse o ser recusado por las mismas causas que los jueces.'),
        ('El dictamen', 'Por escrito, con la explicación detallada de las operaciones técnicas que hizo y los principios científicos en que se funda' + art('art. 472') + '. '
                        'El juez lo valora con las reglas de la sana crítica y no está obligado a seguirlo, pero tiene que fundar por qué se aparta' + art('art. 477') + '.'),
        ('Derechos del perito', 'Cobrar los honorarios que regula el juez y pedir un anticipo para los gastos' + art('art. 463') + '.'),
    ], libre=True)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>'


def recorte(origen, desde, hasta, destino, titulo):
    import pymupdf
    d = pymupdf.open(origen)
    n = pymupdf.open()
    n.insert_pdf(d, from_page=desde - 1, to_page=hasta - 1)
    n.set_metadata({'title': titulo, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
    n.del_xml_metadata()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    n.save(destino, garbage=4, deflate=True)
    print(os.path.relpath(destino, RAIZ), len(n), 'páginas')


def main():
    if len(sys.argv) > 1:
        r = sys.argv[1]
        recorte(r, 1, 15, os.path.join(MAT, 'p1', 'teorico', 'resumen-capitulos-1-a-4.pdf'), 'Legislación · Resumen, capítulos 1 a 4')
        recorte(r, 16, 55, os.path.join(MAT, 'p2', 'teorico', 'resumen-capitulos-5-a-11.pdf'), 'Legislación · Resumen, capítulos 5 a 11, trabajo y actuación profesional')
    for fn, sub, nombre, titulo in ((p1_html, 'p1', 'lo-que-se-toma-en-el-1er-parcial', 'Legislación · Lo que se toma en el 1º parcial'),
                                    (p2_html, 'p2', 'trabajo-riesgos-y-ejercicio-profesional', 'Legislación · Trabajo, riesgos del trabajo y ejercicio profesional')):
        destino = os.path.join(MAT, sub, 'teorico', nombre + '.pdf')
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        pags = aco.html_a_pdf(fn(), destino, titulo, titulo)
        print(os.path.relpath(destino, RAIZ), pags, 'páginas')


if __name__ == '__main__':
    main()
