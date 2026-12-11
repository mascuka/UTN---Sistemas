"""DSI · 2º parcial: los parciales de 2023 (App de figuritas) y 2024 (Sistema de control de acceso) y el «tipo parcial» de 2025
(Consultorio de Salud Mental), transcriptos y resueltos. También las respuestas del teórico que usa el preguntero.

Las copias de los parciales no se publican (tienen nombres, legajos y notas de otros alumnos, y una es una descarga de
Studocu con datos de quien la bajó): acá van los enunciados transcriptos y una resolución propia con las vistas
arquitectónicas dibujadas con dsi_diagramas.py.
"""
from dsi_diagramas import casos_de_uso, componentes
from dsi1_parciales import hoja_diagrama

CSS_EXTRA = """
.rnf td, .rnf th { text-align: left; vertical-align: top; font-size: 8.2pt; padding: 3pt 5pt; }
.rnf td:first-child { width: 4%; text-align: center; font-weight: 700; }
.rnf td:nth-child(2) { width: 15%; font-weight: 700; background: #f1f5f9; }
.rnf td:nth-child(4) { width: 5%; text-align: center; }
.rnf.sin-spa td:nth-child(4) { width: auto; text-align: left; }
.lcu td, .lcu th { text-align: left; vertical-align: top; font-size: 8.3pt; padding: 2.5pt 5pt; }
.lcu td:first-child { width: 27%; font-weight: 700; }
.lcu td:last-child { width: 20%; }
.just td, .just th { text-align: left; vertical-align: top; font-size: 8.5pt; padding: 3pt 6pt; }
.just td:first-child { width: 26%; font-weight: 700; background: #eff6ff; }
.cob td, .cob th { font-size: 8.3pt; padding: 2pt 6pt; text-align: left; }
.preg { border: 1px solid #cbd5e1; border-radius: 8pt; padding: 7pt 11pt; margin: 8pt 0; }
.preg .en { font-weight: 700; color: #1e3a5f; }
.preg .pts { float: right; font-size: 8pt; color: #64748b; }
.preg p, .preg li { font-size: 9.2pt; }
.preg td, .preg th { font-size: 8.6pt; text-align: left; vertical-align: top; }
.lcu, .rnf, .just, .cob { break-inside: auto; } .lcu tr, .rnf tr, .just tr, .cob tr { break-inside: avoid; }
thead { display: table-header-group; }
.horiz .nota p, .horiz .nota li { font-size: 9pt; margin: 1pt 0; line-height: 1.35; } .horiz .nota ul { margin: 2pt 0 5pt; }
"""


def tabla(cab, filas, clase):
    return (f'<table class="{clase}" style="width:100%"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '</tbody></table>')


def hoja(titulo, svg, nota='', alto=142):
    """Hoja apaisada con el diagrama; la explicación va arriba, en la misma hoja (el texto que sigue a una hoja apaisada
    también saldría apaisado). alto: altura máxima del dibujo en mm, para que entre con la nota."""
    return hoja_diagrama(titulo, svg.replace('<svg ', f"<svg style='max-height:{alto}mm' ", 1), f'<div class="nota">{nota}</div>')


# ═════════════════════════ 2º parcial 16/09/2023 · App de figuritas del mundial ═════════════════════════
FIG_CU = [
    ('Registrar usuario Coleccionista', 'Registrar los datos de un coleccionista que ingrese con una cuenta de Google.', 'Coleccionista'),
    ('Registrar usuario Administrador de la APP', 'Registrar los datos de un usuario Administrador de las aplicaciones para los coleccionistas, teniendo en cuenta que se debe definir qué aplicaciones podrá administrar (App de Figuritas, Chatbot Mobile, Sitio Web).', 'Administrador de la APP'),
    ('Eliminar usuario', 'Dar de baja un usuario para que no pueda acceder a ninguna aplicación.', 'Administrador de la APP'),
    ('Iniciar sesión en App de Figuritas', 'Iniciar una sesión en la App de Figuritas, validando las figuritas asociadas y su situación.', 'Coleccionista'),
    ('Iniciar sesión en Chatbot Mobile', 'Iniciar sesión en Chatbot Mobile, asociando cuenta de Mercado Pago para permitir la compra de figuritas.', 'Coleccionista'),
    ('Iniciar sesión en Sitio Web', 'Iniciar sesión en sitio web, validando los permisos de acceso para definir si se trata de un Coleccionista o un Administrador de la APP, y las aplicaciones a las que tiene acceso.', 'Usuario<br>AS: Google'),
    ('Cerrar sesión', 'Cerrar una sesión en todas las aplicaciones cuando el usuario así lo requiera.', 'Usuario'),
    ('Generar intercambio de figuritas', 'Generar el intercambio de una o más figuritas entre un dueño y un receptor, a partir de la lectura de un código QR.', 'Coleccionista'),
    ('Marcar figurita como repetida', 'Actualizar la cantidad de figuritas repetidas que tiene un coleccionista, de una figurita en particular.', 'Coleccionista'),
    ('Marcar figurita intercambiada', 'Actualizar la situación de una figurita para indicar que ya fue intercambiada y se encuentra pegada en el álbum.', 'Coleccionista'),
    ('Desmarcar figurita', 'Descontar una figurita repetida o dejar de indicar que se encuentra pegada en el álbum.', 'Coleccionista'),
    ('Visualizar todas las figuritas', 'Mostrar todas las figuritas de un Coleccionista, marcando la cantidad de repetidas cuando corresponda y las que ya se intercambiaron.', 'Coleccionista'),
    ('Visualizar figuritas repetidas', 'Mostrar las figuritas repetidas de un Coleccionista, marcando la cantidad de repetidas en cada caso.', 'Coleccionista'),
    ('Visualizar figuritas faltantes', 'Mostrar las figuritas que le faltan a un coleccionista para completar su álbum.', 'Coleccionista'),
    ('Generar vista de cantidad de intercambios por país', 'Generar una vista de la cantidad de intercambios de uno o más países a los que pertenecen los coleccionistas, por un período de tiempo.', 'Administrador de la APP'),
    ('Generar reporte de Coleccionistas que completaron el álbum', 'Generar un reporte visualizando el nombre de usuario y país al que pertenecen, los Coleccionistas que completaron el álbum, permitiendo filtrar la fecha en que lo completaron.', 'Administrador de la APP'),
    ('Generar mapa de densidad de Coleccionistas por país', 'Generar un mapa que muestre la densidad de coleccionistas por país utilizando una escala cromática.', 'Administrador de la APP<br>AS: Google Maps'),
    ('Generar informe de figuritas faltantes y más intercambiadas', 'Generar un informe de figuritas faltantes y más intercambiadas por los diferentes países y a nivel mundial.', 'Administrador de la APP'),
    ('Registrar grupo de figuritas', 'Dar de alta un grupo para permitir la agrupación de figuritas.', 'Administrador de la APP'),
    ('Modificar grupo de figuritas', 'Actualizar los datos de un grupo de figuritas.', 'Administrador de la APP'),
    ('Consultar grupo de figuritas', 'Visualizar los datos de un grupo, incluyendo los sub-grupos incluidos, si existieran.', 'Administrador de la APP'),
    ('Eliminar grupo de figuritas', 'Dar de baja un grupo de figuritas para que no pueda ser asignado a sub-grupos.', 'Administrador de la APP'),
    ('Registrar sub-grupo de figuritas', 'Dar de alta un sub-grupo para permitir la agrupación de figuritas, asignando el grupo correspondiente.', 'Administrador de la APP'),
    ('Modificar sub-grupo de figuritas', 'Actualizar los datos de un sub-grupo permitiendo modificar el grupo asociado.', 'Administrador de la APP'),
    ('Consultar sub-grupo de figuritas', 'Visualizar los datos de un sub-grupo, incluyendo el grupo al que pertenece y las figuritas que lo conforman, si existieran.', 'Administrador de la APP'),
    ('Eliminar sub-grupo de figuritas', 'Dar de baja un sub-grupo para que no puedan agruparse figuritas bajo este sub-grupo.', 'Administrador de la APP'),
    ('Comprar figuritas', 'Comprar una o más figuritas y realizar el pago correspondiente.', 'Coleccionista<br>AS: Mercado Pago'),
    ('Consultar a chatbot de figuritas', 'Obtener la respuesta a una consulta al chatbot de figuritas.', 'Coleccionista'),
    ('Comprar figuritas al chatbot', 'Comprar una o más figuritas y realizar el pago correspondiente utilizando el chatbot de figuritas.', 'Coleccionista<br>AS: Mercado Pago'),
]

FIG_RNF = [
    ('1', 'Aplicación de Tecnología Web', 'Se requiere una aplicación web que permita la administración del producto y la visualización de información relacionada a los intercambios de figuritas.', 'Sí',
     'Restricción técnica de implementación ya que requiere la utilización de un lenguaje de desarrollo web que permita la visualización de grandes cantidades de datos, minimizando el procesamiento del lado del cliente para evitar problemas de performance. Dicha aplicación deberá desplegarse en un servidor virtual AWS (tanto la capa web como la de aplicación).'),
    ('2', 'Visualización de densidad de coleccionistas en Google Maps', 'Se quiere utilizar Google Maps como herramienta de visualización de los diferentes países, ubicando a cada coleccionista por país para conocer la densidad de coleccionistas.', 'Sí',
     'Requerimiento de interfaz de software que utilizará una librería que ofrece Google para mostrar visualizaciones en mapas de los coleccionistas de acuerdo a su país, desde la aplicación web. Esta librería provista por Google se comunicará con la API de Google Maps para obtener las ubicaciones.'),
    ('3', 'Sitio Web', 'Se debe contar con un sitio web para la venta de figuritas.', 'Sí',
     'Restricción técnica de implementación ya que se definió utilizar el framework web provisto por Google Sites, que se utiliza para desarrollar productos web de forma rápida y sencilla.'),
    ('4', 'Comunicación con Mercado Pago', 'El cobro por la venta de figuritas se realiza a través de Mercado Pago.', 'Sí',
     'Requerimiento de interfaz de software que requiere crear un componente que conecte el sitio web de venta y los chatbots, el del sitio web y el de la App, con una API que ofrece MercadoPago, para gestionar el pago. Dicha comunicación debe manejarse de forma unificada desde los tres puntos de acceso mencionados anteriormente para realizar el pago.'),
    ('5', 'Access Token de Mercado Pago', 'Para garantizar una autenticación de usuario segura, se decidió utilizar la API de Mercado Pago, de tal forma de asegurar la validez del usuario que está realizando la transacción.', 'Sí',
     'Restricción de seguridad lógica que debe asegurar la generación y envío de un access token (token de acceso). Deberá desarrollarse un componente que utilizará los servicios de la API de MercadoPago para validar el usuario que realiza la transacción. Dicho Access Token deberá estar en parte ofuscado para evitar posibles fraudes.'),
    ('6', 'Sesiones de usuario con cuenta de Google', 'Para realizar el login en el sitio web de venta de figuritas y en la app de figuritas, el sistema debe permitir hacerlo a través de una cuenta Google. La sesión se gestiona de forma centralizada, por lo que al cerrarse desde una aplicación, automáticamente se deberá cerrar de todas las aplicaciones en las cuales el usuario esté logueado.', 'Sí',
     'Requerimiento de interfaz de software que se resolverá desarrollando una interfaz para acceder a los servicios de una API provista por Google para realizar la autenticación de Google. Dicho servicio centraliza las sesiones, asegurando que solo exista una sesión del usuario activa en un momento dado.'),
    ('7', 'App Mobile Intercambio de Figuritas', 'Se requiere el desarrollo de una APP mobile para el intercambio de figuritas.', 'Sí',
     'Restricción técnica de implementación que implica la selección de un lenguaje de programación mobile, compatible con la base de datos virtualizada en la nube de donde se obtendrá la información a visualizar en la aplicación web para consulta de información resumida.'),
    ('8', 'Chatbot Web Responsive', 'Se requiere el desarrollo de un chatbot que sea factible de ser publicado sobre el sitio web de venta de figuritas.', 'Sí',
     'Restricción técnica de implementación que implica el desarrollo de componentes utilizando un lenguaje web, para que pueda embeberse en un sitio web, adaptable al tamaño de la pantalla y que sea compatible con una versión mobile.'),
    ('9', 'App Mobile de Chatbot', 'Debe existir una versión mobile del chatbot que se mantenga sincronizado con la versión embebida y las transacciones realizadas desde el sitio web.', 'Sí',
     'Restricción técnica de implementación que implica la selección de un lenguaje de programación mobile, con una solución arquitectónica capaz de acceder y enviar información a los servidores en la nube, manteniendo la información actualizada sin importar si se utiliza la versión mobile o web del chatbot.'),
    ('10', 'Avatar 3D para el chatbot', 'El chatbot en sus 2 versiones, debe contar con un avatar en 3D que se mueva cuando se está utilizando, simulando que escucha y responde hablando.', 'Sí',
     'Se debe definir la herramienta de animación a utilizar para generar el avatar, y los eventos que genera cada comportamiento de movimiento del avatar. Se incorporará una librería de terceros que resuelva la generación de la animación del avatar.'),
    ('11', 'Base de datos', 'La base de datos debe correr en un servidor AWS en la nube.', 'Sí',
     'Restricción técnica de implementación ya que se debe asegurar que las comunicaciones entre el servidor de aplicaciones y la base de datos sea performante y segura, siendo transparente para el usuario que se está utilizando una base de datos en la nube.'),
]


def cu_figuritas():
    A = {'adm': (78, 250, 'Administrador\nde la APP'), 'col': (560, 150, 'Coleccionista'), 'usu': (560, 300, 'Usuario'),
         'gmaps': (78, 430, 'Google Maps', True), 'google': (300, 520, 'Google', True), 'mp': (935, 250, 'Mercado\nPago', True)}
    C = {'rg': (285, 40, 'Registrar grupo\nde figuritas', 150), 'mg': (285, 95, 'Modificar grupo\nde figuritas', 150),
         'cg': (285, 150, 'Consultar grupo\nde figuritas', 150), 'eg': (285, 205, 'Eliminar grupo\nde figuritas', 150),
         'mapa': (335, 322, 'Generar mapa de densidad\nde Coleccionistas por país', 196),
         'inf': (335, 430, 'Generar informe de\nfiguritas faltantes y\nmás intercambiadas', 170),
         'inter': (775, 50, 'Generar intercambio\nde figuritas', 160), 'ischat': (775, 130, 'Iniciar sesión en\nChatbot Mobile', 150),
         'comp': (775, 210, 'Comprar figuritas', 150), 'compchat': (775, 290, 'Comprar figuritas\nal chatbot', 150),
         'isweb': (560, 450, 'Iniciar sesión\nen Sitio Web', 150), 'cerrar': (775, 400, 'Cerrar sesión', 130)}
    R = [('adm', x, 'a') for x in ('rg', 'mg', 'cg', 'eg', 'mapa', 'inf')] + [('col', x, 'a') for x in ('inter', 'ischat', 'comp', 'compchat')]
    R += [('adm', 'usu', 'g'), ('col', 'usu', 'g'), ('usu', 'isweb', 'a'), ('usu', 'cerrar', 'a'), ('isweb', 'google', 'a'),
          ('mapa', 'gmaps', 'a'), ('comp', 'mp', 'a'), ('compchat', 'mp', 'a'), ('ischat', 'mp', 'a')]
    return casos_de_uso(A, C, R, 1000, 580)


def diseno_figuritas():
    E = [dict(id='pres', tipo='capa', x=6, y=6, w=1088, h=150, titulo='Capa de Presentación'),
         dict(id='PresWeb', tipo='sub', x=16, y=30, w=258, titulo='PresentacionWebAdmin', cols=2,
              items=['PresWebGrupos', 'PresWebSubGrupos', 'PresWebUsuarios', 'PresWebReportes', 'PresWebMapa']),
         dict(id='SitioWeb', tipo='sub', x=290, y=30, w=236, titulo='SitioWebVentas', est='«subsistema» Google Sites',
              items=['PresWebCompra', 'PresWebChatbot']),
         dict(id='AppFig', tipo='sub', x=542, y=30, w=262, titulo='AppMobileFiguritas', cols=2,
              items=['PresMobileFiguritas', 'PresMobileIntercambio', 'PresMobileLogin', ('LectorQR', 'int')]),
         dict(id='AppChat', tipo='sub', x=820, y=30, w=264, titulo='AppMobileChatbot', cols=1,
              items=['PresMobileChatbot', 'PresAvatar3D']),
         dict(id='neg', tipo='capa', x=6, y=200, w=1088, h=290, titulo='Capa de Lógica de Negocio'),
         dict(id='Reportes', tipo='sub', x=16, y=250, w=165, titulo='Reportes', items=['GeneradorReportes', 'GeneradorMapa']),
         dict(id='Usuarios', tipo='sub', x=191, y=250, w=165, titulo='GestionDeUsuarios', items=['Usuario', 'Sesion', 'Permiso']),
         dict(id='Figuritas', tipo='sub', x=366, y=250, w=190, titulo='GestionDeFiguritas', cols=2,
              items=['Grupo', 'SubGrupo', 'Figurita', 'Album']),
         dict(id='Intercambios', tipo='sub', x=566, y=250, w=160, titulo='GestionDeIntercambios', items=['Intercambio', 'GeneradorQR']),
         dict(id='Ventas', tipo='sub', x=736, y=250, w=170, titulo='GestionDeVentas', items=['Venta', 'DetalleVenta', 'Cobro']),
         dict(id='Chatbot', tipo='sub', x=916, y=250, w=168, titulo='Chatbot', items=['MotorChatbot', 'ControladorAvatar']),
         dict(id='Interfaces', tipo='sub', x=16, y=400, w=1068, titulo='Interfaces', cols=4,
              items=['InterfazGoogleMaps', 'InterfazGoogleAuth', 'InterfazMercadoPago', 'LibreriaAvatar3D']),
         dict(id='perc', tipo='capa', x=6, y=520, w=1088, h=78, titulo='Capa de Persistencia'),
         dict(id='Persistencia', tipo='sub', x=430, y=538, w=240, titulo='Persistencia', items=['Persistencia']),
         dict(id='datc', tipo='capa', x=6, y=622, w=1088, h=66, titulo='Capa de Datos'),
         dict(id='BD', tipo='bd', x=500, y=636, w=100, h=44, titulo='BD Figuritas\n(AWS)')]
    I = [('Usuarios', 'arriba', .5, 'IUsuario'), ('Figuritas', 'arriba', .5, 'IFigurita'), ('Intercambios', 'arriba', .5, 'IIntercambio'),
         ('Ventas', 'arriba', .5, 'IVenta'), ('Chatbot', 'arriba', .5, 'IChatbot'), ('Reportes', 'arriba', .5, 'IReporte'),
         ('Interfaces', 'arriba', .33, 'IAutenticacionGoogle'), ('Interfaces', 'arriba', .045, 'IGoogleMaps'),
         ('Interfaces', 'arriba', .62, 'IMercadoPago'), ('Interfaces', 'arriba', .93, 'IAvatar3D'),
         ('Persistencia', 'arriba', .25, 'IMaterializar'), ('Persistencia', 'arriba', .7, 'IDesmaterializar')]
    C = [('PresWeb', 'i:IUsuario', 'dep'), ('PresWeb', 'i:IFigurita', 'dep'), ('PresWeb', 'i:IReporte', 'dep'),
         ('SitioWeb', 'i:IVenta', 'dep'), ('SitioWeb', 'i:IChatbot', 'dep'), ('AppFig', 'i:IIntercambio', 'dep'), ('AppFig', 'i:IFigurita', 'dep'),
         ('AppChat', 'i:IChatbot', 'dep'), ('Usuarios', 'i:IAutenticacionGoogle', 'dep'), ('Reportes', 'i:IGoogleMaps', 'dep'),
         ('Ventas', 'i:IMercadoPago', 'dep'), ('Chatbot', 'i:IAvatar3D', 'dep'), ('neg', 'i:IMaterializar', 'dep'), ('neg', 'i:IDesmaterializar', 'dep'),
         ('Persistencia', 'BD', 'dep')]
    return componentes(E, 1100, 694, C, I)


def despliegue_figuritas():
    E = [dict(id='pcadm', tipo='nodo', x=10, y=10, w=190, titulo='PC del Administrador', items=[('«executable» Navegador', 'exe')]),
         dict(id='pccol', tipo='nodo', x=565, y=10, w=195, titulo='PC o celular del Coleccionista', items=[('«executable» Navegador', 'exe')]),
         dict(id='cel', tipo='nodo', x=215, y=10, w=330, titulo='Smartphone Android / iOS', cols=2,
              items=['PresMobileFiguritas', 'PresMobileIntercambio', 'PresMobileLogin', ('LectorQR', 'int'), 'PresMobileChatbot', 'PresAvatar3D']),
         dict(id='sites', tipo='nodo', x=780, y=10, w=300, est='«server»', titulo='Servidor de Google Sites', items=['PresWebCompra', 'PresWebChatbot']),
         dict(id='aws', tipo='nodo', x=10, y=230, w=760, est='«server»', titulo='Servidor virtual AWS (escala solo)', cols=4,
              items=[('«executable» ServidorWeb', 'exe'), 'PresWebGrupos', 'PresWebSubGrupos', 'PresWebUsuarios', 'PresWebReportes', 'PresWebMapa',
                     ('GestionDeUsuarios', 'ent'), ('GestionDeFiguritas', 'ent'), ('GestionDeIntercambios', 'ent'), ('GestionDeVentas', 'ent'),
                     ('Chatbot', 'ent'), ('Reportes', 'ent'), 'InterfazGoogleAuth', 'InterfazGoogleMaps', 'InterfazMercadoPago', 'LibreriaAvatar3D',
                     'Persistencia']),
         dict(id='bdn', tipo='nodo', x=250, y=470, w=280, h=100, est='«server»', titulo='Servidor de Base de Datos AWS'),
         dict(id='BD', tipo='bd', x=340, y=522, w=100, h=42, titulo='BD Figuritas'),
         dict(id='google', tipo='nodo', x=820, y=230, w=260, est='«server»', titulo='Servidor de Google', items=[('ServicioAutenticacion', 'ext')]),
         dict(id='maps', tipo='nodo', x=820, y=340, w=260, est='«server»', titulo='Servidor de Google Maps', items=[('APIGoogleMaps', 'ext')]),
         dict(id='mp', tipo='nodo', x=820, y=450, w=260, est='«server»', titulo='Servidor de Mercado Pago', items=[('APIMercadoPago', 'ext')])]
    C = [('pcadm', 'aws', 'linea', 'HTTPS'), ('pccol', 'sites', 'linea', 'HTTPS'), ('cel', 'aws', 'linea', 'HTTPS / REST'),
         ('sites', 'aws', 'linea', 'HTTPS / REST'), ('aws', 'google', 'linea', 'HTTPS'), ('aws', 'maps', 'linea', 'HTTPS'),
         ('aws', 'mp', 'linea', 'HTTPS'), ('aws', 'bdn', 'linea', 'TCP/IP')]
    return componentes(E, 1090, 580, C)



# ═════════════════════════ Tipo parcial 2025 · Consultorio de Salud Mental (microservicios) ═════════════════════════
def cu_consultorio():
    A = {'enc': (88, 300, 'Encargado\nde personal'), 'usu': (560, 300, 'Usuario'), 'pac': (560, 88, 'Paciente'),
         'sec': (560, 520, 'Secretaria'), 'correo': (935, 195, 'Servidor\nde Correo', True), 'recap': (935, 292, 'reCAPTCHA\nGoogle', True),
         'oauth': (935, 398, 'Autenticación\nGoogle', True), 'qr': (935, 520, 'Lector QR', True), 'sms': (290, 600, 'Servidor SMS', True)}
    C = {'c34': (290, 36, '34. Registrar la definición de\nagenda de un profesional', 214), 'c35': (290, 94, '35. Modificar la definición de\nagenda de un profesional', 214),
         'c36': (290, 152, '36. Consultar la definición de\nagenda de un profesional', 214), 'c37': (290, 210, '37. Eliminar la definición de\nagenda de un profesional', 214),
         'c4': (290, 262, '4. Generar agenda\nde profesional', 160), 'c28': (290, 362, '28. Generar estadística\nde turnos por estado', 186),
         'c3': (290, 465, '3. Registrar aceptación\nde solicitud de ausencia\nde profesional', 190),
         'c2': (760, 66, '2. Solicitar turno', 150), 'c10': (760, 178, '10. Solicitar confirmación\nde turnos', 184),
         'c16': (760, 300, '16. Iniciar sesión', 150), 'c14': (760, 520, '14. Registrar asistencia\nde paciente', 176)}
    R = [('enc', x, 'a') for x in ('c34', 'c35', 'c36', 'c37', 'c4', 'c28', 'c3')]
    R += [('enc', 'usu', 'g'), ('pac', 'usu', 'g'), ('sec', 'usu', 'g'), ('usu', 'c16', 'a'), ('pac', 'c2', 'a'), ('sec', 'c14', 'a'),
          ('c2', 'correo', 'a'), ('c10', 'correo', 'a'), ('c3', 'correo', 'a'), ('c3', 'sms', 'a'), ('c16', 'recap', 'a'), ('c16', 'oauth', 'a'), ('c14', 'qr', 'a')]
    return casos_de_uso(A, C, R, 1000, 650)


MS = [('Turnos', 'BD Turnos'), ('Agendas', 'BD Agendas'), ('Profesionales', 'BD\nProfesionales'), ('Pacientes', 'BD Pacientes'),
      ('Usuarios', 'BD Usuarios'), ('Ausencias', 'BD Ausencias'), ('Informes', 'BD Informes')]
INTEG = ['ServicioNotificacionCorreo', 'ServicioNotificacionSMS', 'ServicioIntegracionReCAPTCHA', 'ServicioIntegracionOAuth']


def global_consultorio():
    E = [dict(id='uipac', tipo='sub', x=10, y=120, w=170, h=46, titulo='WebUIPacientes'),
         dict(id='uicon', tipo='sub', x=10, y=242, w=170, h=46, titulo='WebUIConsultorio'),
         dict(id='gwpac', tipo='gw', x=225, y=128, w=200, titulo='PacientesAPIGateway'),
         dict(id='gwcon', tipo='gw', x=225, y=250, w=200, titulo='ConsultorioAPIGateway'),
         dict(id='ext', tipo='grupo', x=10, y=430, w=180, titulo='Externos',
              items=[('ServidorCorreo', 'ext'), ('ServidorSMS', 'ext'), ('APIreCAPTCHA', 'ext'), ('APIOAuthGoogle', 'ext')]),
         dict(id='gwpub', tipo='gw', x=240, y=505, w=185, titulo='PublicAPIGateway')]
    for i, (n, bd) in enumerate(MS):
        E.append(dict(id=n, tipo='ms', x=520, y=8 + i * 56, w=290, h=46, titulo='Servicio' + n, bd=bd))
    for i, n in enumerate(INTEG):
        E.append(dict(id=n, tipo='ms', x=520, y=412 + i * 50, w=232, h=42, titulo=n))
    C = [('uipac', 'gwpac', 'nav'), ('uicon', 'gwcon', 'nav'), ('ext', 'gwpub', 'nav')]
    C += [('gwpac', n, 'nav') for n in ('Turnos', 'Agendas', 'Profesionales', 'Pacientes', 'Usuarios')]
    C += [('gwcon', n, 'nav') for n, _ in MS]
    C += [('gwpub', n, 'nav') for n in INTEG]
    return componentes(E, 820, 615, C)


def detallado_consultorio():
    E = [dict(id='uipac', tipo='sub', x=10, y=10, w=300, titulo='WebUIPacientes', cols=2,
              items=['PresWebSolicitarTurno', 'PresWebConfirmarTurno', 'PresWebLiberarTurno', 'PresWebLogin']),
         dict(id='uicon', tipo='sub', x=325, y=10, w=455, titulo='WebUIConsultorio', cols=3,
              items=['PresWebDefinicionAgenda', 'PresWebGenerarAgenda', 'PresWebAusencias', 'PresWebAsistencia', 'PresWebInformes', 'PresWebLogin']),
         dict(id='gwpac', tipo='gw', x=800, y=10, w=290, titulo='PacientesAPIGateway'),
         dict(id='gwcon', tipo='gw', x=800, y=48, w=290, titulo='ConsultorioAPIGateway'),
         dict(id='gwpub', tipo='gw', x=800, y=86, w=290, titulo='PublicAPIGateway')]
    comps = {'Turnos': ['Turno', 'CambioEstadoTurno', 'EstadoTurno', 'PersistenciaTurnos'],
             'Agendas': ['DefinicionAgenda', 'Agenda', 'GeneradorAgenda', 'PersistenciaAgendas'],
             'Profesionales': ['Profesional', 'Servicio', 'PersistenciaProfesionales'],
             'Pacientes': ['Paciente', 'ObraSocial', 'PersistenciaPacientes'],
             'Ausencias': ['SolicitudAusencia', 'MotivoCancelacion', 'PersistenciaAusencias'],
             'Informes': ['GeneradorInformes', 'GeneradorEstadisticas', 'PersistenciaInformes'],
             'Usuarios': ['Usuario', 'Sesion', 'Perfil', 'PersistenciaUsuarios']}
    I = []
    for i, (n, bd) in enumerate(MS):
        x = 10 + (i % 4) * 272; y = 160 if i < 4 else 350
        E.append(dict(id=n, tipo='ms', x=x, y=y, w=268, h=143, titulo='Servicio' + n, bd=bd, items=comps[n]))
        I.append((n, 'arriba', .5, f'I{n}RestAPI'))
    integ = {'ServicioNotificacionCorreo': ['GeneradorCorreo', 'InterfazServidorCorreo'], 'ServicioNotificacionSMS': ['GeneradorSMS', 'InterfazServidorSMS'],
             'ServicioIntegracionReCAPTCHA': ['InterfazReCAPTCHA'], 'ServicioIntegracionOAuth': ['LibreriaOAuth2Google']}
    for i, n in enumerate(INTEG):
        E.append(dict(id=n, tipo='ms', x=10 + i * 272, y=548, w=262, h=88, titulo=n, items=integ[n]))
        I.append((n, 'arriba', .5, 'I' + n.replace('Servicio', '') + 'API'))
    I.append(('uipac', 'abajo', .5, 'IPacientesAPI')); I.append(('uicon', 'abajo', .5, 'IConsultorioAPI'))
    E.append(dict(id='nota', tipo='grupo', x=830, y=385, w=260, h=86, titulo='Nota'))
    C = []
    s = componentes(E, 1100, 642, C, I)
    nota = ("<text x='840' y='423' font-size='8.4' fill='#334155'>Las flechas de los gateways a cada</text>"
            "<text x='840' y='435' font-size='8.4' fill='#334155'>servicio son las de la vista global.</text>"
            "<text x='840' y='451' font-size='8.4' fill='#334155'>Cada servicio expone su RestAPI y</text>"
            "<text x='840' y='463' font-size='8.4' fill='#334155'>tiene su propia base de datos.</text>")
    return s.replace('</svg>', nota + '</svg>')


def despliegue_consultorio():
    E = [dict(id='pcpac', tipo='nodo', x=10, y=10, w=210, titulo='PC o celular del Paciente', items=[('«executable» Navegador', 'exe')]),
         dict(id='pccon', tipo='nodo', x=240, y=10, w=210, titulo='PC del consultorio', items=[('«executable» Navegador', 'exe')]),
         dict(id='qr', tipo='nodo', x=470, y=10, w=150, titulo='Lector QR'),
         dict(id='host', tipo='nodo', x=10, y=170, w=760, est='«server»', titulo='Host en la nube (Multiple Services per Host)', cols=4,
              items=[('«executable» ServidorWeb', 'exe'), ('«artifact» CertificadoSSL', 'exe'), ('WebUIPacientes', 'pres'), ('WebUIConsultorio', 'pres'),
                     'PacientesAPIGateway', 'ConsultorioAPIGateway', 'PublicAPIGateway', ('ServicioTurnos', 'ent'),
                     ('ServicioAgendas', 'ent'), ('ServicioProfesionales', 'ent'), ('ServicioPacientes', 'ent'), ('ServicioAusencias', 'ent'),
                     ('ServicioInformes', 'ent'), ('ServicioUsuarios', 'ent'), ('ServicioNotificacionCorreo', 'int'), ('ServicioNotificacionSMS', 'int'),
                     ('ServicioIntegracionReCAPTCHA', 'int'), ('ServicioIntegracionOAuth', 'int'),
                     ('«BD» Turnos', 'per'), ('«BD» Agendas', 'per'), ('«BD» Ausencias', 'per'), ('«BD» Informes', 'per'), ('«BD» Usuarios', 'per')]),
         dict(id='bd1', tipo='nodo', x=60, y=440, w=260, h=100, est='«server»', titulo='Servidor de BD en la nube'),
         dict(id='bd2', tipo='nodo', x=430, y=440, w=260, h=100, est='«server»', titulo='Servidor de BD espejo (nube)'),
         dict(id='p1', tipo='bd', x=75, y=488, w=105, h=44, titulo='BD Pacientes'), dict(id='q1', tipo='bd', x=195, y=488, w=105, h=44, titulo='BD\nProfesionales'),
         dict(id='p2', tipo='bd', x=445, y=488, w=105, h=44, titulo='BD Pacientes'), dict(id='q2', tipo='bd', x=565, y=488, w=105, h=44, titulo='BD\nProfesionales'),
         dict(id='correo', tipo='nodo', x=820, y=170, w=270, est='«server»', titulo='Servidor de Correo', items=[('ServidorCorreo', 'ext')]),
         dict(id='sms', tipo='nodo', x=820, y=280, w=270, est='«server»', titulo='Servidor SMS', items=[('ServidorSMS', 'ext')]),
         dict(id='google', tipo='nodo', x=820, y=390, w=270, est='«server»', titulo='Servidores de Google', items=[('APIreCAPTCHA', 'ext'), ('APIOAuth2', 'ext')])]
    C = [('pcpac', 'host', 'linea', 'HTTPS'), ('pccon', 'host', 'linea', 'HTTPS'), ('qr', 'pccon', 'linea', 'USB'),
         ('host', 'correo', 'linea', 'SMTP'), ('host', 'sms', 'linea', 'HTTPS'), ('host', 'google', 'linea', 'HTTPS'),
         ('host', 'bd1', 'linea', 'TCP/IP'), ('host', 'bd2', 'linea', 'TCP/IP'), ('bd1', 'bd2', 'linea', 'réplica')]
    return componentes(E, 1100, 548, C)


# ───────────────────────── Respuestas del teórico (se usan también en el preguntero) ─────────────────────────
R_CS = ('<p><b>a) Características.</b> El sistema se organiza como un conjunto de <b>servicios provistos por servidores</b> y un conjunto de <b>clientes</b> que los usan. '
        'El cliente es siempre el que <b>inicia la comunicación</b> (pedido–respuesta, sincrónica); el servidor espera pedidos y no conoce a los clientes de antemano. '
        'Cliente y servidor pueden estar en equipos distintos, en la red local o por Internet, y evolucionar a ritmos distintos (otros equipos, otras tecnologías). '
        'Centraliza datos y reglas en el servidor (integridad, seguridad, administración) y, como los servidores se pueden replicar, sirve cuando hay muchos clientes o mucha carga. '
        'Necesita una conexión activa mientras se trabaja y el servidor es un punto crítico: si se cae o se satura, afecta a todos.</p>'
        '<p><b>b) Variantes</b> (en software se habla de <i>capas</i>; en hardware, de <i>niveles</i>):</p>'
        '<table><tr><th>Variante</th><th>Cómo se reparte</th><th>Diferencia</th></tr>'
        '<tr><td>Dos capas (two-tier)</td><td>Cliente con la presentación (y a veces parte de la lógica: <i>cliente pesado</i>) y servidor de base de datos.</td><td>Simple y rápida de armar, pero la lógica queda repartida en cada cliente: cuesta actualizar y escalar.</td></tr>'
        '<tr><td>Tres capas (three-tier)</td><td>Presentación en el cliente, lógica de negocio en un servidor de aplicaciones y datos en el servidor de base de datos.</td><td>La lógica se separa de la presentación y de los datos: más modular, clientes livianos, cada capa se cambia sin tocar las otras.</td></tr>'
        '<tr><td>N capas (N-tier)</td><td>Se agregan niveles: servidor web, uno o más servidores de aplicaciones, servicios externos, base de datos.</td><td>Cada nivel se escala y administra por separado; a cambio, más comunicación por red (latencia) y más complejidad.</td></tr></table>'
        '<p>Según qué parte viaja por la red, la cátedra también nombra los patrones de <b>presentación remota</b>, <b>lógica dividida</b> y <b>acceso a datos remoto</b>.</p>')

R_RNF = ('<p>Los RNF son los que más mueven la arquitectura, porque la funcionalidad se puede lograr de muchas formas pero las cualidades no. Si uno es crítico, condiciona el estilo y la granularidad de los componentes:</p>'
         '<table><tr><th>RNF</th><th>Impacto arquitectónico si es crítico</th></tr>'
         '<tr><td>Desempeño (performance)</td><td>Agrupar las operaciones críticas en pocos componentes de <b>granularidad gruesa</b>, desplegados juntos, para minimizar la comunicación entre ellos (cada llamada por red suma latencia). Caché y procesamiento del lado del servidor.</td></tr>'
         '<tr><td>Disponibilidad</td><td>Incluir <b>componentes redundantes</b> (servidores replicados, bases espejadas, balanceo de carga) para no tener un punto único de falla y poder reemplazar o actualizar partes sin cortar el servicio. Favorece arquitecturas distribuidas o de microservicios: si un servicio falla, los demás siguen.</td></tr>'
         '<tr><td>Seguridad</td><td>Arquitectura <b>en capas</b> con los recursos más críticos en las capas internas y validaciones en cada capa; autenticación centralizada, comunicación cifrada.</td></tr>'
         '<tr><td>Mantenibilidad</td><td>Componentes de <b>granularidad fina</b>, autocontenidos y fáciles de cambiar; separar productores de consumidores de datos y evitar estructuras de datos compartidas.</td></tr>'
         '<tr><td>Protección (safety)</td><td>Concentrar las operaciones relacionadas con la protección en un solo componente o en pocos, para reducir el costo y la complejidad de validarlas.</td></tr></table>'
         '<p>Con dos alcanza en el parcial; elegí los que puedas explicar con el impacto. Ojo con los conflictos: performance pide pocos componentes grandes y mantenibilidad, muchos chicos.</p>')

R_MONO = ('<p><b>Monolítica:</b> toda la aplicación (presentación, lógica y acceso a datos) se construye y se despliega como <b>una sola unidad</b>: comparte código, proceso, memoria e infraestructura, y en general una sola base de datos. '
          'Es fácil de desarrollar, probar y desplegar al principio, y la comunicación interna es rápida (llamadas locales). Pero cuando crece se vuelve difícil de entender y de cambiar (tiende al <i>big ball of mud</i>), '
          'cualquier cambio obliga a volver a desplegar todo, se escala replicando la aplicación entera, una falla puede tirar todo el sistema y queda atada a una tecnología.</p>'
          '<p><b>Microservicios:</b> la aplicación se arma con <b>servicios chicos e independientes</b>, organizados alrededor de capacidades de negocio, cada uno con su propia base de datos, que se comunican por la red (APIs REST o mensajes) y se despliegan, escalan y cambian por separado.</p>'
          '<table><tr><th>Aspecto</th><th>Monolítica</th><th>Microservicios</th></tr>'
          '<tr><td>Implementación</td><td>Fácil al comienzo; se complica al crecer</td><td>Difícil: muchos servicios, red, consistencia</td></tr>'
          '<tr><td>Despliegue</td><td>Todo junto: un cambio, despliegue completo</td><td>Independiente por servicio</td></tr>'
          '<tr><td>Escalabilidad</td><td>Se replica todo (vertical u horizontal)</td><td>Se escala solo el servicio que lo necesita</td></tr>'
          '<tr><td>Fallas</td><td>Una falla puede afectar a toda la aplicación</td><td>Aisladas: el resto sigue funcionando</td></tr>'
          '<tr><td>Datos</td><td>Una base compartida, transacciones locales</td><td>Una base por servicio, consistencia eventual</td></tr>'
          '<tr><td>Tecnología y equipos</td><td>Una sola tecnología; administración centralizada</td><td>Cada servicio elige; gobierno descentralizado, equipo maduro</td></tr>'
          '<tr><td>Orientación al negocio</td><td>Leve: se parte por capas técnicas</td><td>Sí: un servicio por capacidad de negocio</td></tr></table>')

R_GORTON = ('<p>Ian Gorton propone un proceso de <b>tres pasos iterativos</b> (si la validación falla, se vuelve a los anteriores):</p>'
            '<ol><li><b>Determinar los requerimientos arquitectónicos.</b> Identificar los requerimientos <b>significativos</b> para la arquitectura: sobre todo los no funcionales y las restricciones (que el análisis no tuvo en cuenta) y los funcionales que impactan en la estructura. '
            '<b>Priorizarlos</b>: alta (la arquitectura tiene que soportarlo), media (en algún release) y baja (deseable, no guía el diseño). Detectar los <b>conflictos</b> entre ellos y resolver los compromisos.</li>'
            '<li><b>Diseño arquitectónico.</b> <b>Elegir el framework de arquitectura</b>: los estilos y patrones que, como soluciones probadas, satisfacen los requerimientos priorizados. '
            'Después <b>distribuir los componentes</b>: identificar los componentes principales, las interfaces o servicios que soporta cada uno, sus responsabilidades, las dependencias entre ellos y las particiones candidatas a distribuirse en distintos servidores. '
            'El resultado se documenta con <b>vistas arquitectónicas</b>.</li>'
            '<li><b>Validación.</b> Como la arquitectura no se puede ejecutar, se evalúa con <b>escenarios</b> (para cada atributo de calidad, un estímulo y la respuesta esperada de la arquitectura) y con <b>prototipos</b> (prueba de concepto para ver si es factible y prueba de tecnología para ver si una herramienta cumple). '
            'Sirve para encontrar fallas, riesgos y debilidades antes de construir.</li></ol>')

FIG_TEO = [
    ('1', '15', 'Dado el estilo arquitectónico Cliente-Servidor (C/S), se pide al estudiante que: a) Describa las características de este estilo arquitectónico. b) Mencione las variaciones que tiene el estilo C/S, destacando las diferencias entre cada variante.', R_CS),
    ('2', '15', 'Los requerimientos no funcionales (RNF) impactan en la elección de la arquitectura. Mencione dos RNF (genéricos, no casos concretos) y explique cómo impacta en el diseño de la arquitectura el hecho de considerar crítico ese RNF (tabla Requerimiento No Funcional | Impacto Arquitectónico).', R_RNF),
    ('3', '15', 'Explique las características de las arquitecturas monolíticas y distíngalas de las arquitecturas de microservicios.', R_MONO),
    ('4 (obligatoria)', '10', '¿Cuáles son las actividades del Proceso de Diseño de la Arquitectura de Software que propone el autor Ian Gorton? Explique en qué consiste cada una.', R_GORTON),
]

FIG_JUST = [
    ('Registrar, Modificar, Consultar y Eliminar grupo de figuritas',
     'ABMC representativo: resuelve el acceso a la base de datos, el diseño de las pantallas de la aplicación web y los algoritmos de alta, baja, modificación y consulta, y define la arquitectura del resto de los ABMC (sub-grupos, usuarios). '
     'Vinculado al RNF 1 (aplicación web de administración) y al RNF 11 (base de datos en AWS).'),
    ('Generar intercambio de figuritas',
     'Transacción mobile compleja y central del producto: lee el código QR, identifica al coleccionista que lo generó, calcula qué figuritas se pueden entregar y recibir, actualiza los dos álbumes y deja el intercambio registrado y visible para los dos. '
     'Resuelve el RNF 7 (app mobile de intercambio) y usa la base en la nube (RNF 11).'),
    ('Iniciar sesión en Sitio Web',
     'Resuelve el manejo de sesión con cuenta de Google y la validación de permisos (si es Coleccionista o Administrador y a qué aplicaciones accede). Resuelve el RNF 6 con la API de autenticación de Google (actor secundario).'),
    ('Cerrar sesión', 'La sesión es centralizada: al cerrarla en una aplicación se cierra en todas en las que el usuario esté logueado. Completa el RNF 6.'),
    ('Generar mapa de densidad de Coleccionistas por país',
     'Reporte con integración: usa la librería que ofrece Google y que se comunica con la API de Google Maps (actor secundario). Resuelve el RNF 2 y, como es un reporte de la aplicación web, el RNF 1 (procesar del lado del servidor para no afectar la performance del cliente).'),
    ('Generar informe de figuritas faltantes y más intercambiadas',
     'Reporte representativo: consultas sobre mucho volumen de datos (todos los países y a nivel mundial), tiempos de respuesta y formas de visualización. Define cómo se resuelven los demás reportes (intercambios por país, coleccionistas que completaron el álbum). RNF 1.'),
    ('Comprar figuritas',
     'Transacción web del sitio de ventas hecho con Google Sites, con cobro por Mercado Pago (actor secundario). Resuelve el RNF 3 (sitio en Google Sites), el RNF 4 (comunicación unificada con Mercado Pago) y el RNF 5 (access token en parte ofuscado).'),
    ('Comprar figuritas al chatbot',
     'Resuelve el chatbot web responsive embebido en el sitio (RNF 8), el avatar 3D con una librería de terceros (RNF 10) y el mismo cobro por Mercado Pago (RNF 4 y 5) desde otro punto de acceso.'),
    ('Iniciar sesión en Chatbot Mobile',
     'Resuelve la app mobile del chatbot, sincronizada con la versión web (RNF 9), y la asociación de la cuenta de Mercado Pago para comprar (RNF 4 y 5).'),
]
FIG_COB = [('1 Aplicación web', 'ABMC de grupos, informes, mapa de densidad'), ('2 Google Maps', 'Generar mapa de densidad'), ('3 Sitio web (Google Sites)', 'Comprar figuritas'),
           ('4 Mercado Pago', 'Comprar figuritas, Comprar al chatbot, Iniciar sesión en Chatbot Mobile'), ('5 Access token', 'Comprar figuritas, Comprar al chatbot'),
           ('6 Sesiones con Google', 'Iniciar sesión en Sitio Web, Cerrar sesión'), ('7 App mobile de intercambio', 'Generar intercambio de figuritas'),
           ('8 Chatbot web responsive', 'Comprar figuritas al chatbot'), ('9 App mobile del chatbot', 'Iniciar sesión en Chatbot Mobile'),
           ('10 Avatar 3D', 'Comprar figuritas al chatbot'), ('11 Base de datos en AWS', 'ABMC de grupos y todas las que guardan datos')]


def cab(sub, tit, info):
    return f'<div class="cab"><small>Diseño de Sistemas de Información · 2º parcial</small><h1>{tit}</h1><p>{sub}</p></div><div class="enun">{info}</div>'


def doc_2023():
    h = cab('Teórico con las respuestas y práctico (vistas arquitectónicas) con una resolución propia', '2º parcial 16/09/2023 · App de figuritas, resuelto',
            '<b class="t">Cómo fue</b><p><b>Teórico (40 puntos):</b> cuatro preguntas; había que contestar tres, incluida la obligatoria. <b>Práctico (60 puntos):</b> las tres vistas arquitectónicas de un caso (funcionalidad 17, diseño 28 y despliegue 15). '
            '«La interpretación de la consigna es parte de lo que se evalúa.» El mismo práctico se tomó en otra comisión con otras preguntas de teoría: están en el preguntero.</p>'
            '<p><b>Resultados de aprendizaje evaluados:</b> distinguir el diseño arquitectónico para priorizarlo; construir vistas arquitectónicas con base en los requerimientos significativos; '
            'modelar arquitecturas con los patrones arquitectónicos disponibles; distinguir las estrategias de diseño de componentes.</p>')
    h += '<h2>Teórico</h2>' + ''.join(f'<div class="preg"><span class="pts">{p} puntos</span><div class="en">{n}. {en}</div>{r}</div>' for n, p, en, r in FIG_TEO)
    h += """<h2>Práctico · Enunciado</h2>
    <p><b>Considerando la situación planteada, se pide al estudiante que desarrolle las siguientes vistas arquitectónicas:</b></p>
    <ol><li><b>Vista Arquitectónica de la Funcionalidad</b>, utilizando un diagrama de casos de uso. Justificar la elección de los casos de uso que incluya en la vista. Para construir esta vista elija los casos de uso que considere en función de los definidos en la lista de casos de uso que tiene disponible. <i>(17 puntos)</i></li>
    <li><b>Vista Arquitectónica del Diseño.</b> Utilizando un diagrama de componentes para modelar los subsistemas, componentes e interfaces relevantes. <i>(28 puntos)</i></li>
    <li><b>Vista Arquitectónica del Despliegue – Nodos y Subsistemas.</b> Utilizando un diagrama de despliegue para modelar la distribución del software (subsistemas y componentes) en los niveles de hardware. <i>(15 puntos)</i></li></ol>
    <h3>Dominio: App para cambiar figuritas del mundial</h3>
    <p><b>Glosario</b></p><ul class="glos">
    <li><b>Intercambio de figuritas:</b> cambio entre dos personas de una o más figuritas. Para realizarlo en la app, el dueño de las figuritas lee un código QR generado por el receptor, y la app muestra las figuritas a intercambiar clasificadas en: <i>Entregar</i> (figuritas que el dueño tiene para intercambiar al receptor) y <i>Recibir</i> (figuritas que el receptor tiene para entregar al dueño).</li>
    <li><b>Receptor de figuritas:</b> quien genera y envía el código QR para un intercambio. <b>Dueño de figuritas:</b> quien lee el código QR para identificar las figuritas a intercambiar.</li>
    <li><b>Sub-grupo de figuritas:</b> agrupación de figuritas que generalmente representa un país.</li>
    <li><b>Google Sites:</b> aplicación en línea, gratuita, de Google para crear páginas web o una intranet de forma sencilla, para compartir información con facilidad.</li>
    <li><b>Access Token:</b> objeto que describe el contexto de seguridad de un proceso: la identidad y los privilegios de la cuenta de usuario. Cuando el usuario inicia sesión y la contraseña se autentica, el sistema genera un token de acceso; contiene información de autorización (no de identidad) y se usa para autenticar y autorizar frente a las APIs.</li>
    <li><b>Ofuscación de código:</b> convierte el código en uno más difícil de comprender para los humanos, para aumentar la seguridad y evitar el acceso a secciones críticas.</li></ul>
    <p><b>Descripción del dominio.</b> La empresa que desarrolló la app de figuritas del mundial decidió hacer mejoras para usarla en próximos mundiales. La app permite a los coleccionistas llevar el control de sus figuritas físicas: cuáles tienen pegadas en el álbum, cuáles les faltan, cuáles tienen repetidas y cuántas veces. Funciona en celulares Android e iOS.</p>
    <p><b>Figuritas en la app.</b> Se ven todas las figuritas del mundial para cada coleccionista, clasificadas por país y por el grupo al que pertenece ese país. La numeración consta de tres letras del sub-grupo y un número único dentro del sub-grupo. En la vista de todas las figuritas se ven agrupadas en sus subgrupos, marcadas las que ya fueron pegadas y, con un número al costado, si están repetidas y cuántas veces. También hay una vista de faltantes y una de repetidas con su cantidad.</p>
    <p><b>Intercambio de figuritas.</b> Los intercambios deben quedar registrados para su consulta. El coleccionista interesado genera un código QR y se lo comparte a otro; al leerlo, la app identifica al que lo envió y las figuritas que se pueden intercambiar (las que le faltan al que lee el código y las que tiene y puede entregar al que lo compartió). En la versión actual, un coleccionista lee el QR, selecciona las figuritas y el otro debe confirmar. <b>En la nueva versión el intercambio lo hará un solo coleccionista y quedará registrado y visible para ambos.</b> Se sigue distinguiendo a las figuritas doradas, que tienen más valor.</p>
    <p><b>Acceso a la aplicación.</b> En la nueva versión los usuarios accederán con su cuenta de Google, indicando el país en el que se encuentran.</p>
    <p><b>Aplicación web para administración.</b> Permitirá a un Administrador de la APP ver información resumida por país: cuántos intercambios hay, cuántos coleccionistas completan el álbum, qué figuritas faltan y cuáles se intercambian más por país y en el mundo. Usará Google Maps para ubicar a cada coleccionista por país y conocer la densidad de coleccionistas.</p>
    <p><b>Sitio web para venta de figuritas.</b> Los Administradores contarán con un sitio de venta de figuritas individuales hecho con Google Sites: los coleccionistas compran hasta 100 figuritas sueltas, eligiendo cuáles y cuántas; se cobra con Mercado Pago. Además, un <b>chatbot web responsive</b> permitirá comprar en una conversación: pregunta qué figuritas quiere, datos para validar al usuario (el mismo que usa en la app) y datos de compra (también Mercado Pago). Tendrá un <b>avatar 3D</b>. También habrá una <b>versión mobile del chatbot</b> para quienes compran seguido: esos coleccionistas tendrán dos apps, la del chatbot y la de figuritas.</p>
    <p><b>Infraestructura.</b> El producto se desplegará en la nube de Amazon (AWS): allí estará la base de datos y, en un servidor virtual cuyo tamaño se extiende dinámicamente, las capas web y de aplicación.</p>
    <p><b>Objetivo del producto:</b> controlar el intercambio de las figuritas en papel de un mundial de fútbol, gestionar la venta y el cobro de figuritas y brindar información relacionada con los intercambios entre coleccionistas. <b>Alcances:</b> administración de figuritas y de grupos y sub-grupos; gestión de intercambio de figuritas; gestión de usuarios coleccionistas; gestión de ventas web; gestión de ventas vía chatbot; gestión de cobros; generación de información sobre los intercambios.</p>
    <p><b>Lista de casos de uso</b> (no son todos los del sistema, pero alcanzan para lo que se pide):</p>"""
    h += tabla(['Caso de uso', 'Breve descripción', 'Actor'], FIG_CU, 'lcu')
    h += '<p><b>Requerimientos no funcionales a considerar</b> (SPA: significativo para la arquitectura):</p>' + tabla(['Nº', 'Nombre', 'Descripción', 'SPA', 'Justificación'], FIG_RNF, 'rnf')
    h += """<h2>Resolución</h2>
    <div class="porque">Una resolución posible, armada como los casos resueltos de la cátedra. Lo que más se evalúa: que cada caso de uso elegido tenga una justificación arquitectónica (no funcional) y que cada RNF significativo quede resuelto por algún caso de uso, algún componente y algún nodo.</div>
    <h3>1 · Vista de funcionalidad: por qué cada caso de uso</h3>
    <p>Se eligen los casos de uso <b>arquitectónicamente significativos</b>: un ABMC representativo, las transacciones más complejas, un reporte representativo y los que resuelven algún RNF (en especial los que tienen actores secundarios, que son sistemas externos). El diagrama está en la hoja siguiente.</p>"""
    h += tabla(['Caso de uso', 'Justificación'], FIG_JUST, 'just')
    h += '<p><b>Control:</b> cada RNF significativo queda cubierto por al menos un caso de uso de la vista.</p>' + tabla(['RNF', 'Lo resuelve'], FIG_COB, 'cob')
    h += hoja('1 · Vista arquitectónica de la funcionalidad', cu_figuritas(),
              '<p>Los actores secundarios (en violeta) son los sistemas externos de los RNF. Coleccionista y Administrador heredan de Usuario los casos de uso de sesión.</p>')
    nota = """<ul><li><b>Layered (en capas):</b> presentación, lógica de negocio, persistencia y datos. Cada capa usa solo a la de abajo y a través de interfaces: los cambios quedan acotados a una capa, las capas se reutilizan y la base en la nube (RNF 11) queda escondida detrás de la persistencia.</li>
    <li><b>N-Tier Cliente/Servidor:</b> la vista de ejecución de esas capas. Clientes livianos (navegador, apps mobile y el sitio de Google Sites) que piden servicios al servidor web y de aplicaciones de AWS, que a su vez usa el servidor de base de datos. Comunicación sincrónica, como piden las compras y los intercambios.</li>
    <li>Dentro de la capa de negocio, los subsistemas se parten <b>por dominio</b> (usuarios, figuritas, intercambios, ventas, chatbot, reportes) y cada sistema externo tiene su <b>componente de interfaz</b> en el subsistema Interfaces (Google, Google Maps, Mercado Pago, librería del avatar). Así el cobro por Mercado Pago es uno solo para el sitio, el chatbot web y la app (RNF 4).</li></ul>
    <p>No hace falta Publish and Subscribe: no hay notificaciones push ni eventos que avisar a muchos. Colores: celeste presentación, rosa lógica, naranja interfaces con sistemas externos, amarillo persistencia; cada subsistema ofrece una interfaz (círculo) y los de arriba dependen de ella (flecha punteada).</p>"""
    h += hoja('2 · Vista arquitectónica del diseño: estilos, subsistemas, componentes e interfaces', diseno_figuritas(), nota, alto=118)
    nota = """<ul><li>Las capas web y de aplicación van en el <b>servidor virtual de AWS que escala solo</b> (RNF 1) y la base en su <b>servidor de base de datos AWS</b> (RNF 11).</li>
    <li>El <b>sitio de ventas y el chatbot web</b> se publican en Google Sites (RNF 3 y 8) y llaman al servidor de AWS para vender y cobrar.</li>
    <li>El <b>smartphone</b> (Android o iOS) lleva las dos apps: la de figuritas, que usa la cámara para leer el QR (RNF 7), y la del chatbot con el avatar (RNF 9 y 10).</li>
    <li>Los sistemas externos (Google, Google Maps, Mercado Pago) se acceden por HTTPS desde los componentes de interfaz del servidor de aplicaciones.</li></ul>"""
    h += hoja('3 · Vista arquitectónica del despliegue: nodos y componentes', despliegue_figuritas(), nota, alto=122)
    return h


# ───────────────────────── Consultorio: enunciado ─────────────────────────
CON_RN = [
    ('Ausencia de un profesional', 'Si un profesional tiene alguna complicación y afecta al menos un turno solicitado u ocupado, deberá cancelarlos y notificar a los pacientes de dichos turnos por SMS, especificando uno de los motivos permitidos para la cancelación. Este trámite lo debe realizar por la página web con su usuario. Si afecta turnos libres, no podrán ser tomados por pacientes y quedarán como no disponibles.'),
    ('Solicitud de turno', 'El paciente puede comunicarse por teléfono o WhatsApp con la secretaria o pedirlo por la página web. Puede comenzar eligiendo el profesional por apellido o seleccionando el servicio; después elige el día y horario de un turno de todos los disponibles y confirma la solicitud.'),
    ('Asistencia del paciente', 'Cuando el paciente asiste le indica a la secretaria su nombre y apellido o muestra su QR para que sea escaneado con un lector y se marque su asistencia automáticamente. Se debe validar que sea el día y cerca del horario del turno.'),
    ('Liberación de turno', 'Un paciente que solicitó un turno y no asistirá puede notificarlo en cualquier momento por la página web (o por teléfono o WhatsApp si lo pidió por ese medio). Solo puede liberar un turno solicitado u ocupado; en ese caso, el turno se libera.'),
    ('Ocupación del turno', 'Tres días antes del turno se envía un correo al paciente para recordarle los detalles y pedirle la confirmación o la no concurrencia. Si confirma, el turno se registra como ocupado; si indica que no podrá asistir, se libera; si no hace nada, el turno no cambia hasta el día del turno, en que se registra como ocupado.'),
    ('Definición del cronograma', 'Por cada profesional se define la duración de los turnos, los días de la semana que atenderá y su hora de inicio y fin. Con el cronograma del mes se construyen todos los turnos. Se hace cada mes; si el profesional no puede asistir uno o más días, los turnos de esos días quedan no disponibles.'),
    ('Evolución del estado', 'Es necesario mantener el historial de los estados de los turnos para luego generar los informes correspondientes.'),
    ('Tolerancia de asistencia', 'Es esencial marcar los turnos como asistidos o no, para el análisis del profesional y de los pacientes. Se consideran solo 30 minutos de tolerancia; si no, el turno se marca como no asistido.'),
    ('Disposición del cronograma del próximo mes', 'Los cronogramas y turnos del mes siguiente pueden estar ya especificados y no mostrados a los pacientes. A la tercera semana del mes se habilita el cronograma del mes siguiente para que los pacientes puedan solicitar turnos.'),
    ('Servicio que brinda un profesional', 'Si un profesional desea cambiar el servicio que brinda, debe notificarse y se cambiará en el sistema. No puede brindar dos o más servicios simultáneamente dentro del consultorio.'),
]
CON_CU = [
    ('1. Registrar no asistencia de turno', 'Liberar un turno indicando que el paciente no asistirá al mismo.', 'AP: Solicitante de turno'),
    ('2. Solicitar turno', 'Solicitar un turno para un profesional de un servicio, eligiendo desde una agenda habilitada.', 'AP: Paciente<br>AS: Servidor de correo'),
    ('3. Registrar aceptación de solicitud de ausencia de profesional', 'Registrar las fechas y/u horas en que el profesional estará ausente y notificar a los pacientes cuyos turnos se vean afectados, si no estaban libres.', 'AP: Encargado de personal<br>AS: Servidor SMS<br>AS: Servidor de correo'),
    ('4. Generar agenda de profesional', 'Generar la agenda de un profesional con los turnos en los que podrá atender en un mes elegido, en función de su definición de agenda.', 'AP: Encargado de personal'),
    ('5. Habilitar agenda de profesionales', 'Habilitar la agenda de los profesionales del mes siguiente, para que los pacientes puedan solicitar turnos.', 'No aplica'),
    ('6. Registrar un profesional', 'Registrar los datos necesarios de un profesional que comenzará a atender en el consultorio.', 'AP: Encargado de personal'),
    ('7. Dar de baja un profesional', 'Eliminar un profesional que dejará de brindar su servicio dentro del consultorio.', 'AP: Encargado de personal'),
    ('8. Modificar profesional', 'Modificar los datos registrados de un profesional.', 'AP: Encargado de personal'),
    ('9. Consultar profesional', 'Visualizar los datos de uno o más profesionales según criterios predefinidos.', 'AP: Encargado de personal'),
    ('10. Solicitar confirmación de turnos', 'Enviar a los pacientes un recordatorio y solicitar la confirmación de los turnos que corresponden dentro de tres días desde la fecha actual.', 'AS: Servidor de correo'),
    ('11. Confirmar turno', 'Registrar la confirmación de un turno.', 'AP: Paciente'),
    ('12. Verificar turnos notificados', 'Validar todos los turnos ya notificados, pero no confirmados al día del turno, para ocuparlos.', 'No aplica'),
    ('13. Registrar solicitud de ausencia', 'Solicitar días u horas de ausencia del profesional con anticipación.', 'AP: Profesional'),
    ('14. Registrar asistencia de paciente', 'Registrar la asistencia de un paciente a un turno.', 'AP: Secretaria<br>AS: Lector QR'),
    ('15. Validar asistencia de paciente', 'Diariamente verificar los turnos ocupados y registrar la inasistencia de aquellos a los que se les venció el intervalo de tolerancia.', 'No aplica'),
    ('16. Iniciar sesión', 'Iniciar una sesión mediante una cuenta con nombre de usuario y contraseña y el reCAPTCHA para validar que es un humano. Otra alternativa es el uso de una cuenta de Google.', 'AP: Usuario<br>AS: reCAPTCHA Google<br>AS: Autenticación Google'),
    ('17. Cerrar sesión', 'Cerrar la sesión actual del usuario en el sistema.', 'AP: Usuario'),
    ('18 a 21. Registrar, Eliminar, Consultar y Modificar servicio', 'ABMC de los servicios que se brindan en el consultorio.', 'AP: Encargado de personal'),
    ('26. Generar informe de turnos asistidos por profesional', 'Informe con la cantidad de turnos asistidos y no asistidos en un rango de días para un profesional seleccionado.', 'AP: Encargado de personal'),
    ('27. Generar listado de profesionales', 'Informe con todos los profesionales registrados en el sistema con sus datos en el rango solicitado.', 'AP: Encargado de personal'),
    ('28. Generar estadística de turnos por estado', 'Informe estadístico con el tiempo promedio de los turnos en cada estado, para todos los profesionales, para un servicio o para un profesional en el rango solicitado.', 'AP: Encargado de personal'),
    ('29 a 32. Registrar, Eliminar, Modificar y Consultar motivo de cancelación', 'ABMC de los motivos de cancelación válidos a elegir.', 'AP: Encargado de personal'),
    ('33. Registrar turno para paciente', 'Registrar la solicitud de turno para un paciente en particular, enviando mail de confirmación del turno asignado.', 'AP: Encargado de turnos<br>AS: Servidor de correo'),
    ('34. Registrar la definición de agenda de un profesional', 'Crear la definición de agenda de un profesional: días y rangos horarios de atención, duración de cada turno e intervalos.', 'AP: Encargado de personal'),
    ('35. Modificar la definición de agenda de un profesional', 'Actualizar los días y rangos horarios de atención, duración de cada turno e intervalos.', 'AP: Encargado de personal'),
    ('36. Consultar la definición de agenda de un profesional', 'Visualizar los días y rangos horarios de atención, duración de cada turno e intervalos.', 'AP: Encargado de personal'),
    ('37. Eliminar la definición de agenda de un profesional', 'Eliminar la definición de agenda de un profesional.', 'AP: Encargado de personal'),
]
CON_RNF = [
    ('1', 'Tecnología web', 'Se debe poder acceder a través de un navegador web.', 'Sí', 'El sistema deberá desarrollarse con un lenguaje de programación compatible con la tecnología web.'),
    ('2', 'Notificaciones mediante correo electrónico', 'Se requiere notificar mediante correos electrónicos a pacientes y a profesionales diferentes situaciones relacionadas con los turnos.', 'Sí', 'El sistema debe desarrollar los componentes encargados de comunicarse con el servidor de correo y así enviar los correos a pacientes y/o profesionales.'),
    ('3', 'Notificación SMS', 'Al aceptar la ausencia de un profesional, se debe notificar la cancelación de un conjunto de turnos, enviando mensajes de texto a los pacientes afectados.', 'Sí', 'Se debe desarrollar un componente que genere los mensajes de texto y se comunique con el servidor de SMS para enviarlos.'),
    ('4', 'Logo del consultorio', 'Se deberá poder visualizar el logo del consultorio en todo momento.', 'No', 'No afecta las decisiones significativas: el lenguaje permite publicar imágenes.'),
    ('5', 'Colores del consultorio', 'El sistema web deberá tener los colores del consultorio: celeste oscuro y gris claro.', 'No', 'No afecta las decisiones significativas: se asume un lenguaje visual que soporte al menos 16 bits.'),
    ('6', 'Web-responsive', 'El sistema debe poder adaptarse al tamaño y orientación de cualquier dispositivo móvil.', 'Sí', 'Se utilizará una tecnología web-responsive para el desarrollo de la interfaz gráfica.'),
    ('7', 'reCAPTCHA para inicio de sesión', 'Se deberá verificar que toda persona que ingrese al sistema sea un humano.', 'Sí', 'Se deberá desarrollar un componente que se comunique con la API de reCAPTCHA de Google para que realice dicha validación.'),
    ('8', 'Seguridad de usuarios', 'El sistema debe validar el ingreso de usuarios mediante un usuario y contraseña.', 'Sí', 'Se deberá desarrollar un módulo para autenticar los usuarios frente al sistema y sus funcionalidades, y controlar las sesiones.'),
    ('9', 'OAuth con Google', 'Se permite como método alternativo de logueo una cuenta de Google, evitando la generación de un usuario y contraseña.', 'Sí', 'Se deberá integrar la biblioteca de OAuth 2.0 de Google para comunicarse con la API expuesta por Google en su servidor.'),
    ('10', 'Certificado SSL', 'Se deberá activar el protocolo HTTPS al instalar el certificado SSL en el servidor web del sistema.', 'Sí', 'Se deberá proveer conexión segura instalando en el servidor web el archivo del certificado, que protegerá la comunicación.'),
    ('11', 'Lector QR', 'Para agilizar el registro de asistencia, la secretaria puede escanear un código QR con un lector.', 'No', 'Solo implica soportar el protocolo del código QR, que es público: no impacta en la estructura del software.'),
    ('12', 'Despliegue espejado de la base de datos en la nube para los servicios de pacientes y profesionales', 'Para asegurar alta disponibilidad se espejarán las bases de datos de los servicios relacionados con pacientes y profesionales en la nube.', 'Sí', 'El software debe contemplar los aspectos de seguridad lógica necesarios para que el despliegue de esos servicios se realice en la nube.'),
]
CON_SUB = [
    ('Núcleo (core)', 'Turnos', 'Solicitud, confirmación, liberación, ocupación y asistencia de turnos, con el historial de estados.', 'ServicioTurnos'),
    ('Núcleo (core)', 'Agendas', 'Definición de agenda de cada profesional, generación mensual de los turnos y habilitación del mes siguiente.', 'ServicioAgendas'),
    ('Soporte', 'Profesionales', 'Profesionales y el servicio (psicología o psiquiatría) que brinda cada uno.', 'ServicioProfesionales'),
    ('Soporte', 'Pacientes', 'Datos de los pacientes y su obra social.', 'ServicioPacientes'),
    ('Soporte', 'Ausencias', 'Solicitudes de ausencia de los profesionales y motivos de cancelación.', 'ServicioAusencias'),
    ('Soporte', 'Informes', 'Informes de asistencia, listado de profesionales y estadísticas de estados.', 'ServicioInformes'),
    ('Genérico', 'Usuarios y seguridad', 'Usuarios, perfiles, permisos y sesiones; reCAPTCHA y OAuth 2.0 de Google.', 'ServicioUsuarios, ServicioIntegracionReCAPTCHA, ServicioIntegracionOAuth'),
    ('Genérico', 'Notificaciones', 'Envío de correos y de SMS.', 'ServicioNotificacionCorreo, ServicioNotificacionSMS'),
]
CON_JUST = [
    ('34 a 37. ABMC de la definición de agenda de un profesional',
     'ABMC representativo y el más complejo (días, rangos horarios, duración de los turnos e intervalos): resuelve el acceso a la base de datos, el diseño de la interfaz y los algoritmos, y define cómo se hacen los demás ABMC (profesionales, servicios, motivos de cancelación). RNF 1 (tecnología web) y RNF 6 (web responsive).'),
    ('2. Solicitar turno',
     'Transacción central del núcleo: el paciente elige profesional o servicio, día y horario de una agenda habilitada y confirma. Hace colaborar a los servicios de Turnos, Agendas, Profesionales y Pacientes, y manda el correo de confirmación (RNF 2). Se usa desde cualquier dispositivo (RNF 1 y 6) y toca los datos de pacientes y profesionales, que van espejados (RNF 12).'),
    ('4. Generar agenda de profesional',
     'Proceso masivo: crea todos los turnos del mes a partir de la definición de agenda y deja no disponibles los días de ausencia informados. Define cómo se resuelven las operaciones con mucho volumen de datos (performance).'),
    ('10. Solicitar confirmación de turnos',
     'Proceso automático, sin actor principal, que corre todos los días y manda el recordatorio con el logo y los datos de contacto del consultorio. Resuelve la comunicación con el servidor de correo (RNF 2).'),
    ('3. Registrar aceptación de solicitud de ausencia de profesional',
     'Transacción que cruza varios servicios (Ausencias, Turnos, Notificaciones): cancela o deja no disponibles los turnos afectados y avisa a los pacientes. Resuelve el envío de SMS (RNF 3) y de correo (RNF 2).'),
    ('14. Registrar asistencia de paciente',
     'Registra la asistencia leyendo el QR con el lector (actor secundario) y valida el día y el horario con la tolerancia. El RNF 11 no es significativo, pero muestra cómo la presentación recibe datos de un dispositivo.'),
    ('16. Iniciar sesión',
     'Manejo de sesión y permisos: usuario y contraseña con reCAPTCHA (RNF 7 y 8) o cuenta de Google con OAuth 2.0 (RNF 9), siempre por HTTPS con el certificado SSL (RNF 10).'),
    ('28. Generar estadística de turnos por estado',
     'Reporte representativo: recorre el historial de estados de todos los turnos (regla «Evolución del estado») con filtros por profesional, servicio y rango. Define cómo se hacen los informes 26 y 27 (performance de acceso a datos y tiempos de respuesta).'),
]
CON_COB = [('1 Tecnología web y 6 Web-responsive', 'Todos los de la vista (la interfaz es una sola tecnología web responsive)'),
           ('2 Correo', '2. Solicitar turno, 3. Registrar aceptación de ausencia, 10. Solicitar confirmación de turnos'),
           ('3 SMS', '3. Registrar aceptación de ausencia'), ('7 reCAPTCHA, 8 Seguridad, 9 OAuth, 10 SSL', '16. Iniciar sesión'),
           ('12 BD espejada', '2. Solicitar turno (y se resuelve en el despliegue)'), ('4, 5 y 11', 'No son significativos para la arquitectura')]


def doc_2025():
    h = cab('Enunciado de la cátedra y una resolución propia con microservicios', 'Tipo parcial 2025 · Consultorio de Salud Mental, resuelto',
            '<b class="t">Qué es</b><p>El ejercicio que la cátedra dio en 2025 como modelo del práctico del 2º parcial, con arquitectura de <b>microservicios</b>. Es el mismo dominio que el tipo parcial del 1º parcial: '
            'sirve para ver cómo cambia la mirada (en el 1º, estados y secuencia; acá, la arquitectura). La resolución sigue el formato de los casos resueltos de la cátedra (App Reclamos, en la parte de Práctico).</p>')
    h += """<h2>Enunciado</h2>
    <p><b>Consigna de trabajo</b></p><ol><li>Identificar los subdominios en los que se descompone el dominio del problema.</li>
    <li>Construir las vistas arquitectónicas: a) de funcionalidad, justificando por qué se incluye cada CU; b) de diseño global y diseño detallado utilizando una arquitectura de microservicios; c) de despliegue: distribución de software en hardware (nodos y componentes).</li></ol>
    <p><b>Glosario</b></p><ul class="glos">
    <li><b>Servicio reCAPTCHA:</b> servicio de Google que protege los sitios web contra actividades maliciosas o automatizadas (spam, bots). «Completely Automated Public Turing test to tell Computers and Humans Apart».</li>
    <li><b>Protocolo OAuth:</b> permite a una aplicación pedir permiso al usuario para acceder a sus datos en otro servicio (Google, Facebook…) en su nombre, sin acceder a sus credenciales.</li>
    <li><b>Certificado SSL:</b> cifra los datos entre el navegador y el servidor web para que la información sensible se mantenga confidencial. Se instala en el servidor web.</li></ul>
    <p>Los responsables del consultorio de salud mental requieren un sistema que lleve el registro de los psicólogos y psiquiatras y administre sus agendas (días y horarios) para asignar turnos a los pacientes.</p>
    <p><b>Profesionales.</b> De cada uno se registra nombre, apellido, teléfono, correo, tipo y número de documento y matrícula, y el servicio en el que atiende (psicología o psiquiatría): uno solo a la vez, que puede cambiar.</p>
    <p><b>Cronograma de turnos.</b> Por cada profesional se define su agenda: duración de los turnos, días de la semana, hora de inicio y de fin. Cada mes se usa esa definición para armar la agenda del mes siguiente con todos los turnos libres. Antes de generarla, el profesional informa los días u horarios en que no puede asistir para inhabilitar esos turnos. A la tercera semana del mes se habilita la agenda del mes siguiente para que los pacientes pidan turnos. Si después necesita días u horas libres, lo pide al encargado de personal con dos semanas de anticipación; si se autoriza, se registra el rango y los turnos libres afectados quedan no disponibles y los solicitados se cancelan. En una urgencia se pueden cancelar turnos solicitados u ocupados si el paciente no está presente; si el paciente ya está en el consultorio, se lo deriva a otro profesional.</p>
    <p><b>Turnos.</b> El paciente pide el turno por teléfono o WhatsApp a la secretaria o por la página web (registrado con nombre, apellido, correo, teléfono y obra social si tiene), eligiendo el profesional por apellido o el servicio, y después el día y horario. Tres días antes recibe un correo (con el logo y el nombre del consultorio como encabezado y los datos de contacto al pie) para confirmar o avisar que no va. Al llegar, la secretaria registra la asistencia por nombre o escaneando su QR con un lector, validando día y horario (si no corresponde, avisa con un mensaje en pantalla). Hay 30 minutos de tolerancia; si no, se marca como no asistido.</p>
    <p><b>Administración de usuarios.</b> Todo el que quiera gestionar un turno y todo el personal necesita un usuario (correo, teléfono, usuario y contraseña). Para iniciar sesión hay que completar un reCAPTCHA de Google; también se puede ingresar con la cuenta de Google usando OAuth 2.0 (ya tienen la licencia paga).</p>
    <p><b>Infraestructura.</b> El sistema debe ser totalmente web (administración y gestión de turnos por navegador) y web-responsive. Se instalará un certificado SSL que el consultorio ya compró. El sistema debe mostrar siempre el logo y los colores del consultorio (celeste oscuro y gris claro).</p>
    <p><b>Objetivo:</b> gestionar la atención de salud mental del consultorio mediante turnos, definición de calendarios, registro de obras sociales y generación de informes. <b>Alcances:</b> administración de pacientes y de profesionales; gestión de turnos; administración de usuarios con perfiles y permisos; informes de asistencia y de profesionales; estadísticas del tiempo en cada estado de los turnos.</p>
    <p><b>Reglas de negocio</b></p>"""
    h += tabla(['Regla', 'Descripción'], CON_RN, 'lcu')
    h += '<p><b>Casos de uso</b> (AP: actor principal; AS: actor secundario)</p>' + tabla(['Caso de uso', 'Objetivo', 'Actores'], CON_CU, 'lcu')
    h += '<p><b>Requerimientos no funcionales</b> (SPA: significativo para la arquitectura)</p>' + tabla(['Nº', 'Nombre', 'Descripción', 'SPA', 'Justificación'], CON_RNF, 'rnf')
    h += """<h2>Resolución</h2>
    <h3>1 · Subdominios</h3>
    <p>Se parte el dominio con la mirada de DDD: el <b>núcleo</b> (core) es lo que le da valor al consultorio y lo distingue; los de <b>soporte</b> son propios del negocio pero no lo distinguen; los <b>genéricos</b> los tiene cualquier sistema y se pueden comprar o tercerizar. Cada subdominio se mapea a un microservicio (patrón <i>descomposición por subdominio</i>).</p>"""
    h += tabla(['Tipo', 'Subdominio', 'Qué incluye', 'Microservicio'], CON_SUB, 'just')
    h += '<h3>2a · Vista de funcionalidad: por qué cada caso de uso</h3>' + tabla(['Caso de uso', 'Justificación'], CON_JUST, 'just')
    h += '<p><b>Control de los RNF significativos:</b></p>' + tabla(['RNF', 'Lo resuelve'], CON_COB, 'cob')
    h += """<h3>3 · Patrones de microservicios aplicados</h3><ul>
    <li><b>Descomposición por subdominio:</b> para identificar los servicios (tabla de subdominios).</li>
    <li><b>Base de datos por servicio:</b> cada servicio tiene sus datos privados; nadie entra a la base de otro.</li>
    <li><b>API Gateway y Backends for Frontends:</b> un punto de entrada por tipo de cliente, más el gateway público para los externos.</li>
    <li><b>Multiple Services per Host:</b> para desplegar los servicios en la nube.</li></ul>
    <p>Las vistas de funcionalidad, diseño y despliegue están en las hojas apaisadas que siguen.</p>"""
    h += hoja('2a · Vista arquitectónica de la funcionalidad', cu_consultorio(),
              '<p>El CU 10 no tiene actor principal: lo dispara el sistema todos los días; su único actor es el servidor de correo.</p>')
    nota = """<ul><li><b>Interfaces de usuario:</b> dos subsistemas web responsive, uno para los pacientes y otro para el personal del consultorio (encargados, secretaria, profesionales).</li>
    <li><b>API Gateway con Backends for Frontends:</b> cada interfaz tiene su gateway, que es el único punto de entrada, rutea a los microservicios y oculta su ubicación. El de pacientes solo llega a lo que el paciente usa.</li>
    <li><b>Un microservicio por subdominio, cada uno con su base de datos</b> (Turnos, Agendas, Profesionales, Pacientes, Usuarios, Ausencias, Informes).</li>
    <li><b>Un servicio de integración por sistema externo</b> (correo, SMS, reCAPTCHA, OAuth), sin base de datos; se comunican con el exterior a través del <b>PublicAPIGateway</b>.</li></ul>"""
    h += hoja('2b · Vista arquitectónica del diseño: diseño global', global_consultorio(), nota, alto=126)
    h += hoja('2b · Vista arquitectónica del diseño: diseño detallado', detallado_consultorio(),
              '<p>Adentro de cada microservicio: sus entidades, su persistencia y su base de datos; arriba, la interfaz REST que expone. En las interfaces de usuario, los componentes de presentación.</p>', alto=136)
    nota = """<ul><li>Patrón <b>Multiple Services per Host</b>: las interfaces, los gateways y los microservicios corren en un mismo host en la nube, cada uno en su propio proceso o contenedor. Ahí va el servidor web con el <b>certificado SSL</b> (RNF 10).</li>
    <li>Las bases de <b>pacientes y profesionales</b> van en un servidor de base de datos en la nube <b>espejado</b> en otro (RNF 12, alta disponibilidad); las demás bases quedan junto a su servicio.</li>
    <li>Los clientes son navegadores (RNF 1 y 6). El lector QR se conecta por USB a la PC del consultorio.</li>
    <li>Alternativa válida: <b>Single Service per Host</b> (cada servicio en su máquina virtual o contenedor), si se quiere aislar y escalar cada uno por separado.</li></ul>"""
    h += hoja('2c · Vista arquitectónica del despliegue', despliegue_consultorio(), nota, alto=120)
    return h


# ═════════════════════════ 2º parcial 2024 · Sistema de control de acceso (laboratorio farmacéutico) ═════════════════════════
# Respuestas del teórico de 2024 y de 2025 (también las usa el preguntero).
R_CS_MAS = ('<p><b>Ventajas:</b> datos y reglas centralizados en el servidor (los clientes nunca tienen información desactualizada, más fácil asegurar y administrar); '
            'los servidores se replican o se agrandan para atender a más clientes; clientes livianos que no instalan todo el sistema; cliente y servidor evolucionan por separado. '
            '<b>Desventajas:</b> el servidor es un punto crítico (si se cae o se satura, afecta a todos); depende de la red y de una conexión activa; mucha carga en el servidor; '
            'la comunicación por red agrega latencia.</p>'
            '<p><b>Ejemplo: home banking.</b> El navegador (cliente) pide los movimientos de la cuenta; el servidor de aplicaciones valida la sesión, consulta la base de datos y devuelve la lista; '
            'el cliente la muestra. Miles de clientes usan los mismos servicios y los datos están en un solo lugar.</p>')

R_ASPECTOS = ('<p><b>Diseñar</b> es decidir <b>cómo</b> se va a construir lo que el análisis dijo <b>qué</b> hay que hacer: se aplican técnicas y principios para definir el sistema con el detalle suficiente para poder construirlo, '
              'ahora sí teniendo en cuenta los RNF y las restricciones del entorno de implementación (lenguaje, base de datos, hardware, red). Se diseñan estos aspectos (ejemplo: turnos de una clínica):</p>'
              '<table><tr><th>Aspecto</th><th>Qué se decide</th><th>Ejemplo</th></tr>'
              '<tr><td>Arquitectura</td><td>Componentes, estilos, interfaces y distribución en el hardware</td><td>Cliente web, servidor de aplicaciones en capas y servidor de base de datos</td></tr>'
              '<tr><td>Datos</td><td>Modelo lógico y físico de la base, persistencia</td><td>Tablas Turno, Paciente y Profesional; índice por fecha</td></tr>'
              '<tr><td>Procesos (software)</td><td>Clases de diseño, algoritmos y cómo colaboran los objetos</td><td>El algoritmo que arma la agenda del mes</td></tr>'
              '<tr><td>Interfaz de usuario</td><td>Pantallas, navegación y diálogos</td><td>Pedir turno en tres pasos, responsive</td></tr>'
              '<tr><td>Entradas y salidas</td><td>Formularios, validaciones de datos, reportes y comprobantes</td><td>Comprobante del turno por correo; informe de asistencias</td></tr>'
              '<tr><td>Interfaces con otros sistemas</td><td>APIs, formatos y protocolos de intercambio</td><td>Servidor de correo, padrón de la obra social</td></tr>'
              '<tr><td>Seguridad y controles</td><td>Autenticación, permisos, auditoría y respaldos</td><td>Solo la secretaria registra asistencias</td></tr>'
              '<tr><td>Procedimientos manuales</td><td>Lo que las personas hacen fuera del sistema y cómo se conecta con él</td><td>La secretaria escanea el QR del paciente al llegar</td></tr></table>')

R_SEGURIDAD = ('<p><b>Seguridad:</b> proteger la información y los servicios contra accesos no autorizados y ataques (confidencialidad, integridad, autenticación, autorización y auditoría). '
               '<b>Mantenibilidad:</b> facilidad para corregir, adaptar y extender el sistema. <b>Disponibilidad:</b> proporción del tiempo en que el sistema está operativo y accesible (por ejemplo 7×24), aun ante fallas. '
               'Otros RNF que afectan la elección del modelo: desempeño, escalabilidad, protección (safety) e interoperabilidad.</p>'
               '<p><b>Seguridad + mantenibilidad → arquitectura en capas (layered)</b> con componentes de granularidad fina. Lo más crítico (lógica y datos) queda en las capas internas y solo se llega atravesando las de arriba, que validan; '
               'cada capa usa solo la interfaz de la de abajo, así que un cambio queda acotado a una capa. Se puede sumar una capa de seguridad con la autenticación y la autorización centralizadas. '
               '<b>Ejemplo: home banking.</b> Presentación web y mobile → servicios que autentican (doble factor) y autorizan cada operación → negocio (cuentas, transferencias) → persistencia → base de datos en la red interna, detrás de un firewall; todo por HTTPS. '
               'Cambiar las reglas de las transferencias toca solo la capa de negocio.</p>'
               '<p><b>Seguridad + disponibilidad → capas más cliente-servidor N-tier con redundancia:</b> servidores de aplicaciones replicados detrás de un balanceador, base de datos espejada y ningún punto único de falla; '
               'la seguridad la dan las capas, el firewall, el cifrado y la autenticación centralizada. Ojo con el conflicto: cada réplica es un lugar más para proteger, así que todas llevan las mismas políticas. '
               '<b>Ejemplo:</b> el control de acceso del parcial de 2024: dos servidores de base espejados (7×24) y los datos de las huellas cifrados con Twofish.</p>')

R_P2P = ('<p>Estilo <b>descentralizado</b>: no hay un servidor central, cada nodo (<i>peer</i>) puede ser <b>cliente y servidor</b> a la vez y los cálculos se hacen en cualquier nodo de la red, '
         'aprovechando el poder de cómputo y almacenamiento de muchos. Hay P2P <b>puros</b> (todos los nodos iguales) e <b>híbridos</b> o semicentralizados (un servidor o superpares ayudan a encontrar a los demás). '
         'Conviene cuando el cómputo es intensivo y se reparte en cálculos independientes, o cuando muchos usuarios comparten recursos.</p>'
         '<table><tr><th>Ventajas</th><th>Desventajas</th></tr>'
         '<tr><td>Escalabilidad: cada nodo que se suma aporta recursos</td><td>Seguridad y confianza difíciles: no hay control central</td></tr>'
         '<tr><td>Tolerancia a fallas: si un nodo se cae, otro tiene el recurso</td><td>Complejidad: descubrir nodos y mantener la consistencia</td></tr>'
         '<tr><td>Sin servidor central costoso; carga repartida</td><td>Rendimiento impredecible y mucho tráfico de red</td></tr>'
         '<tr><td>Privacidad: no es fácil saber quién inicia un pedido</td><td>Difícil de administrar y de garantizar que un recurso esté</td></tr></table>'
         '<p><b>Ejemplo: BitTorrent.</b> Cada usuario baja partes de un archivo desde otros y, a la vez, sube las partes que ya tiene: cuantos más usuarios, más rápido baja, y si uno se desconecta los demás siguen. '
         'Otros: blockchain y criptomonedas, mensajería sin servidor central.</p>')

R_HEX = ('<p>La arquitectura hexagonal (<b>puertos y adaptadores</b>) pone en el centro el <b>núcleo</b>: el dominio y los casos de uso, sin depender de ninguna tecnología. '
         'El núcleo habla con el exterior solo por <b>puertos</b>, interfaces que define él mismo: de entrada (lo que ofrece) y de salida (lo que necesita: guardar datos, mandar un mensaje). '
         'Los <b>adaptadores</b> conectan cada puerto con una tecnología: del lado que conduce (interfaz web, API REST, pruebas, otros sistemas que lo llaman) y del lado conducido (base de datos, correo, servicios externos). '
         'Las dependencias apuntan hacia adentro (inversión de dependencias): los adaptadores dependen del núcleo, nunca al revés.</p>'
         '<p><b>Beneficios:</b> la lógica queda aislada y se prueba sin base ni interfaz (con adaptadores falsos); una tecnología se cambia cambiando solo su adaptador; bajo acoplamiento y alta cohesión; '
         'la misma lógica atiende varios canales (web, mobile, API); fácil de mantener. <b>Desventajas:</b> más interfaces, clases y mapeos entre modelos; es demasiado para un ABM simple; cuesta más aprenderla.</p>'
         '<p><b>Cuándo conviene:</b> lógica de negocio rica que va a durar más que las tecnologías; varios sistemas externos que pueden cambiar; varias interfaces de entrada; pruebas automatizadas exhaustivas; '
         'como estructura interna de cada microservicio. <b>Pasos:</b> encapsular la lógica en el núcleo, identificar los actores externos, definir un puerto por necesidad, implementar un adaptador por tecnología y conectarlos con inyección de dependencias.</p>')

R_LAY_HEX = ('<table><tr><th>Aspecto</th><th>Layered (en capas)</th><th>Hexagonal (puertos y adaptadores)</th></tr>'
             '<tr><td>Organización</td><td>Capas horizontales apiladas: presentación, negocio, persistencia, datos</td><td>Un núcleo en el centro y adaptadores alrededor, conectados por puertos</td></tr>'
             '<tr><td>Dependencias</td><td>De arriba hacia abajo: el negocio depende de la persistencia</td><td>Hacia adentro: todo depende del núcleo (inversión de dependencias)</td></tr>'
             '<tr><td>Base de datos</td><td>La base de la pila; el diseño suele partir de ella</td><td>Un adaptador más, un detalle intercambiable</td></tr>'
             '<tr><td>Entradas y salidas</td><td>Asimétricas: se entra por la presentación y se sale por los datos</td><td>Simétricas: varios puertos de entrada (web, API, pruebas, eventos) y de salida</td></tr>'
             '<tr><td>Pruebas</td><td>Probar el negocio arrastra a la persistencia (o hay que simular la capa)</td><td>El núcleo se prueba aislado, con adaptadores falsos</td></tr>'
             '<tr><td>Cambio de tecnología</td><td>Acotado a una capa, aunque puede subir a la de arriba</td><td>Se cambia el adaptador sin tocar el núcleo</td></tr>'
             '<tr><td>Complejidad</td><td>Simple y muy conocido</td><td>Más interfaces y abstracciones</td></tr>'
             '<tr><td>Cuándo</td><td>Sistemas de gestión típicos, seguridad multinivel, construir sobre sistemas existentes</td><td>Dominio rico, muchas integraciones o canales, microservicios, pruebas exhaustivas</td></tr></table>'
             '<p><b>Similitudes:</b> los dos separan responsabilidades, buscan bajo acoplamiento y mantenibilidad, aíslan la lógica de negocio de la presentación y de los datos, se comunican por interfaces '
             'y son estilos de la vista de módulos (cómo se organiza el código). Se pueden combinar: capas adentro del hexágono.</p>')

R_GORTON_SALIDAS = ('<table><tr><th>Etapa</th><th>Qué se hace</th><th>Salidas</th></tr>'
                    '<tr><td>1. Determinar los requerimientos arquitectónicos</td><td>Identificar los requerimientos significativos (RNF, restricciones y funcionales que impactan), priorizarlos y detectar conflictos.</td>'
                    '<td>Lista de requerimientos arquitectónicos <b>priorizada</b> (alta, media, baja), con los <b>conflictos</b> y los <b>compromisos</b> acordados con los involucrados.</td></tr>'
                    '<tr><td>2. Diseño arquitectónico</td><td>Elegir el framework de arquitectura (estilos y patrones) y distribuir los componentes.</td>'
                    '<td>El <b>modelo arquitectónico</b>: estilos elegidos y por qué; componentes con responsabilidades, interfaces y dependencias; particiones y su reparto en el hardware; tecnologías. Documentado con <b>vistas</b>.</td></tr>'
                    '<tr><td>3. Validación</td><td>Evaluar la arquitectura contra los requerimientos con escenarios y prototipos.</td>'
                    '<td>Arquitectura <b>validada</b> (o la vuelta a los pasos anteriores), los <b>riesgos</b> y debilidades encontrados y el <b>documento de arquitectura</b> actualizado.</td></tr></table>'
                    '<p><b>Ejemplo: el control de acceso del laboratorio (2º parcial de 2024).</b></p><ol>'
                    '<li><b>Requerimientos:</b> lectores RFID y de huella, puerta que se abre en menos de 3 segundos, disponibilidad 7×24, comunicación cifrada, avisos por mail, aplicación web. '
                    'Prioridad alta: disponibilidad y tiempo de lectura (si fallan, nadie entra). Conflicto: cifrar las huellas (seguridad) agrega tiempo a cada lectura (desempeño) → compromiso: un algoritmo simétrico rápido (Twofish).</li>'
                    '<li><b>Diseño:</b> capas más cliente-servidor N-tier y un broker para hablar con los dispositivos; componentes de instalaciones, personal, derechos, control de acceso, reportes, seguridad, notificaciones y persistencia; '
                    'un servidor de aplicaciones, dos servidores de base espejados y el servidor de mail.</li>'
                    '<li><b>Validación:</b> escenario de desempeño «a las 8:00 entran 200 personas → cada puerta se abre en menos de 3 s»; escenario de disponibilidad «se cae el servidor de base principal → el espejo atiende sin cortar los accesos»; '
                    'prototipo: probar la librería Twofish con un lector real y medir el tiempo.</li></ol>'
                    '<p><b>«Determinar los requerimientos arquitectónicos», en detalle:</b> se parte de los requerimientos (sobre todo de los RNF y las restricciones, que el análisis no tuvo en cuenta) y se buscan los que obligan a decidir la estructura. '
                    'Se priorizan con los involucrados: <b>alta</b> (la arquitectura tiene que soportarlo), <b>media</b> (en algún release) y <b>baja</b> (deseable). Se registran los conflictos y cómo se resolvieron. '
                    'Esa lista priorizada es la entrada del diseño arquitectónico.</p>')

R_CONFLICTOS = ('<p>Un <b>conflicto arquitectónico</b> aparece cuando una decisión que mejora un atributo de calidad empeora otro: no se pueden maximizar todos a la vez, así que hay que priorizar con los involucrados y buscar un compromiso (trade-off).</p>'
                '<ul><li><b>Granularidad gruesa (alta) mejora la performance pero reduce la mantenibilidad.</b> Pocos componentes grandes se llaman menos entre sí (menos comunicación, menos latencia), '
                'pero cada uno concentra muchas responsabilidades: un cambio toca más código y cuesta probarlo. <i>Ejemplo:</i> una liquidación de sueldos que junta cálculo, descuentos y persistencia en un solo componente para procesar miles de legajos rápido, '
                'y que cuesta cambiar cada vez que cambia una ley. <i>Solución:</i> componentes chicos, separados por interfaces, pero desplegados juntos en el mismo proceso o nodo; juntar en uno solo las operaciones críticas; caché.</li>'
                '<li><b>Los datos redundantes mejoran la disponibilidad pero hacen más difícil la seguridad.</b> Replicar los datos en varios servidores permite que, si uno cae, otro responda; pero hay más copias para proteger, '
                'más puntos de ataque y una sincronización por la red que hay que cifrar. <i>Ejemplo:</i> la base de pacientes espejada en dos servidores en la nube. '
                '<i>Solución:</i> datos críticos en las capas internas, cifrado en reposo y en tránsito, las mismas políticas de acceso y auditoría en todas las réplicas, replicar solo lo necesario y autenticación centralizada.</li></ul>')

R_VALIDACION = ('<p>Es el tercer paso del proceso de Gorton: comprobar que la arquitectura <b>satisface los requerimientos</b>, sobre todo los atributos de calidad, y encontrar fallas, riesgos y debilidades <b>antes de construir</b>, cuando corregir es barato.</p>'
                '<p><b>Por qué es un desafío:</b> la arquitectura todavía no existe como código, así que no se puede ejecutar ni probar; los atributos de calidad son difíciles de medir y a veces están escritos en forma vaga; '
                'los productos y tecnologías que se piensan usar pueden no cumplir lo que prometen; y los atributos interactúan (mejorar uno empeora otro).</p>'
                '<p><b>Técnicas:</b> 1) <b>Escenarios:</b> para cada atributo de calidad, un <b>estímulo</b> y la <b>respuesta</b> esperada; se recorre la arquitectura para ver si la soporta y qué componentes intervienen (es la base de métodos como ATAM). '
                '2) <b>Prototipos:</b> <b>prueba de concepto</b> (un esqueleto ejecutable para ver si la arquitectura es factible) y <b>prueba de tecnología</b> (verificar que un producto cumple, por ejemplo midiendo tiempos).</p>'
                '<table><tr><th>Atributo</th><th>Estímulo</th><th>Respuesta esperada</th></tr>'
                '<tr><td>Desempeño</td><td>500 pacientes piden turno a la vez a las 8:00</td><td>Cada pedido se responde en menos de 2 s</td></tr>'
                '<tr><td>Disponibilidad</td><td>Se cae el servidor de base de datos principal</td><td>El espejo toma la carga en menos de 1 minuto, sin perder datos</td></tr>'
                '<tr><td>Modificabilidad</td><td>Hay que agregar un medio de pago</td><td>Se cambia solo el componente de interfaz de pagos, en menos de una semana</td></tr>'
                '<tr><td>Seguridad</td><td>Un usuario sin permisos intenta ver un informe</td><td>Se rechaza y queda registrado</td></tr></table>')

R_API_GW = ('<p><b>Problema:</b> si los clientes hablan directo con los microservicios, tienen que conocer muchas ubicaciones (que cambian al escalar), hacer muchos pedidos chicos para armar una pantalla (latencia, sobre todo en mobile) '
            'y lidiar con protocolos distintos; además, cada servicio repetiría la autenticación y otras funciones transversales, y clientes distintos necesitan datos distintos.</p>'
            '<p><b>Solución:</b> un <b>único punto de entrada</b>. El gateway rutea cada pedido al servicio que corresponde y oculta su ubicación, compone respuestas de varios servicios, traduce protocolos '
            'y centraliza la autenticación, el límite de pedidos, el caché, el TLS y el monitoreo.</p>'
            '<p><b>Beneficios:</b> encapsula la estructura interna (los servicios cambian sin tocar a los clientes), menos idas y vueltas, clientes más simples, un lugar para la seguridad. '
            '<b>Desventajas:</b> otro componente para desarrollar, desplegar y operar; si no se replica es un punto único de falla o un cuello de botella; agrega un salto de red; hay que actualizarlo cuando cambian los servicios.</p>'
            '<p><b>Variante: Backends for Frontends (BFF):</b> un gateway por tipo de cliente (web, mobile, sistemas externos), cada uno a su medida. Es lo que usa la cátedra en App Reclamos (WebAPIGateway, MobileAPIGateway y PublicAPIGateway).</p>')

R_BAJO_ACOP = ('<ul><li><b>Publish and subscribe:</b> los publicadores mandan eventos a un tópico sin saber quién los recibe; los suscriptores se anotan. Cuando varios componentes reaccionan a los mismos hechos (avisos a muchos usuarios).</li>'
               '<li><b>Messaging (colas):</b> el emisor deja el mensaje en una cola y sigue; el receptor lo procesa cuando puede. Cuando emisor y receptor no están disponibles a la vez, hay picos de carga o hay que garantizar la entrega.</li>'
               '<li><b>Broker:</b> un intermediario recibe, transforma y rutea los mensajes; los sistemas no se conocen entre sí. Cuando hay que integrar sistemas o dispositivos heterogéneos (los lectores del parcial de 2024).</li>'
               '<li><b>Hexagonal:</b> el núcleo solo conoce puertos y los adaptadores se cambian sin tocarlo. Cuando hay muchas integraciones o canales que pueden cambiar.</li>'
               '<li><b>SOA y microservicios:</b> servicios independientes que se comunican por contratos. Cuando varias aplicaciones reutilizan la misma funcionalidad o partes del sistema evolucionan y escalan por separado.</li></ul>'
               '<p>Con tres alcanza; los tres primeros son variantes de EDA.</p>')

CA_TEO_A = [
    ('1', '15', 'Explique el patrón arquitectónico Cliente-Servidor. Indique ventajas y desventajas. Utilice un ejemplo para apoyar su explicación.', R_CS + R_CS_MAS),
    ('2', '15', 'Dados los requerimientos no funcionales de seguridad y mantenibilidad, explique qué modelo/s arquitectónico/s recomendaría. Describa un ejemplo de aplicación y la solución que propondría.', R_SEGURIDAD),
    ('3', '10', 'Explique qué aspectos del sistema de información se diseñan. Ejemplifique.', R_ASPECTOS),
]
CA_TEO_B = [
    ('1', '15', 'Explique el patrón arquitectónico Peer to Peer. Indique ventajas y desventajas. Utilice un ejemplo para apoyar su explicación.', R_P2P),
    ('2', '15', 'Explique qué es la arquitectura hexagonal. Indique los beneficios y en qué casos es una solución apropiada.', R_HEX),
    ('3', '10', 'Explique la actividad «Determinar los requerimientos arquitectónicos» del proceso de diseño arquitectónico propuesto por Gorton. Explique las salidas y ejemplifique.', R_GORTON_SALIDAS),
]

CA_CU = [
    ('1. Registrar edificio', 'Registrar un edificio que contendrá un conjunto de espacios, para el que se debe controlar su acceso.', 'AP: Administrador del sistema'),
    ('2. Modificar edificio', 'Modificar los datos permitidos de un edificio.', 'AP: Administrador del sistema'),
    ('3. Consultar edificio', 'Visualizar los datos de un edificio.', 'AP: Administrador del sistema'),
    ('4. Eliminar edificio', 'Dar de baja un edificio y los espacios que contiene.', 'AP: Administrador del sistema'),
    ('5. Registrar espacio de edificio', 'Registrar un espacio perteneciente a un edificio.', 'AP: Administrador del sistema'),
    ('6. Modificar espacio de edificio', 'Modificar los datos permitidos de un espacio de un edificio.', 'AP: Administrador del sistema'),
    ('7. Eliminar espacio de edificio', 'Registrar la baja de un espacio perteneciente a un edificio.', 'AP: Administrador del sistema'),
    ('8. Consultar espacio de edificio', 'Visualizar los datos de un espacio perteneciente a un edificio.', 'AP: Administrador del sistema'),
    ('9. Registrar tipo de espacio', 'Registrar un tipo de espacio a asignar a espacios.', 'AP: Administrador del sistema'),
    ('10. Modificar tipo de espacio', 'Modificar los datos permitidos de un tipo de espacio.', 'AP: Administrador del sistema'),
    ('11. Consultar tipo de espacio', 'Visualizar los datos de un tipo de espacio.', 'AP: Administrador del sistema'),
    ('12. Eliminar tipo de espacio', 'Registrar la baja de un tipo de espacio.', 'AP: Administrador del sistema'),
    ('13. Registrar empleado', 'Registrar los datos personales, de contacto y la huella digital de un empleado que tendrá acceso a espacio/s en uno o más edificios del predio.', 'AP: Responsable de personal'),
    ('14. Modificar empleado', 'Modificar los datos permitidos de un empleado.', 'AP: Responsable de personal'),
    ('15. Desafectar empleado', 'Registrar la baja de un empleado.', 'AP: Responsable de personal'),
    ('16. Consultar empleado', 'Visualizar los datos correspondientes a un empleado.', 'AP: Responsable de personal'),
    ('17. Registrar rol', 'Registrar un rol posible de asignar a un empleado.', 'AP: Responsable de personal'),
    ('18. Modificar rol', 'Modificar los datos permitidos de un rol de empleado.', 'AP: Responsable de personal'),
    ('19. Consultar rol', 'Visualizar los datos de un rol.', 'AP: Responsable de personal'),
    ('20. Eliminar rol', 'Registrar la baja de un rol de empleado.', 'AP: Responsable de personal'),
    ('21. Registrar asignación de tarjeta a empleado', 'Registrar la entrega de una tarjeta magnética a un empleado para permitir su acceso a edificios y espacios.', 'AP: Responsable de personal'),
    ('22. Registrar derecho de acceso', 'Registrar un derecho de acceso, especificando el rol y los espacios a los que puede acceder ese rol.', 'AP: Responsable de accesos'),
    ('23. Modificar derecho de acceso', 'Modificar un derecho de acceso, cambiando los espacios a los que puede acceder el rol.', 'AP: Responsable de accesos'),
    ('24. Consultar derecho de acceso', 'Visualizar los datos de un derecho de acceso definido.', 'AP: Responsable de accesos'),
    ('25. Eliminar derecho de acceso', 'Registrar la baja de un derecho de acceso que estipula los espacios a los que puede acceder un determinado rol.', 'AP: Responsable de accesos'),
    ('26. Registrar asignación de derecho de acceso temporal', 'Registrar la asignación de un derecho de acceso temporal a un empleado para ingresar a uno o más edificios/espacios.', 'AP: Responsable de accesos'),
    ('27. Revocar la asignación de derecho de acceso temporal', 'Registrar la eliminación de uno o más derechos de acceso temporal a un empleado.', 'AP: Responsable de accesos'),
    ('28. Registrar intento de acceso', 'Registrar el intento de acceso de un empleado a un edificio o espacio, y el resultado que permita o restrinja el acceso.', 'AP: Empleado<br>AS: Controlador de puertas'),
    ('29. Notificar vencimiento de derecho de acceso temporal', 'Verificar automáticamente el vencimiento de los derechos de acceso temporal para los empleados y notificar por email aquellos próximos a vencer en la próxima semana.', 'AS: Gestor de email'),
    ('30. Registrar ubicación de lector de acceso', 'Registrar la ubicación de un lector de acceso en un edificio o espacio y el tipo de dispositivo colocado.', 'AP: Administrador del sistema'),
    ('31. Emitir reporte de acceso', 'Generar historial de actividad de un determinado punto de acceso, mostrando quiénes y a qué hora accedieron.', 'AP: Responsable de accesos'),
    ('32. Emitir reporte de intentos de acceso no válidos', 'Generar un reporte de intentos de acceso no válidos donde los empleados intentan utilizar sus credenciales en un punto de acceso no autorizado.', 'AP: Responsable de accesos'),
    ('33. Iniciar sesión', 'Registrar el inicio de una sesión por parte de un usuario registrado en el sistema, validando su password y permisos.', 'AP: Usuario'),
    ('34. Cerrar sesión', 'Cerrar la sesión actual del usuario en el sistema.', 'AP: Usuario'),
]

CA_RNF = [
    ('1', 'Tecnología web', 'El sistema será desarrollado completamente con tecnología web.', 'El lenguaje de programación a utilizar deberá soportar desarrollo web.'),
    ('2', 'Tecnología RFID', 'Seguridad de acceso al edificio y espacios comunes mediante tarjeta RFID y lectores de acceso para tarjetas contactless (sin contacto). La tecnología RFID (radiofrecuencia) permite que la comunicación entre la tarjeta y el lector se realice por proximidad, sin contacto físico entre ambos dispositivos.',
     'Desarrollar un componente que tome los datos del lector de acceso (con tecnología RFID), los interprete y permita validar el acceso de las personas a los edificios y espacios comunes. Aplicación del patrón Broker.'),
    ('3', 'Seguridad de acceso mediante tecnología biométrica', 'Seguridad de acceso a espacios específicos mediante cerradura con huella dactilar. El lector de acceso escanea la huella dactilar para su validación con la base de datos del sistema.',
     'Desarrollar un componente que tome los datos del lector de huella dactilar, los interprete y permita validar el acceso de las personas a los espacios específicos. Aplicación del patrón Broker.'),
    ('4', 'Conexión con el hardware de puertas y acceso', 'Conexión con los controladores de control de acceso para abrir las puertas, luego de la validación de la persona.',
     'Debe desarrollarse un componente que interactúe con cada uno de los controladores de las puertas. Aplicación del patrón Broker.'),
    ('5', 'Comunicación encriptada', 'Los datos que establecen la comunicación entre el dispositivo biométrico y el servidor deben ser considerados confidenciales, por lo que deben encriptarse.',
     'Se requiere que el sistema integre la librería que utiliza el algoritmo Twofish para asegurar la confidencialidad de los datos.'),
    ('6', 'Disponibilidad', 'Aseguramiento de alta disponibilidad (7×24×365) mediante la utilización de bases de datos espejadas (Database Mirroring).',
     'Deben utilizarse 2 servidores diferentes para alojar cada una de las bases de datos. Esto permite asegurar que, ante la eventual caída de uno de ellos, el otro pueda brindar el servicio.'),
    ('7', 'Notificación de vencimiento de accesos temporales', 'Envío de email sobre el vencimiento de las habilitaciones de acceso temporales.',
     'Debe existir un componente que genere y resuelva el envío de mails. Para hacer el envío de mail es necesario un servidor de mail como Exchange o Mercury.'),
    ('8', 'Seguridad de usuarios', 'El sistema debe permitir la administración de usuarios y permisos.',
     'Requerimiento de seguridad lógica, significativo para la arquitectura: implica desarrollar un módulo que permita autenticar usuarios y controlar las sesiones para los módulos de administración.'),
    ('9', 'Tiempo máximo de actualización de lectura', 'La información de cada intento de acceso deberá enviarse al servidor en un tiempo no mayor a 3 segundos.',
     'Implica el desarrollo de algoritmos eficientes de comunicación entre el lector de acceso y el servidor web, que permitan cumplir con la performance requerida.'),
]

CA_JUST = [
    ('22. Registrar derecho de acceso (y 23 a 25)',
     'ABMC representativo y el más rico del dominio: relaciona un rol con espacios de uno o más edificios (la política de «control de acceso basado en reglas»). Resuelve el acceso a la base de datos, las pantallas web y los algoritmos de alta, baja, modificación y consulta, '
     'y define cómo se hacen los demás ABMC (edificios, espacios, tipos de espacio, empleados, roles). RNF 1 (tecnología web) y RNF 6 (base espejada).'),
    ('13. Registrar empleado',
     'Además de los datos personales registra la <b>huella dactilar</b>, que después usan los lectores biométricos: resuelve cómo se capturan y guardan los datos biométricos (RNF 3) y su confidencialidad (RNF 5).'),
    ('21. Registrar asignación de tarjeta a empleado', 'Asocia la credencial RFID al empleado: es el dato que después leen los lectores de proximidad (RNF 2).'),
    ('26. Registrar asignación de derecho de acceso temporal',
     'Maneja la regla de los permisos temporales, independientes del rol (por ejemplo, un proyecto de investigación en otro edificio), con fecha de vencimiento. Es la base del CU 29 (RNF 7).'),
    ('28. Registrar intento de acceso',
     'Es la transacción central y la más exigente: el lector (RFID o de huella) manda la credencial, el sistema la valida contra los derechos del rol y los temporales, registra el intento y, si corresponde, manda la señal de liberación al controlador de la puerta (actor secundario). '
     'Resuelve los RNF 2, 3 y 4 (broker con los dispositivos), el 5 (huella cifrada con Twofish), el 9 (menos de 3 segundos) y depende del 6 (si la base no está, nadie entra).'),
    ('29. Notificar vencimiento de derecho de acceso temporal',
     'Proceso automático, sin actor principal, que corre todos los días y avisa por mail con una semana de anticipación. Resuelve la comunicación con el servidor de mail (RNF 7, actor secundario).'),
    ('30. Registrar ubicación de lector de acceso',
     'Configura qué dispositivo (RFID o biométrico) hay en cada puerta de cada edificio o espacio: es lo que necesita el broker para saber con qué lector y con qué controlador habla (RNF 2, 3 y 4).'),
    ('32. Emitir reporte de intentos de acceso no válidos',
     'Reporte representativo: recorre el historial de intentos (mucho volumen, se registra cada lectura) y cruza empleado, punto de acceso y derechos. Define cómo se hace el reporte de acceso (CU 31). RNF 1.'),
    ('33. Iniciar sesión y 34. Cerrar sesión', 'Manejo de usuarios, permisos y sesiones para los módulos de administración (RNF 8). Los tres roles heredan de Usuario.'),
]
CA_COB = [('1 Web', 'Todos los de administración'), ('2 RFID', '21, 28, 30'), ('3 Huella', '13, 28, 30'), ('4 Controladores', '28, 30'), ('5 Cifrado', '13, 28'),
          ('6 BD espejada', '22, 28'), ('7 Mail', '29'), ('8 Usuarios', '33, 34'), ('9 Menos de 3 s', '28')]


def cu_acceso():
    A = {'usu': (60, 290, 'Usuario'), 'rp': (255, 170, 'Responsable\nde personal'), 'ra': (255, 290, 'Responsable\nde accesos'),
         'adm': (255, 410, 'Administrador\ndel sistema'), 'emp': (960, 60, 'Empleado'), 'ctrl': (960, 240, 'Controlador\nde puertas', True),
         'mail': (960, 420, 'Gestor de\nemail', True)}
    C = {'c33': (65, 115, '33. Iniciar sesión', 120), 'c34': (175, 50, '34. Cerrar sesión', 120),
         'c13': (500, 60, '13. Registrar empleado', 190), 'c21': (500, 150, '21. Registrar asignación\nde tarjeta a empleado', 200),
         'c22': (500, 240, '22. Registrar derecho\nde acceso', 180), 'c26': (500, 318, '26. Registrar asignación de\nderecho de acceso temporal', 214),
         'c32': (500, 398, '32. Emitir reporte de intentos\nde acceso no válidos', 220), 'c30': (500, 488, '30. Registrar ubicación\nde lector de acceso', 196),
         'c28': (770, 150, '28. Registrar intento\nde acceso', 180), 'c29': (770, 420, '29. Notificar vencimiento de\nderecho de acceso temporal', 214)}
    R = [('rp', 'c13', 'a'), ('rp', 'c21', 'a'), ('ra', 'c22', 'a'), ('ra', 'c26', 'a'), ('ra', 'c32', 'a'), ('adm', 'c30', 'a'),
         ('rp', 'usu', 'g'), ('ra', 'usu', 'g'), ('adm', 'usu', 'g'), ('usu', 'c33', 'a'), ('usu', 'c34', 'a'),
         ('emp', 'c28', 'a'), ('c28', 'ctrl', 'a'), ('c29', 'mail', 'a')]
    return casos_de_uso(A, C, R, 1040, 530)


def diseno_acceso():
    E = [dict(id='pres', tipo='capa', x=6, y=6, w=1088, h=120, titulo='Capa de Presentación'),
         dict(id='PresWeb', tipo='sub', x=120, y=30, w=860, titulo='PresentacionWeb', cols=4,
              items=['PresWebEdificios', 'PresWebEspacios', 'PresWebEmpleados', 'PresWebRoles', 'PresWebDerechos', 'PresWebLectores', 'PresWebReportes', 'PresWebLogin']),
         dict(id='neg', tipo='capa', x=6, y=170, w=1088, h=330, titulo='Capa de Lógica de Negocio'),
         dict(id='Inst', tipo='sub', x=16, y=220, w=170, titulo='GestionDeInstalaciones', items=['Edificio', 'Espacio', 'TipoEspacio', 'LectorDeAcceso']),
         dict(id='Pers', tipo='sub', x=196, y=220, w=160, titulo='GestionDePersonal', items=['Empleado', 'Rol', 'Tarjeta', 'Huella']),
         dict(id='Der', tipo='sub', x=366, y=220, w=170, titulo='GestionDeDerechos', items=['DerechoDeAcceso', 'AsignacionTemporal']),
         dict(id='Ctrl', tipo='sub', x=546, y=220, w=170, titulo='ControlDeAcceso', items=['IntentoDeAcceso', 'ValidadorDeAcceso']),
         dict(id='Rep', tipo='sub', x=726, y=220, w=170, titulo='Reportes', items=['GeneradorReportes']),
         dict(id='Seg', tipo='sub', x=906, y=220, w=178, titulo='Seguridad', items=['Usuario', 'Sesion', 'Permiso']),
         dict(id='Notif', tipo='sub', x=196, y=400, w=340, titulo='Notificaciones', cols=2, items=['GeneradorNotificaciones', 'InterfazServidorMail']),
         dict(id='Broker', tipo='sub', x=546, y=400, w=538, titulo='BrokerDeDispositivos', cols=3,
              items=[('Broker', 'int'), 'ProxyLectorRFID', 'ProxyLectorHuella', 'ProxyControladorPuerta', ('LibreriaTwofish', 'int')]),
         dict(id='perc', tipo='capa', x=6, y=530, w=1088, h=78, titulo='Capa de Persistencia'),
         dict(id='Persistencia', tipo='sub', x=430, y=548, w=240, titulo='Persistencia', items=['Persistencia']),
         dict(id='datc', tipo='capa', x=6, y=632, w=1088, h=66, titulo='Capa de Datos'),
         dict(id='BD', tipo='bd', x=490, y=646, w=120, h=44, titulo='BD Control\nde Acceso')]
    I = [('Inst', 'arriba', .5, 'IInstalacion'), ('Pers', 'arriba', .5, 'IEmpleado'), ('Der', 'arriba', .5, 'IDerecho'), ('Ctrl', 'abajo', .78, 'IControlAcceso'),
         ('Rep', 'arriba', .5, 'IReporte'), ('Seg', 'arriba', .5, 'IUsuario'), ('Notif', 'arriba', .5, 'INotificacion'), ('Broker', 'arriba', .09, 'IDispositivos'),
         ('Persistencia', 'arriba', .25, 'IMaterializar'), ('Persistencia', 'arriba', .7, 'IDesmaterializar')]
    C = [('PresWeb', 'i:IInstalacion', 'dep'), ('PresWeb', 'i:IEmpleado', 'dep'), ('PresWeb', 'i:IDerecho', 'dep'), ('PresWeb', 'i:IReporte', 'dep'), ('PresWeb', 'i:IUsuario', 'dep'),
         ('Der', 'i:INotificacion', 'dep'), ('Ctrl', 'i:IDispositivos', 'dep'), ('Broker', 'i:IControlAcceso', 'dep'),
         ('neg', 'i:IMaterializar', 'dep'), ('neg', 'i:IDesmaterializar', 'dep'), ('Persistencia', 'BD', 'dep')]
    return componentes(E, 1100, 704, C, I)


def despliegue_acceso():
    E = [dict(id='pc', tipo='nodo', x=10, y=10, w=200, titulo='PC de administración', items=[('«executable» Navegador', 'exe')]),
         dict(id='rfid', tipo='nodo', x=232, y=10, w=190, h=62, est='«device»', titulo='Lector RFID (en cada puerta)'),
         dict(id='huella', tipo='nodo', x=440, y=10, w=205, h=62, est='«device»', titulo='Lector de huella (espacios)'),
         dict(id='ctrl', tipo='nodo', x=663, y=10, w=175, h=62, est='«device»', titulo='Controlador de acceso'),
         dict(id='cerr', tipo='nodo', x=915, y=10, w=170, h=62, est='«device»', titulo='Cerradura magnética'),
         dict(id='app', tipo='nodo', x=10, y=140, w=770, est='«server»', titulo='Servidor web y de aplicaciones (laboratorio, Pacheco)', cols=4,
              items=[('«executable» ServidorWeb', 'exe'), ('PresentacionWeb', 'pres'), ('GestionDeInstalaciones', 'ent'), ('GestionDePersonal', 'ent'),
                     ('GestionDeDerechos', 'ent'), ('ControlDeAcceso', 'ent'), ('Reportes', 'ent'), ('Seguridad', 'ent'),
                     ('Notificaciones', 'int'), ('BrokerDeDispositivos', 'int'), ('LibreriaTwofish', 'int'), ('Persistencia', 'per')]),
         dict(id='mail', tipo='nodo', x=825, y=140, w=260, est='«server»', titulo='Servidor de mail (Exchange o Mercury)', items=[('ServidorMail', 'ext')]),
         dict(id='bd1', tipo='nodo', x=60, y=385, w=280, h=100, est='«server»', titulo='Servidor de BD principal'),
         dict(id='b1', tipo='bd', x=140, y=433, w=120, h=44, titulo='BD Control\nde Acceso'),
         dict(id='bd2', tipo='nodo', x=460, y=385, w=280, h=100, est='«server»', titulo='Servidor de BD espejo'),
         dict(id='b2', tipo='bd', x=540, y=433, w=120, h=44, titulo='BD Control\nde Acceso')]
    C = [('pc', 'app', 'linea', 'HTTPS'), ('rfid', 'app', 'linea', 'TCP/IP'), ('huella', 'app', 'linea', 'TCP/IP cifrado (Twofish)'),
         ('app', 'ctrl', 'linea', 'TCP/IP'), ('ctrl', 'cerr', 'linea', 'corte de energía'), ('app', 'mail', 'linea', 'SMTP'),
         ('app', 'bd1', 'linea', 'TCP/IP'), ('app', 'bd2', 'linea', 'TCP/IP'), ('bd1', 'bd2', 'linea', 'Database Mirroring')]
    return componentes(E, 1095, 495, C)


def doc_2024():
    h = cab('Teórico con las respuestas y práctico (vistas arquitectónicas) con una resolución propia', '2º parcial 2024 · Sistema de control de acceso, resuelto',
            '<b class="t">Cómo fue</b><p>En 2024 el 2º parcial se tomó en dos partes. <b>Parte 1, teórico (40 puntos):</b> tres preguntas de desarrollo por tema (15, 15 y 10 puntos); acá van las del tema A de una comisión de la tarde (09/09/2024) '
            'y las del tema B según el preguntero que armaron los alumnos. <b>Parte 2, práctico (60 puntos, 14/09/2024, todos los turnos):</b> las tres vistas arquitectónicas de un sistema de control de acceso '
            '(funcionalidad 15, diseño 30 y despliegue 15). «La interpretación de la consigna es parte de lo que se evalúa.»</p>'
            '<p>El enunciado está pasado de las fotos del grupo; en la tabla de casos de uso se corrigieron los objetivos de los CU 11 y 12, que estaban cruzados.</p>')
    h += '<h2>Teórico · Parte 1</h2><h3>Tema A</h3>' + ''.join(f'<div class="preg"><span class="pts">{p} puntos</span><div class="en">{n}. {en}</div>{r}</div>' for n, p, en, r in CA_TEO_A)
    h += '<h3>Tema B</h3>' + ''.join(f'<div class="preg"><span class="pts">{p} puntos</span><div class="en">{n}. {en}</div>{r}</div>' for n, p, en, r in CA_TEO_B)
    h += """<h2>Práctico · Parte 2 · Enunciado</h2>
    <p><b>Se pide al estudiante que lea y analice atentamente la situación planteada y en base a ello desarrolle las siguientes vistas arquitectónicas:</b></p>
    <ol><li><b>Vista Arquitectónica de la Funcionalidad.</b> Utilizando un diagrama de casos de uso. Justificar la elección de los casos de uso que incluya en la vista. Para construir esta vista elija los casos de uso que considere de los definidos en la lista de casos de uso que tiene disponible. <i>(15 puntos)</i></li>
    <li><b>Vista Arquitectónica del Diseño.</b> Utilizando un diagrama de componentes para modelar los subsistemas, componentes e interfaces relevantes. <i>(30 puntos)</i></li>
    <li><b>Vista Arquitectónica del Despliegue – Nodos y Subsistemas.</b> Utilizando un diagrama de despliegue para modelar la distribución del software (subsistemas y componentes) en los niveles de hardware. <i>(15 puntos)</i></li></ol>
    <h3>Dominio: Sistema de control de acceso</h3>
    <p>Un laboratorio farmacéutico de la Argentina requiere desarrollar un sistema de control de acceso a sus instalaciones en la localidad de Pacheco, provincia de Buenos Aires. Este tipo de sistemas determina quién está autorizado a ingresar a una propiedad o a un área restringida dentro de ella, y brinda diversas técnicas para administrar y controlar ese acceso. '
    'Este sistema permitirá al laboratorio sustituir las cerraduras y llaves tradicionales de las distintas zonas restringidas por seguridad y credenciales electrónicas, que son más difíciles de robar o copiar y requieren validación antes de que una persona pueda obtener acceso.</p>
    <p><b>Principales funciones del sistema</b></p><ul>
    <li><b>Autorización:</b> el rol responsable de la gestión de accesos especificará los derechos de acceso de cada persona a edificios o espacios. Por ejemplo, los empleados estarán autorizados a ingresar a un edificio, pero solo contarán con autorización para ingresar a las zonas restringidas relevantes para su grado o función laboral; algunos empleados podrán acceder a un edificio en particular, pero a ninguno de sus espacios (puede haber registros de acceso a edificios para una persona aunque no tenga ningún acceso a un espacio de ese edificio).</li>
    <li><b>Autenticación:</b> el sistema validará una solicitud de ingreso mediante las credenciales de acceso que presenta la persona; por ejemplo, valida las credenciales con una base de personas autorizadas.</li>
    <li><b>Acceso:</b> cuando el sistema autentica una solicitud, concede acceso abriendo una puerta cerrada.</li>
    <li><b>Gestión:</b> los administradores de acceso administran la base de datos de control de acceso agregando o eliminando personas autorizadas, para que los dispositivos de control de acceso solo validen las solicitudes basadas en información actual.</li>
    <li><b>Informes y reportes:</b> cada vez que una persona solicita acceso, el sistema genera datos que proporcionan información de gestión importante. Los datos del control de acceso a puertas ayudan a supervisar el desempeño de los sistemas a través de informes como: historial de actividad de la puerta (quién abrió una puerta específica y a qué hora) e intentos de acceso no válidos (usuarios que intentan utilizar sus credenciales en un punto de acceso no autorizado).</li></ul>
    <p><b>Configuración de los edificios, espacios y dispositivos de acceso.</b> El laboratorio cuenta con un predio de varias hectáreas donde se ubican distintos edificios, que cuentan con espacios tales como coworking o espacio común de trabajo, laboratorios, oficinas, comedor y salas de servidores, entre otros. El sistema permitirá configurar los edificios y espacios para asignar luego los derechos de acceso.</p>
    <p><b>Componentes de un sistema de control de acceso:</b> credenciales de control de acceso a puertas; lectores de acceso; controladores de control de acceso; cerraduras electrónicas para control de acceso a puertas; software de control de acceso y almacenamiento de datos.</p>
    <ul><li><b>Credenciales:</b> son lo que las personas presentarán a un lector de acceso cuando quieran ingresar al edificio o espacio. Serán de dos tipos: <i>tarjetas de acceso de proximidad</i>, con tecnología RFID (radiofrecuencia), que conceden acceso sin contacto cuando la tarjeta está cerca del lector; y una <i>solución biométrica</i> de huella dactilar.</li>
    <li><b>Lectores de acceso:</b> en las puertas de los edificios y espacios se ubicará un lector que habilitará o denegará el acceso. Se corresponden con las credenciales: lectores de tarjetas RFID (las personas presentan sus credenciales dentro del alcance del lector) y lectores biométricos (la huella se escanea para validarla con la base de datos que contiene la información biométrica).</li>
    <li><b>Controladores de control de acceso:</b> cuando el lector recibe los datos de la credencial, los envía al software de control de acceso para su validación. Si el resultado es positivo, el software envía una señal de «liberación» al controlador para que abra la puerta. El sistema registrará todas las solicitudes de acceso con los datos de la puerta, la identidad de la persona y el tipo de credencial utilizada.</li>
    <li><b>Cerraduras electrónicas:</b> las puertas permanecen cerradas hasta que se validan las credenciales y una señal de liberación las abre. El laboratorio contará con cerraduras magnéticas: un electroimán fijado al marco que se adhiere a una placa metálica de la puerta mientras fluye corriente; cuando se validan las credenciales, el controlador envía una señal que corta la energía y la persona puede abrir.</li></ul>
    <p><b>Política de acceso para el personal del laboratorio.</b> El sistema controlará los accesos según la política <i>control de acceso basado en reglas</i>: se conceden derechos de acceso según el rol de la persona y los espacios específicos a los que está autorizado. Por ejemplo, el rol <i>laboratorista</i> puede acceder al laboratorio 5 (piso 2 del edificio X), al laboratorio 3 (piso 1 del edificio X) y al comedor (planta baja del edificio Y), y a ningún otro espacio ni edificio: Florencia, que tiene ese rol, puede entrar a esos espacios. '
    'Carlos, con rol <i>administrativo</i>, puede acceder al coworking (piso 2 del edificio Y) y al comedor (planta baja del edificio Y), y a ningún otro espacio ni edificio. '
    'Los derechos según roles y espacios pueden variar en el tiempo, y se permiten <b>asignaciones temporales</b> para una persona, independientes del rol: por ejemplo, Florencia puede tener acceso al laboratorio 7 del edificio Z durante un proyecto de investigación. '
    'El sistema notificará diariamente por email, con una semana de anticipación, el vencimiento de las habilitaciones de acceso temporal a los responsables del control de acceso del laboratorio.</p>
    <p><b>Objetivo del producto:</b> procesar y brindar información para gestionar el control de los accesos de personas a las instalaciones (edificios y espacios) de un laboratorio farmacéutico. '
    '<b>Alcances:</b> administración de edificios y espacios; administración de empleados que requieren acceso; administración de derechos de acceso; gestión de accesos a edificios y espacios; generación y emisión de reportes vinculados con autorizaciones y accesos del personal.</p>
    <p><b>Casos de uso</b> (los incluidos alcanzan para construir la vista de funcionalidad; AP: actor principal; AS: actor secundario):</p>"""
    h += tabla(['Caso de uso', 'Objetivo', 'Actores'], CA_CU, 'lcu')
    h += '<p><b>Requerimientos no funcionales significativos para la arquitectura</b></p>' + tabla(['Nº', 'Nombre', 'Descripción', 'Justificación'], CA_RNF, 'rnf sin-spa')
    h += """<h2>Resolución</h2>
    <div class="porque">Una resolución posible, con el formato de los casos resueltos de la cátedra. El enunciado ya da la pista del estilo: tres RNF dicen «aplicación del patrón Broker» para hablar con los lectores y los controladores de las puertas. El resto es un monolito en capas, como el de 2023.</div>
    <h3>1 · Vista de funcionalidad: por qué cada caso de uso</h3>
    <p>Se eligen los casos de uso <b>arquitectónicamente significativos</b>: un ABMC representativo, la transacción central (el intento de acceso), los que resuelven RNF (dispositivos, mail, cifrado, sesión) y un reporte representativo. El diagrama está en la hoja siguiente.</p>"""
    h += tabla(['Caso de uso', 'Justificación'], CA_JUST, 'just')
    cob = ('<table class="cob" style="width:100%;margin-top:3pt"><tr><th>RNF</th>' + ''.join(f'<th>{r}</th>' for r, _ in CA_COB) + '</tr>'
           '<tr><td>Lo resuelven los CU</td>' + ''.join(f'<td>{c}</td>' for _, c in CA_COB) + '</tr></table>')
    h += hoja('1 · Vista arquitectónica de la funcionalidad', cu_acceso(),
              '<p>Los tres roles heredan de Usuario los casos de uso de sesión. Los actores secundarios (en violeta) son el hardware y el servidor de mail de los RNF. El CU 29 no tiene actor principal: lo dispara el sistema todos los días. '
              '<b>Control:</b> cada RNF significativo queda cubierto por al menos un caso de uso de la vista (el 6 se resuelve sobre todo en el despliegue).</p>' + cob, alto=118)
    nota = """<ul><li><b>Layered (en capas):</b> presentación web, lógica de negocio, persistencia y datos; cada capa usa solo las interfaces de la de abajo.</li>
    <li><b>Broker:</b> el subsistema <i>BrokerDeDispositivos</i> es el intermediario con el hardware. Tiene un <b>proxy por tipo de dispositivo</b> (lector RFID, lector de huella, controlador de puerta) que traduce su protocolo: el broker recibe la lectura, la pasa a <i>ControlDeAcceso</i> (IControlAcceso) y, si se valida, manda la señal de liberación al controlador (IDispositivos). Así se suma otro tipo de lector sin tocar la lógica (RNF 2, 3 y 4). La librería <b>Twofish</b> descifra los datos de la huella (RNF 5).</li>
    <li><b>N-Tier cliente-servidor:</b> la vista de ejecución: navegador → servidor web y de aplicaciones → servidor de base de datos.</li>
    <li>Subsistemas de negocio <b>por dominio</b>; <i>Notificaciones</i> tiene el componente de interfaz con el servidor de mail (RNF 7) y <i>Seguridad</i> maneja usuarios, permisos y sesiones (RNF 8).</li></ul>"""
    h += hoja('2 · Vista arquitectónica del diseño: estilos, subsistemas, componentes e interfaces', diseno_acceso(), nota, alto=116)
    nota = """<ul><li>Todo el software corre en el <b>servidor web y de aplicaciones</b> del laboratorio; la administración se hace desde un navegador (RNF 1).</li>
    <li>Los <b>lectores</b> mandan las lecturas por la red interna al broker (la de huella, cifrada con Twofish: RNF 5) y el servidor manda la señal al <b>controlador de acceso</b>, que corta la energía de la <b>cerradura magnética</b>. Todo en menos de 3 segundos (RNF 9).</li>
    <li><b>Dos servidores de base de datos</b> con la base espejada (Database Mirroring): si uno se cae, el otro sigue dando servicio 7×24 (RNF 6).</li>
    <li>El <b>servidor de mail</b> (Exchange o Mercury) envía los avisos de vencimiento por SMTP (RNF 7).</li></ul>"""
    h += hoja('3 · Vista arquitectónica del despliegue: nodos y componentes', despliegue_acceso(), nota, alto=124)
    return h
