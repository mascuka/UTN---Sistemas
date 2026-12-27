#!/usr/bin/env python3
"""Legislación: la actividad práctica de 2024 (el atributo «nombre»), con la consigna y la resolución.

Es el trabajo de un grupo, pasado en limpio con el mismo formato (encabezado de la cátedra en cada hoja, Arial 11) y sin la
carátula con los nombres, DNI y legajos del grupo ni el contacto del profesor. Lo que estaba flojo o desactualizado se corrigió
con el Código Civil y Comercial: las reglas del prenombre (art. 63), los justos motivos para cambiar el nombre (art. 69), el
trámite (art. 70) y el apellido en la adopción (arts. 623, 626 y 627).

Salida: material/legislacion/p2/parciales/actividad-practica-2024-el-nombre-resuelta.pdf
Desde la raíz: python3 herramientas/quiz/leg_tp.py   (necesita Chromium y pymupdf)
"""
import os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ssl_papel as SP   # noqa: E402
import anotar as AN      # noqa: E402

RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
DESTINO = os.path.join(RAIZ, 'material', 'legislacion', 'p2', 'parciales', 'actividad-practica-2024-el-nombre-resuelta.pdf')

CSS = """
@page { size: A4; margin: 14mm 20mm 18mm; }
.tp { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 11pt; line-height: 1.38; color: #111; }
.tp table.hoja { width: 100%; border-collapse: collapse; }
.tp table.hoja > thead td { padding-bottom: 12pt; }
.tp .cab { display: grid; grid-template-columns: 32% 40% 28%; border: .8pt solid #9cb4c8; }
.tp .cab > div { display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; min-height: 58pt; }
.tp .cab .u { font-family: Carlito, Calibri, sans-serif; font-size: 8pt; line-height: 1.25; background: #fff; }
.tp .cab .u img { width: 20pt; margin-bottom: 2pt; }
.tp .cab .a { background: #92cddc; font-family: Carlito, Calibri, sans-serif; font-weight: 700; font-size: 15pt; border-left: .8pt solid #9cb4c8; border-right: .8pt solid #9cb4c8; }
.tp .cab .c { background: #daeef3; font-family: Carlito, Calibri, sans-serif; font-size: 13pt; }
.tp .cab .c b { font-size: 10pt; margin-bottom: 2pt; }
.tp p { margin: 0 0 9pt; text-align: justify; }
.tp h3 { font-size: 11pt; margin: 12pt 0 6pt; break-after: avoid; }
.tp ul { margin: 0 0 9pt; padding-left: 26pt; } .tp ul li { margin: 0 0 5pt; text-align: justify; }
.tp .portada { height: 245mm; display: flex; flex-direction: column; align-items: center; text-align: center; break-after: page; }
.tp .portada img { width: 60pt; margin: 10mm 0 6mm; }
.tp .portada .t1 { font-size: 14pt; font-weight: 700; line-height: 1.5; }
.tp .portada .t2 { font-size: 22pt; font-weight: 700; margin-top: 38mm; }
.tp .portada .t3 { font-size: 16pt; margin-top: 6mm; }
.tp .portada .t4 { font-size: 12pt; margin-top: 24mm; }
.tp .portada .t5 { font-size: 12pt; font-weight: 700; margin-top: auto; }
.tp .consigna { border: .8pt solid #9cb4c8; background: #f3f9fb; padding: 9pt 12pt; margin-bottom: 14pt; }
.tp .consigna h3 { margin-top: 0; text-align: center; }
"""


def cab():
    return (f'<div class="cab"><div class="u"><img src="{SP.escudo_uri()}" alt="">Universidad Tecnológica Nacional<br>Facultad Regional Córdoba<br>Ing. en Sistemas de Información</div>'
            '<div class="a">ACTIVIDAD PRÁCTICA</div><div class="c"><b>CÁTEDRA</b>Legislación</div></div>')


def portada():
    return (f'<div class="portada"><img src="{SP.escudo_uri()}" alt=""><div class="t1">UNIVERSIDAD TECNOLÓGICA NACIONAL<br>FACULTAD REGIONAL CÓRDOBA</div>'
            '<div class="t2">ACTIVIDAD PRÁCTICA</div><div class="t3">Legislación</div><div class="t4">El nombre como atributo de la persona<br><br>CURSO: 4K1</div>'
            '<div class="t5">CICLO LECTIVO 2024</div></div>')


CONSIGNA = """<div class="consigna"><h3>ACTIVIDAD PRÁCTICA – LEGISLACIÓN</h3>
<p>Plazo de entrega: 14 de noviembre de 2024, por mensajería.<br>El trabajo se puede realizar individualmente y/o grupal, hasta un máximo de cuatro (4) alumnos integrantes. Con Nombre, DNI y legajo.<br>
El trabajo en su desarrollo no puede superar las 3 páginas. Letra Arial 11.</p>
<p>Durante el desarrollo de la cursada, hemos estudiado el concepto de persona, sus distintas clases que reconoce la legislación vigente. Luego abordamos los ATRIBUTOS DE LA PERSONA.
A partir de allí, le proponemos a Ud. teniendo presente esos ATRIBUTOS, aborde y desarrolle sobre el atributo: “NOMBRE” partiendo de que el mismo constituye la designación exclusiva que corresponde
a cada persona, sobre la base de los siguientes interrogantes:</p>
<ul><li>¿Qué valor e importancia le asigna Ud. al nombre como modo de individualización en la sociedad? ¿Con qué derechos Ud. lo vincula a ese “Derecho” al nombre?</li>
<li>¿Por qué se afirma que el nombre es inembargable e imprescriptible?</li>
<li>¿Una persona puede cambiar su nombre? ¿Cuáles serían esas razones que la ley permite?</li></ul></div>"""

CUERPO = """
<p>En el ámbito jurídico, el concepto de persona es esencial, ya que permite definir la titularidad de derechos y obligaciones. La legislación reconoce dos tipos de personas: humanas (individuos)
y jurídicas (entidades a las que la ley les reconoce personalidad, como empresas y organizaciones). Cada una posee atributos esenciales que permiten su identificación, como el nombre, el domicilio,
el estado civil y la capacidad legal. Estos atributos son cruciales para individualizar a las personas en la sociedad y garantizar el ejercicio de sus derechos y deberes.</p>
<h3>Nombre como atributo</h3>
<p>El nombre tiene una importancia fundamental en la individualización y distinción de cada persona en la sociedad. En el ámbito jurídico, es un identificador único que permite reconocer e
identificar a una persona en los registros oficiales y en sus interacciones legales y sociales. A diferencia de otros atributos, el nombre establece una conexión directa con la identidad individual
y simboliza pertenencia social, de modo que sin él sería imposible diferenciar a un individuo de otro en sus relaciones legales y sociales.</p>
<p>Además, el nombre aparece en documentos de identidad, como el DNI, y permite a las personas ser reconocidas formalmente en sus actividades diarias y legales, facilitando el reconocimiento social
y la participación en el sistema legal, contratos y otros ámbitos donde la identificación es fundamental. Para el Código Civil y Comercial es a la vez un derecho y un deber: toda persona humana
tiene el derecho y el deber de usar el prenombre y el apellido que le corresponden (art. 62 CCyC).</p>
<p>Existe una relación entre el derecho al nombre y el derecho a la identidad, considerados elementos inseparables en la construcción y el reconocimiento de la personalidad jurídica de cada
individuo. Ambos son esenciales para la dignidad y el desarrollo personal y están protegidos tanto por el derecho argentino como por el derecho internacional. El derecho al nombre, enmarcado en el
derecho a la identidad, es fundamental para la dignidad y autonomía personal, lo cual reafirma su importancia en los derechos humanos, permitiendo que cada persona sea reconocida y valorada en su
individualidad y contexto cultural y social.</p>
<p><b>El Nombre posee los siguientes caracteres a saber:</b></p>
<ul><li>Necesario: toda persona debe tener un nombre.</li><li>Único: no se puede tener más de una denominación.</li>
<li>Inalienable: el nombre está fuera del comercio y no es susceptible de enajenación o renuncia.</li>
<li>Inmutable: no se puede cambiar el nombre por capricho; solo puede cambiarse en los casos que autoriza la ley, por justos motivos.</li>
<li>Indivisible: la persona tiene el derecho y el deber de llevar un mismo nombre frente a todos.</li></ul>
<h3>Inembargabilidad e imprescriptibilidad del nombre</h3>
<p>El nombre es inembargable, ya que no puede ser objeto de embargo o confiscación, pues no tiene un valor económico transferible: está fuera del comercio y no forma parte del patrimonio, así que
no puede servir de garantía a los acreedores. También es imprescriptible, lo cual implica que no se adquiere ni se pierde por el paso del tiempo, ni caduca porque no se lo use, siendo un atributo
permanente de la identidad de la persona, independiente de su situación patrimonial.</p>
<p><b>Elementos:</b> el nombre está compuesto de dos elementos:</p>
<ul><li>Nombre individual o de pila (prenombre): sirve para distinguir a la persona dentro de su familia.</li>
<li>Nombre patronímico o de familia: el apellido, que sirve para ubicar a la persona dentro de la sociedad.</li></ul>
<h3>Reglas concernientes al prenombre</h3>
<p>Su elección corresponde a los padres o a quienes ellos autoricen; a falta o impedimento de uno de ellos, al otro, y en defecto de todos, a los guardadores, el Ministerio Público o el funcionario
del Registro del Estado Civil y Capacidad de las Personas. No pueden inscribirse más de tres prenombres, apellidos como prenombres, primeros prenombres idénticos a los primeros prenombres de
hermanos vivos ni prenombres extravagantes. Se permiten nombres aborígenes o derivados de voces aborígenes autóctonas y latinoamericanas (art. 63 CCyC).</p>
<h3>Reglas concernientes al apellido</h3>
<ul><li>Hijo matrimonial: lleva el primer apellido de alguno de los cónyuges; si no hay acuerdo, se decide por sorteo en el Registro. A pedido de los padres, o del interesado con edad y madurez
suficiente, se puede agregar el apellido del otro. Todos los hijos del matrimonio llevan el apellido y la integración que se haya decidido para el primero (art. 64 CCyC).</li>
<li>Hijo extramatrimonial: con un solo vínculo filial, lleva el apellido de ese progenitor. Si ambas filiaciones se determinan a la vez, se aplica la regla del hijo matrimonial; si la segunda se
determina después, los padres acuerdan el orden y, si no hay acuerdo, decide el juez según el interés superior del niño (art. 64 CCyC).</li>
<li>Menor sin filiación determinada: se lo anota con el apellido que esté usando o, en su defecto, con un apellido común (art. 65 CCyC).</li>
<li>Casos especiales: la persona con edad y grado de madurez suficiente que carece de apellido inscripto puede pedir la inscripción del que está usando (art. 66 CCyC).</li></ul>
<h3>La posibilidad de cambio de nombre</h3>
<p>Aunque el nombre es una parte esencial e inalterable de la identidad de la persona, la legislación argentina contempla la posibilidad de cambiarlo bajo ciertas circunstancias, para garantizar la
dignidad e integridad de la persona. El artículo 69 del Código Civil y Comercial establece que el cambio de prenombre o apellido solo procede si existen “justos motivos a criterio del juez”, y
considera justos motivos, según las particularidades del caso, entre otros:</p>
<ul><li>El seudónimo, cuando hubiese adquirido notoriedad.</li>
<li>La raigambre cultural, étnica o religiosa.</li>
<li>La afectación de la personalidad de la persona interesada, cualquiera sea su causa, siempre que esté acreditada (por ejemplo, un nombre que expone a la burla o a la discriminación).</li></ul>
<p>Además, hay justos motivos que <b>no requieren intervención judicial</b>:</p>
<ul><li>Identidad de género: de acuerdo con la Ley 26.743, las personas pueden cambiar su prenombre para que coincida con su identidad de género autopercibida, con un trámite en el Registro, sin
necesidad de una resolución judicial.</li>
<li>El cambio de prenombre y apellido de quien fue víctima de desaparición forzada, apropiación ilegal o alteración o supresión del estado civil o de la identidad.</li></ul>
<p>El cambio se tramita por el proceso más abreviado de la ley local, con intervención del Ministerio Público; el pedido se publica en el diario oficial una vez por mes durante dos meses y se puede
presentar oposición dentro de los quince días hábiles desde la última publicación. La sentencia es oponible a terceros desde que se inscribe en el Registro (art. 70 CCyC). Un error en la inscripción
no es un cambio de nombre: se corrige con la rectificación de la partida.</p>
<h3>Cambios de nombre en casos de adopción y matrimonio</h3>
<p>En la adopción, el prenombre del adoptado debe ser respetado; solo por excepción, por las prohibiciones generales del prenombre o porque el adoptado se identifica con otro prenombre que usa, el
juez puede modificarlo (art. 623 CCyC).</p>
<p><b>Uso del apellido en adopciones plenas y simples.</b> En una adopción plena, el adoptado lleva el apellido del adoptante (si es conjunta, se siguen las reglas del hijo matrimonial) y, por
excepción y fundado en su derecho a la identidad, se puede pedir agregar o anteponer el apellido de origen (art. 626 CCyC). En la adopción simple, el adoptado con edad y grado de madurez suficiente
o los adoptantes pueden pedir que se mantenga el apellido de origen, agregándole o anteponiéndole el del adoptante (art. 627 CCyC). En todos los casos, si el adoptado tiene edad y grado de madurez
suficiente, el juez debe valorar especialmente su opinión, lo cual es una medida que respeta su derecho a la identidad y la conexión que puede tener con su nombre de origen.</p>
<p><b>Normativa del matrimonio en la identidad de los cónyuges.</b> Cualquiera de los cónyuges puede optar por usar el apellido del otro, con la preposición “de” o sin ella, sin que esto modifique
su identidad civil. La persona divorciada o cuyo matrimonio fue declarado nulo no puede seguir usándolo, salvo que el juez la autorice por motivos razonables, y el cónyuge viudo puede seguir
usándolo mientras no contraiga nuevas nupcias ni constituya una unión convivencial (art. 67 CCyC). Esta disposición refleja flexibilidad y modernidad en la normativa, respetando tanto la identidad
individual como la posibilidad de adoptar un apellido compartido.</p>
<h3>El nombre en la Constitución argentina y en los tratados internacionales</h3>
<p>El derecho al nombre está protegido a nivel constitucional en la Argentina, especialmente en relación con el derecho a la identidad. La Convención Americana sobre Derechos Humanos, en su
artículo 18, y la Convención sobre los Derechos del Niño, en sus artículos 7 y 8, garantizan el derecho al nombre y a preservar la identidad, y tienen jerarquía constitucional (art. 75 inc. 22 CN),
comprometiendo al Estado argentino a respetar y asegurar este derecho fundamental.</p>
<p>Para finalizar podemos decir que el nombre, como atributo esencial de la persona, cumple un rol fundamental en el reconocimiento y desarrollo de la identidad dentro de la sociedad. A través del
nombre, la persona adquiere visibilidad legal y social, pudiendo acceder a sus derechos y cumplir sus obligaciones. Su inembargabilidad e imprescriptibilidad subrayan su carácter inalienable, mientras
que la posibilidad de cambio en casos excepcionales demuestra la flexibilidad de la ley para proteger la dignidad y los derechos de cada individuo.</p>
<p>En definitiva, el nombre es mucho más que una simple designación; es un reflejo de la identidad, la personalidad y el lugar de cada individuo dentro de la sociedad. La legislación argentina
reconoce y protege esta dimensión del ser humano, demostrando así el valor del nombre como uno de los atributos más importantes en el derecho y en la vida cotidiana.</p>
<h3>Bibliografía</h3>
<ul><li>Código Civil y Comercial de la Nación (www.saij.gob.ar).</li><li>Material de la cátedra de Legislación, comisión 4K1, 2024.</li>
<li>Monografías sobre los atributos de la persona (todoiure.com.ar y alipso.com).</li></ul>
"""


def main():
    import pymupdf
    cuerpo = (f'<div class="tp">{portada()}<table class="hoja"><thead><tr><td>{cab()}</td></tr></thead>'
              f'<tbody><tr><td>{CONSIGNA}{CUERPO}</td></tr></tbody></table></div>')
    with tempfile.TemporaryDirectory() as tmp:
        crudo = os.path.join(tmp, 'tp.pdf')
        SP.a_pdf(cuerpo, crudo, AN.chromium(), CSS)
        d = pymupdf.open(crudo)
        d.set_metadata({'title': 'Legislación · Actividad práctica 2024: el nombre (resuelta)', 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': '', 'creationDate': '', 'modDate': ''})
        d.del_xml_metadata()
        os.makedirs(os.path.dirname(DESTINO), exist_ok=True)
        d.save(DESTINO, garbage=4, deflate=True)
        print(os.path.relpath(DESTINO, RAIZ), len(d), 'páginas')


if __name__ == '__main__':
    main()
