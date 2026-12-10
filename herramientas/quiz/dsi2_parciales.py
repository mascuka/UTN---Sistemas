"""DSI · 2º parcial: el parcial de 2023 (App de figuritas) y el «tipo parcial» de 2025 (Consultorio de Salud Mental),
transcriptos y resueltos.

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
