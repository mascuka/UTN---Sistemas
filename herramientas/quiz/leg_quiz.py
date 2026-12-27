#!/usr/bin/env python3
"""Legislación: el quiz de cada parcial (opción múltiple y verdadero o falso) y su banco en PDF.

Arma, desde una sola lista de preguntas:
- quiz/leg-1er-parcial.json   El derecho y las normas, fuentes, Constitución y sus reformas, soberanía, autonomía, autarquía y
                              organización administrativa, personas (categorías, fin, atributos, nombre y persona jurídica).
- quiz/leg-2do-parcial.json   Hechos y actos jurídicos, obligaciones y responsabilidad, derechos reales, contratos, sociedades y
                              propiedad intelectual, trabajo, riesgos del trabajo y ejercicio profesional.
- material/legislacion/{p1,p2}/teorico/banco-de-preguntas.pdf

De dónde sale: las consignas de los 1º parciales de 2023 y 2024, las preguntas de la guía de las unidades 1 a 3 (sus respuestas
no se publican: estaban flojas y alguna, mal, como la jerarquía de los tratados de derechos humanos) y la actividad práctica de
2024 (el nombre). Las marcadas «Práctica» son preguntas armadas con el resumen, la Constitución, el Código Civil y Comercial
(CCyC) y la Ley de Contrato de Trabajo (LCT).

Desde la raíz:
  python3 herramientas/quiz/leg_quiz.py           (los dos quiz)
  python3 herramientas/quiz/leg_quiz.py --pdf     (además, los bancos en PDF; necesita Chromium y pymupdf)
"""
import argparse, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
MAT = os.path.join(RAIZ, 'material', 'legislacion')
sys.path.insert(0, AQUI)
import aco  # noqa: E402
from aco import una, varias, vf, PRAC  # noqa: E402

G = 'Guía de preguntas (unidades 1 a 3)'
P23 = '1º parcial 2023'
P24 = '1º parcial 2024'
TP = 'Actividad práctica 2024'

# ───────────────────────────── 1º parcial ─────────────────────────────
NORMAS = [
    una('¿Qué distingue a las normas jurídicas de las morales, las religiosas y las de trato social?',
        ['*Son coercibles: si no se cumplen, el Estado puede imponer su cumplimiento o una sanción por la fuerza.',
         'Son las únicas que imponen deberes.',
         'Regulan solo la conducta interior de las personas.',
         'Obligan solo a quien las acepta en conciencia.'],
        'Las otras normas son incoercibles: su sanción es interna (el remordimiento) o social (el reproche). Las jurídicas son heterónomas, bilaterales, exteriores y coercibles.', PRAC),
    una('¿Cuál de estas características es de la moral y no del derecho?',
        ['*Es unilateral: impone deberes, pero nadie puede exigir su cumplimiento.',
         'Es heterónoma: la impone una autoridad externa.',
         'Es coercible.',
         'Es bilateral: frente al deber de uno está el derecho de otro.'],
        'La moral es unilateral, interior, autónoma e incoercible; el derecho es bilateral, exterior, heterónomo y coercible.', PRAC),
    vf('El derecho positivo es el conjunto de normas vigentes en un Estado en un momento determinado, creado y modificado por el hombre.', True,
       'El derecho natural, en cambio, son principios universales que surgen de la naturaleza humana y orientan al positivo; la Constitución lo reconoce en el art. 33 (derechos no enumerados).', PRAC),
    una('El derecho constitucional, el penal, el administrativo y el procesal son ramas del…',
        ['*Derecho público', 'Derecho privado', 'Derecho social', 'Derecho internacional privado'],
        'El público regula la organización del Estado y sus relaciones con los particulares cuando actúa como poder; el privado, las relaciones entre particulares (civil y comercial).', G),
    una('El derecho del trabajo suele ubicarse como una rama del…',
        ['*Derecho social, que protege a la parte más débil de la relación', 'Derecho penal', 'Derecho internacional público', 'Derecho canónico'],
        'El derecho social agrupa al laboral, al de la seguridad social, al agrario y al ambiental, entre otros.', G),
    una('¿Qué es el poder constituyente originario?',
        ['*El que se ejerce al dictar la primera Constitución de un Estado, sin límites jurídicos previos.',
         'El que se ejerce al reformar la Constitución, dentro de los límites que ella fija.',
         'El que tiene el Congreso para sancionar las leyes.',
         'El que tienen las provincias para dictar sus constituciones.'],
        'El derivado es el que reforma la Constitución (art. 30). Las provincias ejercen un poder constituyente de segundo grado, limitado por la Constitución Nacional. El titular es el pueblo.', G),
]

FUENTES = [
    una('¿Cuál es la fuente principal del derecho en nuestro sistema?', ['*La ley', 'La costumbre', 'La jurisprudencia', 'La doctrina'],
        'La ley es general, obligatoria y emana de la autoridad competente. Las demás fuentes la complementan.', P23),
    una('Para que una costumbre sea fuente del derecho hacen falta…',
        ['*Una práctica repetida, constante y uniforme, y la convicción de que es obligatoria.',
         'Una práctica repetida durante al menos diez años.',
         'Que un juez la reconozca en una sentencia.',
         'Que la sancione el Congreso.'],
        'Tiene un elemento objetivo (la repetición) y uno subjetivo (la convicción de que obliga).', P23),
    una('Según el art. 1 del CCyC, los usos, prácticas y costumbres son vinculantes…',
        ['*Cuando las leyes o los interesados se refieren a ellos o en situaciones no regladas legalmente, si no son contrarios a derecho.',
         'Siempre, aunque contradigan la ley.',
         'Nunca: solo la ley es fuente.',
         'Solo en el derecho penal.'],
        'Se admite la costumbre según la ley y fuera de la ley (para llenar un vacío); nunca contra la ley.', P24),
    vf('La doctrina (la opinión de los juristas) es obligatoria para los jueces.', False,
       'La doctrina no obliga: orienta a jueces y legisladores. Lo que más pesa para unificar la interpretación es la jurisprudencia, sobre todo la de la Corte Suprema.', G),
    una('¿Qué es la jurisprudencia?',
        ['*El conjunto de sentencias coincidentes de los tribunales sobre un mismo tema.',
         'La opinión de los juristas en libros y tratados.',
         'La práctica social repetida con convicción de obligatoriedad.',
         'Las leyes que sanciona el Congreso.'],
        'La segunda es la doctrina; la tercera, la costumbre; la cuarta, la ley en sentido formal.', P23),
    una('Una ley que no dice desde cuándo rige, ¿desde cuándo es obligatoria?',
        ['*Después del octavo día de su publicación oficial.', 'Desde que la sanciona el Congreso.', 'Desde que la promulga el Poder Ejecutivo.', 'A los 30 días de su publicación.'],
        'Art. 5 del CCyC.', PRAC),
    vf('Las leyes no tienen efecto retroactivo, salvo disposición en contrario, y esa retroactividad nunca puede afectar derechos amparados por garantías constitucionales.', True,
       'Art. 7 del CCyC. En materia penal, la ley más benigna sí se aplica hacia atrás.', PRAC),
    una('Dos normas de igual jerarquía se contradicen y una es posterior a la otra. ¿Cuál prevalece?',
        ['*La posterior, que deroga a la anterior (criterio de temporalidad).', 'La anterior, por ser más antigua.', 'La más general.', 'Ninguna: el juez no puede resolver.'],
        'Para la colisión normativa: jerarquía (prevalece la superior), temporalidad (la posterior) y especialidad (la especial sobre la general).', G),
    una('Según el criterio de especialidad, ante dos normas de igual rango que se contradicen prevalece…',
        ['*La que regula la materia de forma más específica.', 'La más general.', 'La más antigua.', 'La que dictó la provincia.'],
        'La norma especial desplaza a la general en lo que regula.', G),
]

CONSTITUCION = [
    una('¿Cómo está estructurada la Constitución Nacional?',
        ['*Preámbulo, primera parte (declaraciones, derechos y garantías, y nuevos derechos y garantías) y segunda parte (autoridades de la Nación).',
         'Preámbulo y tres partes: legislativa, ejecutiva y judicial.',
         'Una sola parte de 129 artículos, sin preámbulo.',
         'Parte dogmática (las autoridades) y parte orgánica (los derechos).'],
        'La parte dogmática son los derechos y garantías; la orgánica, la organización del poder. Al final están las disposiciones transitorias.', G),
    vf('La Constitución argentina es rígida: para reformarla hace falta un procedimiento distinto del de las leyes, con una Convención elegida para eso.', True,
       'Art. 30: el Congreso declara la necesidad de la reforma con dos terceras partes de sus miembros y la reforma la hace una Convención.', P24),
    una('¿Qué establece la supremacía constitucional?',
        ['*Que la Constitución está en la cima del orden jurídico y ninguna norma inferior puede contradecirla.',
         'Que las leyes del Congreso están por encima de la Constitución.',
         'Que todos los tratados están por encima de la Constitución.',
         'Que cada provincia puede dejar de aplicar la Constitución.'],
        'Art. 31. La norma que la contradice es inconstitucional.', G),
    una('¿Qué jerarquía tienen la Declaración Universal de Derechos Humanos y la Declaración Americana de los Derechos y Deberes del Hombre?',
        ['*Jerarquía constitucional, por el art. 75 inc. 22.',
         'Ninguna: son declaraciones sin valor normativo.',
         'Están por debajo de las leyes.',
         'Están por encima de la Constitución.'],
        'Desde 1994 tienen jerarquía constitucional junto con los demás instrumentos de derechos humanos que enumera el art. 75 inc. 22 (el Pacto de San José de Costa Rica, el PIDESC, '
        'el Pacto de Derechos Civiles y Políticos, etc.). Los demás tratados están por encima de las leyes, pero debajo de la Constitución.', G),
    una('En la Argentina, el control de constitucionalidad lo ejerce…',
        ['*El Poder Judicial: cualquier juez, en un caso concreto (sistema difuso).',
         'Un tribunal constitucional especial, en abstracto.',
         'El Congreso, antes de sancionar cada ley.',
         'El Poder Ejecutivo, al promulgar.'],
        'La declaración de inconstitucionalidad solo vale para ese caso (no deroga la ley) y la última palabra la tiene la Corte Suprema, que hoy admite que el juez la declare incluso de oficio.', G),
    una('¿Qué son las garantías constitucionales?',
        ['*Los medios que da la Constitución para proteger los derechos, como el amparo, el hábeas corpus y el hábeas data.',
         'Los principios básicos de la organización del Estado.',
         'Las facultades que solo tienen los ciudadanos para votar.',
         'Las atribuciones del Congreso.'],
        'Las declaraciones son los principios de la organización (la forma de gobierno, el culto); los derechos, las facultades de las personas; las garantías, las herramientas para hacerlos respetar.', G),
    una('¿Cuál de estos es un derecho político?', ['*Votar y ser elegido', 'Trabajar y ejercer toda industria lícita', 'Un ambiente sano', 'Transitar libremente por el país'],
        'Los derechos políticos solo los ejercen los ciudadanos (art. 37). Trabajar y transitar son derechos civiles (art. 14); el ambiente, un derecho colectivo (art. 41).', G),
    una('¿Cuándo y dónde se sancionó la Constitución Nacional?', ['*En 1853, en Santa Fe', 'En 1810, en Buenos Aires', 'En 1816, en Tucumán', 'En 1860, en Buenos Aires'],
        'El 1 de mayo de 1853, sin Buenos Aires, que se incorporó con la reforma de 1860.', PRAC),
    una('¿Qué reforma agregó el art. 14 bis (derechos del trabajador, gremiales y de la seguridad social)?', ['*La de 1957', 'La de 1860', 'La de 1898', 'La de 1994'],
        'La Convención de 1957 convalidó la vuelta al texto de 1853 y solo alcanzó a sancionar el art. 14 bis.', P24),
    una('¿Qué cambió la reforma de 1898?',
        ['*La base de población para elegir diputados y el número de ministerios, que pasó de 5 a 8.',
         'Incorporó a Buenos Aires a la Nación.',
         'Creó el Jefe de Gabinete.',
         'Agregó los derechos sociales del trabajador.'],
        'Buenos Aires se incorporó en 1860; el Jefe de Gabinete es de 1994; los derechos del trabajador, de 1949 y del 14 bis de 1957.', P24),
    varias('¿Cuáles de estas instituciones incorporó la reforma de 1994?',
           ['*Jefe de Gabinete de Ministros', '*Consejo de la Magistratura', '*Tercer senador por la minoría', 'Juicio por jurados', '*Autonomía de la Ciudad de Buenos Aires', 'Colegio electoral para elegir presidente'],
           'El juicio por jurados ya estaba en 1853; el colegio electoral es lo que la reforma de 1994 eliminó, al pasar a la elección directa con doble vuelta.', P24),
    una('Desde la reforma de 1994, el mandato del presidente es de…',
        ['*4 años, con una sola reelección inmediata', '6 años, sin reelección inmediata', '4 años, con reelección indefinida', '6 años, con una reelección'],
        'Art. 90. Antes era de 6 años sin reelección inmediata.', P24),
    una('¿Por qué no está vigente la reforma de 1949?',
        ['*Un gobierno de facto la derogó en 1956 con una proclama, y la Convención de 1957 convalidó la vuelta al texto anterior.',
         'Porque la anuló la Corte Suprema en 1950.',
         'Porque la reemplazó la reforma de 1994.',
         'Porque nunca entró en vigencia.'],
        'La reforma de 1949 incorporó derechos sociales y la reelección indefinida del presidente.', P24),
    una('¿Cuál de estas garantías incorporó la reforma de 1994, en el capítulo «Nuevos derechos y garantías»?',
        ['*El amparo, el hábeas data y el hábeas corpus (art. 43)', 'La libertad de prensa sin censura previa (art. 14)', 'La igualdad ante la ley (art. 16)', 'La inviolabilidad de la propiedad (art. 17)'],
        'Las otras son de 1853. El capítulo también trae el orden democrático (36), los derechos políticos (37), los partidos (38), la iniciativa y la consulta popular (39 y 40), el ambiente (41) y los consumidores (42).', P24),
]

ESTADO = [
    una('¿Qué es la soberanía?',
        ['*El poder supremo e independiente del Estado, que no depende de ningún otro poder, ni interno ni externo.',
         'La facultad de darse sus propias normas dentro de un marco superior.',
         'La facultad de administrarse según normas que dicta otro.',
         'El poder de los municipios para dictar ordenanzas.'],
        'La segunda es la autonomía; la tercera, la autarquía.', P23),
    una('Las provincias argentinas son…',
        ['*Autónomas: dictan su constitución y eligen a sus autoridades, dentro de la Constitución Nacional.',
         'Soberanas: no dependen de ningún otro poder.',
         'Autárquicas: solo se administran según normas que les dicta la Nación.',
         'Dependencias desconcentradas del Poder Ejecutivo nacional.'],
        'Arts. 5, 121, 122 y 123. La soberanía la tiene el Estado nacional.', P23),
    una('El Banco de la Nación Argentina y la ANSES son ejemplos de…',
        ['*Entidades autárquicas: se administran con personalidad y patrimonio propios según la ley que las crea.',
         'Entes soberanos.',
         'Entes autónomos que dictan sus propias leyes.',
         'Órganos desconcentrados sin personalidad jurídica.'],
        'Son descentralización administrativa: personas jurídicas públicas estatales bajo el control del Estado.', P23),
    vf('Un ente autárquico puede dictar su propia constitución y elegir a sus autoridades sin intervención del Estado.', False,
       'Eso es la autonomía. El ente autárquico solo se administra a sí mismo, según la ley que lo crea, y en general sus autoridades las designa el Poder Ejecutivo.', P24),
    una('Ordená de mayor a menor el grado de independencia:', ['*Soberanía, autonomía, autarquía', 'Autonomía, soberanía, autarquía', 'Autarquía, autonomía, soberanía', 'Soberanía, autarquía, autonomía'],
        'La soberanía no depende de nadie; la autonomía se da sus normas, pero dentro de la Constitución; la autarquía solo se administra, con normas que le dan otros.', P24),
    una('¿Qué artículo de la Constitución le da a la Ciudad de Buenos Aires un régimen de gobierno autónomo?', ['*El art. 129', 'El art. 5', 'El art. 14 bis', 'El art. 75 inc. 22'],
        'Lo incorporó la reforma de 1994: facultades propias de legislación y jurisdicción, y jefe de gobierno elegido por el pueblo.', PRAC),
    una('¿Qué caracteriza a la organización administrativa descentralizada?',
        ['*La ley da competencias a un ente con personalidad jurídica y patrimonio propios, que actúa en nombre propio bajo el control del Estado.',
         'Las competencias pasan a un órgano inferior de la misma organización, sin personalidad propia.',
         'Todas las competencias quedan en los órganos centrales.',
         'Las provincias delegan sus poderes en la Nación.'],
        'La segunda es la desconcentración; la tercera, la centralización.', P24),
    una('Una delegación regional de un organismo nacional, sin personalidad jurídica propia y subordinada a la sede central, es un caso de…', ['*Desconcentración', 'Descentralización', 'Autonomía', 'Soberanía'],
        'La desconcentración pasa competencias a un órgano inferior que sigue siendo parte de la misma persona y subordinado jerárquicamente.', P24),
    vf('En la organización centralizada, los órganos inferiores no tienen personalidad jurídica propia y dependen jerárquicamente de los superiores.', True,
       'Por ejemplo, un ministerio y sus secretarías.', P24),
    una('Con la forma representativa, republicana y federal, ¿cómo reparte el poder la Constitución?',
        ['*En sentido vertical (Nación, provincias, CABA y municipios) y horizontal (Legislativo, Ejecutivo y Judicial).',
         'Solo en sentido horizontal, entre los tres poderes nacionales.',
         'Solo entre la Nación y las provincias.',
         'Concentra todo el poder en el Ejecutivo nacional.'],
        'Art. 1.', PRAC),
]

PERSONAS = [
    una('Según el CCyC, ¿cuándo comienza la existencia de la persona humana?', ['*Con la concepción', 'Con el nacimiento con vida', 'A los 18 años', 'Con la inscripción en el Registro Civil'], 'Art. 19.', P23),
    una('Si la persona por nacer no nace con vida…',
        ['*Se considera que nunca existió, y los derechos que había adquirido se pierden.',
         'Conserva los derechos y los transmite a sus herederos.',
         'Se la considera persona jurídica.',
         'Sus derechos pasan al Estado.'],
        'Art. 21: los derechos quedan irrevocablemente adquiridos si nace con vida.', P23),
    una('Según el CCyC, ¿quién es adolescente?', ['*La persona menor de edad que cumplió 13 años', 'La persona de 16 a 21 años', 'Toda persona menor de 18 años', 'La persona que cumplió 18 años'],
        'Art. 25: menor de edad es quien no cumplió 18; adolescente, el menor que cumplió 13. Desde los 16 se lo considera adulto para las decisiones sobre el cuidado de su propio cuerpo (art. 26).', P23),
    una('La existencia de la persona humana termina…', ['*Por su muerte', 'Por la declaración de ausencia simple', 'Por la incapacidad declarada por un juez', 'A los 100 años'],
        'Art. 93. La ausencia simple no termina la persona: solo se le nombra un curador para los bienes.', P23),
    una('En el caso ordinario de presunción de fallecimiento, ¿cuánto tiempo de ausencia sin noticias hace falta?', ['*3 años', '6 meses', '2 años', '10 años'],
        'Art. 85. En los casos extraordinarios: 2 años desde un incendio, terremoto, acción de guerra u otro suceso que pudo causar la muerte, o 6 meses desde la pérdida del buque o la aeronave (art. 86).', P23),
    una('Si dos personas mueren en un accidente y no se puede saber quién murió primero, la ley presume que…',
        ['*Murieron al mismo tiempo (conmoriencia), y no hay transmisión de derechos entre ellas.', 'Murió primero la de más edad.', 'Murió primero la más joven.', 'Murió primero la que tenía hijos.'],
        'Art. 95.', P23),
    varias('¿Cuáles son atributos de la persona?', ['*El nombre', '*El domicilio', '*La capacidad', '*El estado', 'La profesión', 'La religión'],
           'Además, el patrimonio. El estado (civil, de familia) es propio de la persona humana.', G),
    una('¿Qué diferencia hay entre la capacidad de derecho y la de ejercicio?',
        ['*La de derecho es la aptitud para ser titular de derechos y deberes; la de ejercicio, para ejercerlos por uno mismo.',
         'La de derecho es para ejercer derechos; la de ejercicio, para tenerlos.',
         'Son lo mismo con distinto nombre.',
         'La de derecho solo la tienen las personas jurídicas.'],
        'Arts. 22 y 23. La de derecho se puede limitar para ciertos actos, pero nunca falta del todo; la de ejercicio no la tienen, por ejemplo, la persona por nacer o quien no tiene edad y madurez suficiente (art. 24).', G),
    una('¿Qué es el domicilio legal?',
        ['*El que la ley fija sin admitir prueba en contrario, como el de los funcionarios públicos en el lugar donde cumplen su función.',
         'El lugar donde la persona reside habitualmente.',
         'El que las partes eligen en un contrato para sus efectos.',
         'El último domicilio conocido de un ausente.'],
        'Art. 74. El real es donde la persona reside habitualmente (art. 73); el especial, el que se elige en un contrato para sus efectos (art. 75).', G),
    una('Las personas jurídicas se clasifican en…', ['*Públicas y privadas', 'Humanas y de existencia ideal', 'Nacionales y municipales', 'Civiles y penales'], 'Art. 145.', P23),
    varias('¿Cuáles son personas jurídicas privadas según el art. 148 del CCyC?',
           ['*Las sociedades', '*Las fundaciones', '*Las cooperativas', '*El consorcio de propiedad horizontal', 'La Iglesia Católica', 'Los municipios'],
           'La Iglesia Católica y los municipios son personas jurídicas públicas (art. 146).', P23),
    vf('El nombre es inembargable e imprescriptible: no se puede embargar porque está fuera del comercio, y no se adquiere ni se pierde por el paso del tiempo.', True,
       'Por eso tampoco forma parte del patrimonio ni sirve de garantía a los acreedores.', TP),
    una('Según el art. 69 del CCyC, el cambio de prenombre o apellido procede…',
        ['*Si hay justos motivos a criterio del juez, como el seudónimo notorio, la raigambre cultural, étnica o religiosa o la afectación de la personalidad.',
         'Cuando la persona quiera, con un trámite en el Registro.',
         'Nunca: el nombre es inmutable.',
         'Solo al casarse.'],
        'Sin intervención judicial se puede cambiar el prenombre por identidad de género (Ley 26.743) y el prenombre y el apellido de las víctimas de desaparición forzada o apropiación ilegal.', TP),
    una('¿Qué apellido lleva el hijo matrimonial, según el art. 64 del CCyC?',
        ['*El primer apellido de alguno de los cónyuges; si no hay acuerdo, se decide por sorteo en el Registro.',
         'Siempre el del padre.',
         'Siempre los dos, primero el de la madre.',
         'El que elija el funcionario del Registro.'],
        'A pedido de los padres o del interesado con edad y madurez suficiente se puede agregar el del otro, y todos los hijos llevan el que se decidió para el primero.', TP),
]

# ───────────────────────────── 2º parcial ─────────────────────────────
HECHOS = [
    una('¿Qué es un hecho jurídico?',
        ['*Un acontecimiento que, conforme al ordenamiento jurídico, produce el nacimiento, la modificación o la extinción de relaciones o situaciones jurídicas.',
         'Cualquier acontecimiento de la naturaleza.',
         'Solo un acto voluntario lícito.',
         'Un contrato escrito.'],
        'Art. 257 del CCyC. Pueden ser naturales (una inundación, el nacimiento) o humanos.', G),
    una('¿Qué diferencia al acto jurídico del simple acto lícito?',
        ['*El acto jurídico tiene el fin inmediato de producir efectos jurídicos: adquirir, modificar o extinguir relaciones o situaciones jurídicas.',
         'El acto jurídico siempre es involuntario.',
         'El simple acto lícito siempre es escrito.',
         'No hay diferencia.'],
        'Art. 259. El simple acto lícito produce efectos jurídicos sin que se los busque (art. 258).', G),
    una('Para que un acto sea voluntario, debe ser ejecutado con…',
        ['*Discernimiento, intención y libertad, y manifestarse por un hecho exterior.', 'Capacidad de derecho y forma escrita.', 'Mayoría de edad y testigos.', 'Buena fe y causa.'],
        'Art. 260. Si falta alguno, el acto es involuntario.', G),
    una('Según el CCyC, ¿desde qué edad se tiene discernimiento para los actos lícitos?', ['*Desde los 13 años', 'Desde los 10 años', 'Desde los 16 años', 'Desde los 18 años'],
        'Art. 261: es involuntario el acto lícito de quien no cumplió 13 años, y el ilícito de quien no cumplió 10.', PRAC),
    varias('¿Cuáles son vicios de la voluntad?', ['*El error', '*El dolo', '*La violencia (fuerza o intimidación)', 'La simulación', 'La lesión'],
           'El error, el dolo y la violencia vician la voluntad. La lesión y la simulación son vicios de los actos jurídicos.', G),
    una('¿Qué es el dolo como vicio de la voluntad?',
        ['*Toda afirmación falsa, ocultación de lo verdadero o artificio para conseguir que otro celebre un acto.',
         'Un error excusable sobre la naturaleza del acto.',
         'La amenaza de un mal grave e inminente.',
         'La desproporción entre las prestaciones.'],
        'Art. 271. Para anular el acto, el dolo tiene que ser esencial: grave, determinante de la voluntad, que cause un daño importante y no de ambas partes (art. 272).', G),
    una('¿Qué es la lesión?',
        ['*Obtener una ventaja patrimonial desproporcionada y sin justificación, explotando la necesidad, la debilidad psíquica o la inexperiencia del otro.',
         'Hacer creer algo falso para que otro celebre un acto.',
         'Usar la fuerza física para que otro firme.',
         'Ocultar un acto real bajo uno aparente.'],
        'Art. 332. Si la desproporción es notable, se presume la explotación.', PRAC),
    una('¿Qué es la simulación?',
        ['*Encubrir el carácter jurídico de un acto bajo la apariencia de otro, o poner cláusulas o fechas que no son sinceras.',
         'Equivocarse sobre la persona con quien se contrata.',
         'Amenazar para que otro firme.',
         'Hacer un acto con la forma que pide la ley.'],
        'Art. 333. Es absoluta (no hay nada real detrás) o relativa (encubre otro acto), lícita o ilícita.', PRAC),
    varias('¿Cuáles son condiciones de validez de un acto jurídico?',
           ['*Capacidad del sujeto', '*Voluntad sin vicios', '*Objeto posible, lícito y determinado', '*La forma que exija la ley', 'Que se firme siempre ante escribano'],
           'Solo algunos actos exigen escritura pública: en general rige la libertad de formas (art. 284).', G),
    una('¿Qué es el abuso del derecho?',
        ['*Ejercer un derecho contrariando los fines del ordenamiento jurídico o excediendo los límites de la buena fe, la moral y las buenas costumbres.',
         'Ejercer un derecho que uno no tiene.',
         'No ejercer un derecho dentro del plazo de prescripción.',
         'Reclamar judicialmente una deuda.'],
        'Art. 10 del CCyC: la ley no ampara el ejercicio abusivo de los derechos, y el juez debe evitar sus efectos o reponer las cosas al estado anterior.', PRAC),
    una('¿Cuál de estos es un instrumento público?', ['*Una escritura pública hecha ante escribano', 'Un contrato firmado solo por las partes', 'Una carta entre particulares', 'Un recibo firmado por el acreedor'],
        'Art. 289: escrituras públicas, instrumentos que extienden los escribanos o funcionarios públicos con los requisitos de la ley, y títulos emitidos por el Estado. '
        'Hacen plena fe hasta que se los argüye de falsos; los privados, en cambio, necesitan el reconocimiento de la firma.', PRAC),
]

OBLIGACIONES = [
    una('¿Qué es una obligación?',
        ['*Una relación jurídica en la que el acreedor tiene derecho a exigir del deudor una prestación para satisfacer un interés lícito.',
         'El poder que tiene una persona sobre una cosa.',
         'Una norma moral.',
         'Un impuesto.'],
        'Art. 724. Elementos: los sujetos (acreedor y deudor), el objeto (la prestación), la causa y el vínculo.', PRAC),
    varias('¿Cuáles son fuentes de las obligaciones?', ['*Los contratos', '*Los hechos ilícitos que causan daño', '*La ley', '*La voluntad unilateral', 'La doctrina'],
           'No hay obligación sin causa, es decir, sin un hecho idóneo para producirla (art. 726). También el enriquecimiento sin causa y la gestión de negocios.', PRAC),
    una('Las obligaciones de dar, de hacer y de no hacer se clasifican según…', ['*El objeto de la prestación', 'Los sujetos', 'El tiempo de cumplimiento', 'La causa'],
        'Por los sujetos se clasifican en simplemente mancomunadas y solidarias; por el tiempo, en puras, a plazo o condicionales.', PRAC),
    una('¿Cuál de estos es un modo de extinción de las obligaciones?', ['*El pago', 'La mora', 'El embargo', 'La cesión'],
        'Además: compensación, confusión, novación, dación en pago, renuncia, remisión e imposibilidad de cumplimiento (arts. 865 a 956).', PRAC),
    una('¿Qué es la mora?',
        ['*El retraso imputable en el cumplimiento, que en general se produce por el solo vencimiento del plazo.',
         'El cumplimiento total de la obligación.',
         'La extinción de la deuda por el paso del tiempo.',
         'Un vicio de la voluntad.'],
        'Art. 886: la mora es automática. Desde la mora, el deudor responde por los daños.', PRAC),
    varias('¿Cuáles son presupuestos de la responsabilidad civil?',
           ['*Antijuridicidad', '*Daño', '*Relación de causalidad', '*Factor de atribución (subjetivo u objetivo)', 'Que el autor sea mayor de 21 años'],
           'Sin daño no hay nada que reparar; el factor de atribución puede ser subjetivo (culpa o dolo) u objetivo (el riesgo de la cosa, la garantía).', PRAC),
    una('¿Qué diferencia a la culpa del dolo?',
        ['*La culpa es no poner la diligencia debida (imprudencia, negligencia, impericia); el dolo es causar un daño de manera intencional o con manifiesta indiferencia por los intereses ajenos.',
         'Son lo mismo.',
         'El dolo es la falta de diligencia y la culpa, la intención.',
         'La culpa solo existe en los contratos.'],
        'Art. 1724.', PRAC),
    una('¿Cuál de estos rompe la relación de causalidad y libera de responsabilidad?', ['*El caso fortuito o la fuerza mayor', 'La mora del deudor', 'La culpa del propio deudor', 'El dolo del deudor'],
        'También el hecho del damnificado o de un tercero por quien no se debe responder (arts. 1729 a 1733).', PRAC),
]

REALES = [
    una('¿Qué es un derecho real?',
        ['*El poder jurídico que se ejerce directamente sobre una cosa, con efecto frente a todos.',
         'El derecho de exigirle a otra persona una prestación.',
         'El derecho sobre una obra intelectual.',
         'El derecho a votar.'],
        'Art. 1882. El derecho personal, en cambio, vincula a un acreedor con un deudor.', PRAC),
    vf('Los derechos reales solo los puede crear la ley: las partes no pueden inventar uno nuevo ni cambiar su contenido.', True,
       'Art. 1884: su estructura es legal (numerus clausus).', PRAC),
    varias('¿Cuáles son derechos reales según el art. 1887 del CCyC?', ['*El dominio', '*El condominio', '*El usufructo', '*La hipoteca', 'La locación', 'El comodato'],
           'La locación y el comodato son contratos: dan derechos personales.', PRAC),
    una('¿Qué diferencia hay entre la posesión y la tenencia?',
        ['*El poseedor se comporta como dueño de la cosa; el tenedor la tiene reconociendo que otro es el dueño, como el inquilino.',
         'Son lo mismo.',
         'El tenedor se comporta como dueño y el poseedor no.',
         'La posesión solo existe sobre cosas muebles.'],
        'Arts. 1909 y 1910.', PRAC),
    una('¿Cuál de estos es un derecho real de garantía?', ['*La hipoteca', 'El usufructo', 'La servidumbre', 'El dominio'],
        'Son de garantía la hipoteca, la anticresis y la prenda.', PRAC),
    una('El derecho real de usar, gozar y disponer jurídicamente de un bien ajeno sin alterar su sustancia es…', ['*El usufructo', 'La hipoteca', 'El condominio', 'La servidumbre'],
        'Art. 2129.', PRAC),
    una('¿Qué es la expropiación?',
        ['*La privación de la propiedad por causa de utilidad pública, calificada por ley y previamente indemnizada.',
         'La venta forzosa a un particular.',
         'La confiscación sin indemnización.',
         'El embargo por deudas.'],
        'Art. 17 de la Constitución y Ley 21.499.', PRAC),
    una('Los bienes del dominio público del Estado (las calles, los ríos, las plazas) son…',
        ['*Inalienables, imprescriptibles e inembargables', 'Embargables y prescriptibles', 'Vendibles por el Estado como cualquier bien privado', 'De propiedad de los vecinos'],
        'Art. 237 del CCyC. Los del dominio privado del Estado (por ejemplo, las tierras sin dueño o las herencias vacantes) se rigen en general por las reglas de la propiedad privada.', PRAC),
    vf('El patrimonio de una persona es la garantía común de sus acreedores.', True,
       'Art. 242 del CCyC: todos los bienes del deudor responden por sus deudas, salvo los que la ley declara inembargables.', PRAC),
]

CONTRATOS = [
    una('¿Qué es un contrato?',
        ['*El acto jurídico por el que dos o más partes manifiestan su consentimiento para crear, regular, modificar, transferir o extinguir relaciones jurídicas patrimoniales.',
         'Cualquier acuerdo sin efectos jurídicos.',
         'Una declaración unilateral de voluntad.',
         'Una norma general que dicta el Estado.'],
        'Art. 957.', PRAC),
    una('El contrato en el que las dos partes quedan obligadas recíprocamente, como la compraventa, es…', ['*Bilateral', 'Unilateral', 'Gratuito', 'Real'],
        'Art. 966. Es unilateral cuando se obliga una sola parte, como en la donación.', PRAC),
    una('¿Qué diferencia al contrato de obra del de servicios?',
        ['*En el de obra se promete un resultado eficaz, reproducible o susceptible de entrega; en el de servicios, una actividad, independientemente de su eficacia.',
         'El de obra siempre es gratuito.',
         'En el de servicios hay relación de dependencia.',
         'Son lo mismo.'],
        'Art. 1252. Si hay dependencia, es un contrato de trabajo y se rige por la LCT.', PRAC),
    una('En el comodato, una parte entrega a otra una cosa no fungible para que la use y se la devuelva…', ['*Gratuitamente', 'A cambio de un precio en dinero', 'A cambio de otra cosa', 'Con intereses'],
        'Art. 1533. Si es a cambio de un precio, es una locación.', PRAC),
    una('Si una parte entrega a otra una cantidad de cosas fungibles (por ejemplo, dinero) y la otra se obliga a devolver la misma cantidad y calidad, el contrato es…', ['*Mutuo', 'Comodato', 'Depósito', 'Fianza'],
        'Art. 1525.', PRAC),
    una('¿Qué es el leasing?',
        ['*Un contrato en el que el dador entrega un bien para su uso y goce a cambio de un canon, y le da al tomador la opción de comprarlo.',
         'Una compraventa en cuotas sin opción.',
         'Un préstamo de dinero con garantía hipotecaria.',
         'Un contrato de trabajo eventual.'],
        'Art. 1227.', PRAC),
    una('¿Qué es el fideicomiso?',
        ['*Un contrato en el que el fiduciante transmite la propiedad de bienes al fiduciario, que los administra a favor de un beneficiario y los entrega al cumplirse un plazo o condición.',
         'Un contrato de seguro de vida.',
         'Una sociedad anónima unipersonal.',
         'Un préstamo entre particulares.'],
        'Art. 1666. Los bienes forman un patrimonio separado del de las partes.', PRAC),
]

SOCIEDADES = [
    una('Según la Ley General de Sociedades, ¿cuándo hay sociedad?',
        ['*Cuando una o más personas, en forma organizada y con uno de los tipos previstos, se obligan a hacer aportes para producir o intercambiar bienes o servicios, participando de los beneficios y soportando las pérdidas.',
         'Cuando dos personas firman cualquier contrato.',
         'Cuando una asociación civil recibe donaciones.',
         'Cuando un trabajador se agremia.'],
        'Art. 1 de la Ley 19.550. Desde 2015 se admite la sociedad de un solo socio, la sociedad anónima unipersonal.', PRAC),
    una('En una S.R.L., ¿cómo responden los socios?',
        ['*Limitan su responsabilidad a la integración de las cuotas que suscribieron.', 'Responden con todo su patrimonio, en forma ilimitada.', 'No responden de ninguna forma.', 'Responden solo si son gerentes.'],
        'Ley 19.550, art. 146. Tiene hasta 50 socios y el capital se divide en cuotas.', PRAC),
    una('¿Qué distingue a la sociedad anónima?',
        ['*El capital se representa en acciones y los socios limitan su responsabilidad a las acciones que suscriben.',
         'Tiene un máximo de 50 socios.',
         'Los socios responden en forma ilimitada.',
         'No necesita un órgano de administración.'],
        'Art. 163. Sus órganos: la asamblea (gobierno), el directorio (administración) y la sindicatura (fiscalización).', PRAC),
    una('¿Qué ley protege la propiedad intelectual (derechos de autor) en la Argentina, incluidos los programas de computación?', ['*La Ley 11.723', 'La Ley 20.744', 'La Ley 19.550', 'La Ley 24.557'],
        'Desde la Ley 25.036 (1998), el software está protegido como obra. La 20.744 es la de contrato de trabajo; la 19.550, la de sociedades; la 24.557, la de riesgos del trabajo.', PRAC),
    una('¿Qué protege una patente de invención?',
        ['*Una invención nueva, con actividad inventiva y aplicación industrial, con un derecho exclusivo de explotación por 20 años.',
         'Una marca comercial por 10 años.',
         'Una obra literaria de por vida.',
         'Cualquier idea, aunque no tenga aplicación industrial.'],
        'Ley 24.481. Las marcas se registran por 10 años renovables (Ley 22.362). Los programas de computación no son patentables: se protegen con el derecho de autor.', PRAC),
    una('En general, ¿cuánto dura el derecho de autor después de la muerte del autor?', ['*70 años', '20 años', '10 años', 'Para siempre'],
        'Ley 11.723, art. 5 (desde 2009 son 70 años). Después, la obra pasa al dominio público.', PRAC),
]

TRABAJO = [
    una('¿Qué caracteriza al contrato de trabajo?',
        ['*Una persona humana presta servicios bajo la dependencia de otra, a cambio de una remuneración.',
         'Una persona hace una obra por su cuenta y riesgo.',
         'Dos empresas acuerdan prestarse servicios.',
         'Un estudiante hace prácticas educativas.'],
        'Art. 21 de la LCT. Lo propio es la dependencia (técnica, económica y jurídica). La pasantía no es un contrato de trabajo.', PRAC),
    una('El principio «in dubio pro operario» significa que…',
        ['*Ante la duda en la interpretación de la ley o en la prueba, se resuelve a favor del trabajador.',
         'Ante la duda, se resuelve a favor del empleador.',
         'El trabajador puede renunciar a sus derechos.',
         'Vale lo que dicen los papeles y no los hechos.'],
        'Art. 9 de la LCT, dentro del principio protectorio.', PRAC),
    una('El principio de primacía de la realidad dice que…',
        ['*Vale lo que pasa en los hechos, aunque los papeles digan otra cosa.',
         'El contrato escrito siempre prevalece.',
         'El trabajador puede renunciar a sus derechos.',
         'El empleador puede cambiar todo el contrato.'],
        'Por ejemplo, quien factura como monotributista pero trabaja con horario y bajo órdenes está, en realidad, en relación de dependencia (art. 14 de la LCT).', PRAC),
    una('Según la Ley 11.544, ¿cuál es la jornada máxima de trabajo común?', ['*8 horas diarias o 48 semanales', '10 horas diarias o 60 semanales', '6 horas diarias o 36 semanales', '9 horas diarias o 45 semanales'],
        'La nocturna es de 7 horas y la insalubre, de 6 diarias o 36 semanales.', PRAC),
    una('Un trabajador con 7 años de antigüedad, ¿cuántos días de vacaciones tiene?', ['*21 días corridos', '14 días corridos', '28 días corridos', '35 días corridos'],
        'Art. 150 de la LCT: 14 días hasta 5 años, 21 de 5 a 10, 28 de 10 a 20 y 35 con más de 20.', PRAC),
    una('En un despido sin justa causa, la indemnización por antigüedad es…',
        ['*Un mes de la mejor remuneración mensual, normal y habitual por cada año de servicio o fracción mayor de 3 meses.',
         'Medio sueldo por cada año.',
         'Un sueldo fijo, sin importar la antigüedad.',
         'No corresponde indemnización.'],
        'Art. 245 de la LCT. Además, el preaviso (o su indemnización sustitutiva) y la integración del mes de despido.', PRAC),
    una('Si el empleador despide sin preaviso a un trabajador con más de 5 años de antigüedad, la indemnización sustitutiva es de…', ['*2 meses de sueldo', '15 días', '1 mes', '3 meses'],
        'Art. 231 de la LCT: 15 días en el período de prueba, 1 mes con hasta 5 años y 2 meses con más de 5.', PRAC),
    una('¿Qué es un accidente in itinere?',
        ['*El que sufre el trabajador en el trayecto entre su domicilio y el trabajo, sin desviarse por causas ajenas al trabajo.',
         'El que ocurre dentro de la empresa.',
         'Una enfermedad causada por el trabajo.',
         'El que el trabajador provoca a propósito.'],
        'Lo cubre la ART (Ley 24.557), igual que el accidente de trabajo y la enfermedad profesional.', PRAC),
    una('¿Quién cubre las prestaciones por un accidente de trabajo?', ['*La ART a la que está afiliado el empleador (o el empleador autoasegurado)', 'La obra social del trabajador', 'El propio trabajador', 'El sindicato'],
        'Ley 24.557. Las ART las controla la Superintendencia de Riesgos del Trabajo.', PRAC),
    una('¿Qué hace falta para ejercer como ingeniero en sistemas?',
        ['*El título habilitante y la matrícula en el colegio o consejo profesional de la jurisdicción.', 'Solo el título secundario.', 'Solo inscribirse como monotributista.', 'Un permiso del Ministerio de Trabajo.'],
        'Además, cumplir el código de ética. La carrera está en el art. 43 de la Ley de Educación Superior: tiene actividades reservadas al título.', PRAC),
    una('¿Cuál es la sanción más grave que puede aplicar un colegio o consejo profesional?', ['*La cancelación de la matrícula', 'La advertencia', 'La amonestación', 'La censura pública'],
        'De menor a mayor: advertencia, amonestación, censura pública, multa, suspensión y cancelación de la matrícula.', PRAC),
    una('En un juicio, ¿qué diferencia al perito del consultor técnico?',
        ['*Al perito lo designa el juez y debe ser imparcial; al consultor técnico lo propone una de las partes para controlar la pericia.',
         'Son lo mismo.',
         'El perito siempre lo paga la parte que gana.',
         'El consultor técnico decide el juicio.'],
        'CPCCN, arts. 457 a 478.', PRAC),
    vf('El juez está obligado a seguir lo que dice el dictamen del perito.', False,
       'Lo valora con las reglas de la sana crítica; si se aparta, tiene que fundar por qué (art. 477 del CPCCN).', PRAC),
    una('Según el CPCCN, ¿en qué plazo debe aceptar el cargo el perito designado?', ['*Dentro de los 3 días de notificado', 'En el mismo día', 'Dentro de los 30 días', 'Cuando presenta el dictamen'],
        'Art. 469 del CPCCN.', PRAC),
]

P1 = [
    ('El derecho y las normas', 'Normas jurídicas, moral y derecho, natural y positivo, ramas y poder constituyente', NORMAS),
    ('Fuentes del derecho', 'Ley, costumbre, jurisprudencia y doctrina; vigencia de la ley y colisión normativa', FUENTES),
    ('La Constitución y sus reformas', 'Estructura, supremacía, control de constitucionalidad, derechos y garantías, y las reformas', CONSTITUCION),
    ('Soberanía, autonomía, autarquía y organización administrativa', 'Las tres nociones y la organización centralizada, descentralizada y desconcentrada', ESTADO),
    ('Personas', 'Categorías, fin de la persona, atributos, capacidad, domicilio, nombre y persona jurídica', PERSONAS),
]
P2 = [
    ('Hechos y actos jurídicos', 'Hecho, acto voluntario, vicios de la voluntad y de los actos, validez, abuso del derecho e instrumentos', HECHOS),
    ('Obligaciones y responsabilidad', 'Concepto, fuentes, clasificación, mora, extinción y responsabilidad civil', OBLIGACIONES),
    ('Bienes y derechos reales', 'Bienes y patrimonio, derecho real, enumeración, posesión y tenencia, garantías, usufructo y expropiación', REALES),
    ('Contratos', 'Concepto, clasificación, obra y servicios, comodato, mutuo, leasing y fideicomiso', CONTRATOS),
    ('Sociedades y propiedad intelectual', 'Sociedad, S.R.L. y S.A., derecho de autor, patentes y marcas', SOCIEDADES),
    ('Trabajo, riesgos del trabajo y ejercicio profesional', 'Contrato de trabajo, principios, jornada, vacaciones, despido, ART, matrícula y perito', TRABAJO),
]


def armar():
    sec = lambda lista: [dict(titulo=t, descripcion=d, preguntas=ps) for t, d, ps in lista]
    return {
        'leg-1er-parcial': dict(titulo='Legislación · 1º parcial', descripcion='El derecho y las normas, fuentes, la Constitución y sus reformas, soberanía, autonomía y autarquía, organización administrativa y personas: con el porqué de cada respuesta.', secciones=sec(P1)),
        'leg-2do-parcial': dict(titulo='Legislación · 2º parcial y final', descripcion='Hechos y actos jurídicos, obligaciones, bienes y derechos reales, contratos, sociedades, propiedad intelectual, trabajo y ejercicio profesional: con el porqué de cada respuesta.', secciones=sec(P2)),
    }


def documento(q, cual):
    """el banco con el mismo formato que el de ACO, con su propio encabezado"""
    doc, n = aco.documento(q, cual)
    doc = doc.replace('Arquitectura de Computadoras · ', 'Legislación · ')
    doc = doc.replace('Las preguntas de los cuestionarios del campus y de los parciales, con la respuesta revisada y por qué',
                      'Las preguntas de los parciales, de la guía y de práctica, con la respuesta revisada y por qué')
    doc = doc.replace('del campus y de parciales', 'de los parciales, la guía y el TP')
    doc = doc.replace('Están transcriptas las preguntas de los cuestionarios de autoevaluación del campus (2023) y de las revisiones de los parciales (2020 y 2023), agrupadas por tema y sin repetir.',
                      'Están las consignas de los 1º parciales de 2023 y 2024, las preguntas de la guía de las unidades 1 a 3 y de la actividad práctica de 2024, pasadas a opción múltiple y agrupadas por tema.')
    doc = doc.replace('Cada respuesta se revisó con la teoría o con la cuenta. Las de «emparejar» del campus van de a un renglón por pregunta. Cuando la clave del campus está mal, va la correcta y un recuadro <b>«Ojo»</b> que lo cuenta.',
                      'Cada respuesta se revisó con la Constitución, el Código Civil y Comercial (CCyC) y la Ley de Contrato de Trabajo (LCT).')
    doc = doc.replace(' las marcadas «Práctica» son ejercicios armados con el mismo estilo.', ' las marcadas «Práctica» son preguntas armadas con el resumen y las leyes.')
    return doc, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pdf', action='store_true', help='además, los bancos en PDF')
    a = ap.parse_args()
    qs = armar()
    for nombre, q in qs.items():
        vistos = set()
        for s in q['secciones']:
            for p in s['preguntas']:
                assert p['en'] not in vistos, p['en'][:60]
                vistos.add(p['en'])
                assert len({o for o, _ in p['op']}) == len(p['op']), p['en'][:60]
                if p['tipo'] == 'una': assert sum(v for _, v in p['op']) == 1, p['en'][:60]
                if p['tipo'] == 'varias': assert sum(v for _, v in p['op']) >= 2, p['en'][:60]
        with open(os.path.join(RAIZ, 'quiz', nombre + '.json'), 'w', encoding='utf-8') as f:
            json.dump(q, f, ensure_ascii=False, indent=1)
        print(f'quiz/{nombre}.json', sum(len(s['preguntas']) for s in q['secciones']), 'preguntas en', len(q['secciones']), 'temas')
    if a.pdf:
        for nombre, cual, sub_ in (('leg-1er-parcial', '1º parcial', 'p1'), ('leg-2do-parcial', '2º parcial y final', 'p2')):
            doc, n = documento(qs[nombre], cual)
            destino = os.path.join(MAT, sub_, 'teorico', 'banco-de-preguntas.pdf')
            pags = aco.html_a_pdf(doc, destino, f'Legislación · Banco de preguntas del {cual}', f'Legislación · Banco de preguntas del {cual}')
            print(os.path.relpath(destino, RAIZ), pags, 'páginas,', n, 'preguntas')


if __name__ == '__main__':
    main()
