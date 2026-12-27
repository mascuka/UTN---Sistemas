#!/usr/bin/env python3
"""Legislación: los parciales en papel, resueltos a mano encima.

Cada examen es un PDF: primero la hoja pasada en limpio (las consignas con las mismas negritas que la hoja de la cátedra), con la
respuesta escrita a mano en azul debajo de cada ítem y el resaltador en lo que pide cada consigna; después, en otra hoja, el
desarrollo de lo que no entra: los cuadros comparativos, el esquema de la persona jurídica y los pasos largos, sin repetir lo de
arriba. El 1º parcial 2023 sale de una foto (va transcripto) y el de 2024 (Tema A), de las consignas que anotó un alumno.

Salida: material/legislacion/p1/parciales/<nombre>.pdf
Desde la raíz: python3 herramientas/quiz/leg_parciales.py [parte del nombre]   (necesita Chromium y pymupdf)
"""
import os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import asi_parciales as A           # noqa: E402  (CSS de la hoja y del desarrollo, mano, guardar)
import anotar as AN                 # noqa: E402  (chromium)
from asi_dibujos import Dibujo      # noqa: E402

RAIZ = A.RAIZ
MAT = os.path.join(RAIZ, 'material', 'legislacion')
mano, mk, ATRAS, desarrollo, tabla_mano = A.mano, A.mk, A.ATRAS, A.desarrollo, A.tabla_mano

A.CSS += """
.lg { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 12.4pt; line-height: 1.35; color: #111; }
.lg .q { margin: 14pt 0 2pt; } .lg .q .n { display: inline-block; width: 22pt; }
.lg .it { margin: 6pt 0 2pt 22pt; }
.lg .mano { margin: 3pt 0 6pt 30pt; font-family: Mano; color: #1d4ed8; font-size: 15pt; line-height: 1.08; font-weight: 500; }
.lg .mano u { text-decoration-thickness: 1pt; }
.lg .alu { display: flex; justify-content: space-between; margin: 0 4pt 6pt; font-size: 11pt; }
"""


def cab(titulo, fecha):
    return A.cab_utn('Legislación', titulo, fecha, nota=False).replace('class="cab"', 'class="cab" style="font-family:Carlito,Calibri,sans-serif"') + A.alumno()


def manol(*ls): return '<div class="mano">' + '<br>'.join(ls) + '</div>'


# ═════════════════════════ respuestas comunes ═════════════════════════
def sobe_mano():
    return manol('<u>Soberanía</u>: poder supremo e independiente del Estado; decide en última instancia y no depende de nadie, ni adentro ni afuera. '
                 'La tiene solo el Estado nacional; su titular es el pueblo (art. 33 CN).',
                 '<u>Autonomía</u>: darse sus propias normas (constitución, leyes) y elegir sus autoridades, pero dentro de la CN. '
                 'La tienen las provincias (arts. 5, 121 y 122), la CABA (129) y los municipios (123).',
                 '<u>Autarquía</u>: solo administrarse a sí misma, con personalidad y patrimonio propios, según la ley que la crea. '
                 'Ej.: Banco Nación, ANSES, universidades nacionales.',
                 'Diferencia: de mayor a menor. Soberanía no depende de nadie; autonomía se da sus normas pero bajo la CN; autarquía solo se administra con normas que le dan otros.' + ATRAS)


def sobe_dev():
    return tabla_mano(['', 'Soberanía', 'Autonomía', 'Autarquía'], [
        ('¿Quién?', 'Estado nacional (el pueblo)', 'Provincias, CABA, municipios', 'Entidades autárquicas'),
        ('¿Se da sus normas?', 'Sí, su Constitución, sin límite', 'Sí, pero dentro de la CN', 'No: la ley que la crea'),
        ('¿Elige autoridades?', 'Sí', 'Sí, sin intervención federal', 'No: las designa el PE'),
        ('¿Se administra?', 'Sí', 'Sí', 'Sí, bajo control del Estado'),
        ('Naturaleza', 'Política, suprema', 'Política, derivada', 'Solo administrativa'),
    ]) + mano('Soberanía interior: no hay poder por encima dentro del territorio. Soberanía exterior: independencia frente a otros Estados. '
              'Las universidades nacionales tienen autonomía académica y autarquía económica (art. 75 inc. 19).')


def fuentes_mano():
    return manol('Fuentes: de dónde nace el derecho y dónde se lo busca para resolver un caso. Formales:',
                 '<u>Ley</u>: norma general y obligatoria dictada por la autoridad competente. Es la fuente principal.',
                 '<u>Costumbre</u>: repetición constante y uniforme de una conducta + convicción de que obliga. Vale cuando la ley remite a ella o no hay ley (art. 1 CCyC), nunca contra la ley.',
                 '<u>Jurisprudencia</u>: fallos coincidentes de los tribunales sobre un mismo tema; unifica la interpretación. Obliga en los fallos plenarios.',
                 '<u>Doctrina</u>: opinión de los juristas; no obliga, orienta a jueces y legisladores.' + ATRAS)


def fuentes_dev():
    return mano('<u>Materiales</u>: los hechos sociales, económicos y políticos y los valores que le dan contenido a las normas. <u>Formales</u>: las formas en que el derecho se manifiesta y obliga (las de arriba).',
                'Ley en sentido material: toda norma general escrita (CN, tratados, leyes, decretos, ordenanzas). En sentido formal: la que sanciona el Congreso con el trámite de la CN. '
                'Rige desde el 8º día de su publicación o desde el día que diga (art. 5 CCyC) y no es retroactiva, salvo que diga lo contrario (art. 7).',
                'Costumbre: secundum legem (la ley remite), praeter legem (llena un vacío), contra legem (no se admite).',
                'También: los principios generales y valores jurídicos, que el juez usa para interpretar (art. 2 CCyC), y el contrato, que obliga a las partes como la ley (art. 959).',
                'Orden: CN y tratados de DD.HH. (75 inc. 22) → otros tratados → leyes → decretos → normas provinciales y municipales → sentencias y contratos.')


# ═════════════════════════ 1º parcial 2023 ═════════════════════════
def p23_hoja():
    h = f'<div class="hj lg">{cab("1º Parcial", "2023")}'
    h += (f'<div class="q"><span class="n">1)</span> <b>{mk("Conceptualice")}</b> y luego, <b>{mk("diferencie")} entre:</b></div>'
          '<div class="it" style="margin-left:40pt"><b>a) Soberanía &nbsp; b) Autonomía, &nbsp;y &nbsp;c) autarquía.</b></div>' + sobe_mano())
    h += (f'<div class="q"><span class="n">2)</span> <b>{mk("Enuncie y explique")}</b> brevemente las <b>Fuentes del Derecho.</b></div>' + fuentes_mano())
    h += (f'<div class="q"><span class="n">3)</span> <b>PERSONAS</b>: &nbsp;a) persona <b>Humana</b>. {mk("Categorías que comprende")}. {mk("Fin de la persona física")}</div>'
          + manol('Existe desde la concepción (art. 19 CCyC) y termina con la muerte (art. 93).',
                  'Categorías: <u>persona por nacer</u> (sus derechos quedan firmes si nace con vida, art. 21); <u>menor</u>, hasta los 13 años; <u>adolescente</u>, de 13 a 18 '
                  '(desde los 16, adulto para decidir sobre el cuidado de su cuerpo, art. 26); <u>mayor de edad</u>, desde los 18: capaz (art. 25).',
                  'Fin: muerte comprobada con estándares médicos (art. 94); muerte sin cadáver tenida por cierta por el juez (art. 98); conmoriencia (art. 95); presunción de fallecimiento (arts. 85 a 90).' + ATRAS)
          + f'<div class="it" style="margin-left:96pt"><b>b) Persona jurídica</b>: {mk("clasificación (esquematice)")}</div>'
          + manol('Entes con aptitud para adquirir derechos y contraer obligaciones para cumplir su objeto (art. 141). Son <u>públicas</u> (art. 146) o <u>privadas</u> (art. 148).' + ATRAS))
    return h + '<div style="height:20pt"></div></div>'


def esquema_pj():
    D = Dibujo(640, 420)
    D.caja(200, 6, 240, 44); D.texto(320, 28, 'Persona jurídica (art. 141)', tam=19)
    D.flecha([(285, 50), (150, 96)]); D.flecha([(355, 50), (490, 96)])
    D.caja(40, 96, 220, 40); D.texto(150, 116, 'PÚBLICAS (art. 146)', tam=19)
    D.caja(380, 96, 220, 40); D.texto(490, 116, 'PRIVADAS (art. 148)', tam=19)
    pub = ['Estado nacional, provincias, CABA y municipios', 'Entidades autárquicas', 'Estados extranjeros y organizaciones internacionales', 'Iglesia Católica']
    pri = ['Sociedades', 'Asociaciones civiles y simples asociaciones', 'Fundaciones', 'Iglesias y entidades religiosas', 'Mutuales y cooperativas',
           'Consorcio de propiedad horizontal', 'Las demás que diga la ley']
    ys = [170, 230, 280, 340]
    D.linea(20, 136, 20, ys[-1])
    for y, t in zip(ys, pub):
        D.linea(20, y, 34, y); D.texto(40, y, t, tam=17, ancla='start', ancho=250)
    D.linea(362, 136, 362, 158 + 40 * (len(pri) - 1))
    for i, t in enumerate(pri):
        y = 158 + 40 * i; D.linea(362, y, 376, y); D.texto(382, y, t, tam=17, ancla='start', ancho=250)
    return D.svg()


def p23_paginas():
    t = '1º parcial 2023'
    return [('largo', p23_hoja()), ('largo', desarrollo(t, [
        ('1', '', sobe_dev()),
        ('2', '', fuentes_dev()),
        ('3 a', '', mano('Persona: todo ente al que el derecho le reconoce aptitud para ser titular de derechos y deberes; toda persona humana tiene capacidad de derecho (art. 22).',
                         'Si la persona por nacer no nace con vida, se considera que nunca existió (art. 21).',
                         'Con capacidad restringida: el juez puede restringir la de una persona mayor de 13 años con una adicción o alteración mental permanente o prolongada (art. 32) '
                         'e inhabilitar al pródigo (art. 48).',
                         'Conmoriencia: si no se sabe quién murió primero, se presume que murieron al mismo tiempo.',
                         'Presunción de fallecimiento: <u>caso ordinario</u>, 3 años de ausencia sin noticias (art. 85); <u>extraordinarios</u>, 2 años desde un incendio, terremoto, '
                         'acción de guerra u otro suceso que pudo causar la muerte, o 6 meses desde que se perdió el buque o la aeronave (art. 86). '
                         'El juez fija el día presuntivo: en el ordinario, el último día del primer año y medio; en el suceso, ese día; en el buque o aeronave, el último día en que se tuvo noticia (art. 90).')),
        ('3 b', '', f'<div class="fig">{esquema_pj()}</div>' + mano('Tienen una personalidad distinta de la de sus miembros; no terminan porque muera un socio.')),
    ]))]


# ═════════════════════════ 1º parcial 2024, Tema A ═════════════════════════
def p24_hoja():
    h = f'<div class="hj lg">{cab("1º Parcial · Tema A", "2024")}'
    h += ('<div class="q"><span class="n">1)</span></div>'
          f'<div class="it">a) {mk("Nombrar las reformas constitucionales")}</div>'
          + manol('1860 (entra Buenos Aires), 1866 (derechos de exportación), 1898 (base de diputados y 8 ministerios), 1949 (derechos sociales; derogada en 1956), '
                  '1957 (art. 14 bis), 1972 (enmienda de facto, caducó en 1981) y 1994. Válidas: 1860, 1866, 1898, 1957 y 1994.')
          + f'<div class="it">b) {mk("Nombrar las reformas de la constitución de 1994")}</div>'
          + manol('Nuevos derechos y garantías (arts. 36 a 43): orden democrático, partidos, iniciativa y consulta popular, ambiente, consumidores, amparo, hábeas data y hábeas corpus.',
                  'Jerarquía constitucional de los tratados de DD.HH. (75 inc. 22). Mandato de 4 años con una reelección y elección directa con doble vuelta. '
                  'Jefe de Gabinete. Tercer senador. Consejo de la Magistratura. Autonomía de la CABA y de los municipios.' + ATRAS))
    h += (f'<div class="q"><span class="n">2)</span> Soberanía, Autonomía y Autarquia. {mk("definirlas y diferenciarlas")}</div>' + sobe_mano())
    h += (f'<div class="q"><span class="n">3)</span> {mk("Nombrar y explicar las fuentes del derecho")}</div>' + fuentes_mano())
    h += (f'<div class="q"><span class="n">4)</span> {mk("Explicar las organizaciones administrativas")} (centralizada, descentralizada y desconcentrada)</div>'
          + manol('<u>Centralizada</u>: las competencias están en los órganos centrales; los de abajo no tienen personalidad propia y dependen jerárquicamente. Ej.: un ministerio.',
                  '<u>Descentralizada</u>: la ley da competencias a un ente nuevo con personalidad jurídica y patrimonio propios, controlado por el Estado. Ej.: entidad autárquica (Banco Nación, ANSES).',
                  '<u>Desconcentrada</u>: la ley da competencias a un órgano inferior de la misma organización, sin personalidad propia y subordinado. Ej.: delegaciones regionales de un organismo.' + ATRAS))
    return h + '<div style="height:20pt"></div></div>'


def p24_paginas():
    t = '1º parcial 2024 · Tema A'
    return [('largo', p24_hoja()), ('largo', desarrollo(t, [
        ('1 a', '', mano('La CN se sancionó el 1/5/1853 en Santa Fe, sin Buenos Aires. Es rígida: el Congreso declara la necesidad de la reforma con 2/3 de sus miembros y la hace una Convención (art. 30).')
                    + tabla_mano(['Año', 'Qué cambió'], [
                        ('1860', 'Pacto de San José de Flores: se incorpora Buenos Aires; se quita la revisión de las constituciones provinciales por el Congreso; derechos implícitos (art. 33).'),
                        ('1866', 'La Nación puede cobrar derechos de exportación sin el plazo que vencía en 1866.'),
                        ('1898', 'Un diputado cada 33.000 habitantes (antes 20.000) y ministerios de 5 a 8.'),
                        ('1949', 'Derechos del trabajador, la familia y la ancianidad; función social de la propiedad; reelección indefinida. Derogada por proclama en 1956.'),
                        ('1957', 'Vuelve el texto de 1853 con sus reformas y se agrega el art. 14 bis.'),
                        ('1972', 'Gobierno de facto: mandatos de 4 años, elección directa con doble vuelta, tercer senador. Caducó en 1981.'),
                        ('1994', 'Pacto de Olivos: la más amplia (punto b).'),
                    ])),
        ('1 b', '', mano('<u>Derechos</u>: defensa del orden constitucional (36), derechos políticos e igualdad de varones y mujeres (37), partidos (38), iniciativa popular (39), '
                         'consulta popular (40), ambiente sano (41), consumidores y usuarios (42), amparo, hábeas data y hábeas corpus (43).',
                         '<u>Tratados</u>: jerarquía constitucional de los de derechos humanos (75 inc. 22) y tratados de integración (75 inc. 24).',
                         '<u>Ejecutivo</u>: 4 años con una sola reelección inmediata (90), elección directa con doble vuelta (94 a 98), sin requisito de ser católico, '
                         'Jefe de Gabinete responsable ante el Congreso (100 y 101), DNU, delegación legislativa y promulgación parcial con límites (99 inc. 3, 76 y 80).',
                         '<u>Congreso y Justicia</u>: 3 senadores por provincia y por la CABA, elegidos en forma directa, 6 años (54 y 56); Consejo de la Magistratura y Jurado de Enjuiciamiento (114 y 115); '
                         'Ministerio Público (120); Auditoría General (85) y Defensor del Pueblo (86).',
                         '<u>Federalismo</u>: autonomía de la CABA (129) y municipal (123), regiones y recursos naturales de las provincias (124), coparticipación (75 inc. 2), pueblos indígenas (75 inc. 17).')),
        ('2', '', sobe_dev()),
        ('3', '', fuentes_dev()),
        ('4', '', mano('Organización administrativa: normas sobre competencia, jerarquía, actuación y control de los órganos y entes que ejercen la función administrativa. '
                       'El poder se reparte en sentido vertical (Nación, provincias, CABA y municipios) y horizontal (Legislativo, Ejecutivo y Judicial), art. 1 CN.')
                  + tabla_mano(['', 'Centralizada', 'Descentralizada', 'Desconcentrada'], [
                      ('¿Personalidad propia?', 'No', 'Sí, y patrimonio propio', 'No'),
                      ('Relación', 'Jerarquía', 'Control (tutela)', 'Jerarquía'),
                      ('Se crea', 'Estructura del PE', 'Por ley', 'Por ley o reglamento'),
                  ])),
    ]))]


EXAMENES = (
    ('p1', 'parcial-2023-resuelto', 'Legislación · 1º parcial 2023 (resuelto)', p23_paginas),
    ('p1', 'parcial-2024-tema-a-resuelto', 'Legislación · 1º parcial 2024, Tema A (resuelto)', p24_paginas),
)


def main():
    filtro = sys.argv[1] if len(sys.argv) > 1 else ''
    chromium = AN.chromium()
    with tempfile.TemporaryDirectory() as tmp:
        for parte, nombre, titulo, fn in EXAMENES:
            if filtro and filtro not in f'{parte}/{nombre}': continue
            A.guardar(fn(), os.path.join(MAT, parte, 'parciales', nombre + '.pdf'), titulo, chromium, tmp)


if __name__ == '__main__':
    main()
