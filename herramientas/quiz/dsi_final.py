#!/usr/bin/env python3
"""DSI · Final del 21/04/2026 (Sistema de alarma y monitoreo IP CAM, con microservicios): enunciado transcripto y una
resolución propia, con el formato de los casos resueltos de la cátedra.

El enunciado llegó escaneado (en blanco, sin datos de nadie). La cátedra da la descomposición en subdominios y la vista de
funcionalidad; se pide justificar los casos de uso de esa vista, la vista de diseño detallada (componentes) y el despliegue.

Arma material/diseno-de-sistemas-de-informacion/final/final-2026-04-21-ipcam-resuelto.pdf.
Desde la raíz:  python3 herramientas/quiz/dsi_final.py
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from aco import html_a_pdf, RAIZ                      # noqa: E402
import aco_parciales_2023 as A                        # noqa: E402
import dsi1_parciales as P1                           # noqa: E402
import dsi2_parciales as P                            # noqa: E402
from dsi_diagramas import casos_de_uso, componentes   # noqa: E402

DEST = os.path.join(RAIZ, 'material', 'diseno-de-sistemas-de-informacion', 'final', 'final-2026-04-21-ipcam-resuelto.pdf')

GLOS = [('Movimiento', 'grabación de duración finita en la que se observan cambios en los fotogramas de video según una configuración de sensibilidad establecida.'),
        ('Algoritmo de Machine Learning', 'algoritmos que reciben y analizan datos de entrada para predecir los valores de salida. El algoritmo identifica patrones en los datos, aprende de las observaciones y hace predicciones.'),
        ('Interfaz de Programación de Aplicaciones (API)', 'conjunto de métodos que ofrece cierta biblioteca para ser utilizado por otro software como una capa de abstracción.'),
        ('Producto de software', 'sinónimo de sistema y de aplicación.'),
        ('Smartphone', 'teléfono móvil con capacidades de computación avanzadas (navegar por internet, ejecutar aplicaciones, funciones multimedia), similar a una computadora personal. También se lo llama dispositivo.'),
        ('App', 'aplicación.'), ('N/A', 'no aplica.'), ('AP / AS', 'actor principal / actor secundario.'), ('SPA', 'significativo para la arquitectura.')]

ADM, VIG, USU = 'AP: Administrador de APP IPCAM', 'AP: Vigilante', 'AP: Usuario'
CU = [
    ('1. Registrar nivel de sensibilidad', 'Dar de alta un valor posible de sensibilidad para permitir la configuración de sensibilidad en la detección de un movimiento.', ADM),
    ('2. Modificar nivel de sensibilidad', 'Actualizar los datos permitidos de un nivel de sensibilidad.', ADM),
    ('3. Consultar nivel de sensibilidad', 'Visualizar los datos de un nivel de sensibilidad.', ADM),
    ('4. Eliminar nivel de sensibilidad', 'Dar de baja un valor de nivel de sensibilidad para que no pueda ser usado en las siguientes configuraciones.', ADM),
    ('5 a 8. Registrar, Modificar, Consultar y Eliminar tipo de sitio de vigilancia', 'ABMC de los tipos de sitio de vigilancia, para permitir la configuración de sitios de vigilancia.', ADM),
    ('9. Registrar sitio de vigilancia', 'Registrar un lugar y su ubicación para ser identificado como sitio de vigilancia.', VIG),
    ('10, 11. Modificar y Consultar sitio de vigilancia', 'Actualizar o visualizar los datos permitidos de un sitio de vigilancia.', VIG),
    ('12. Eliminar sitio de vigilancia', 'Marcar un sitio de vigilancia como eliminado, para que no pueda ser monitoreado.', VIG),
    ('13. Registrar zona de vigilancia', 'Registrar los datos de una zona de vigilancia para un sitio de vigilancia preexistente.', VIG),
    ('14 a 16. Modificar, Consultar y Eliminar zona de vigilancia', 'Actualizar, visualizar o dar de baja una zona de vigilancia (para que ya no pueda ser monitoreada).', VIG),
    ('17. Registrar periodo de vigilancia', 'Registrar el periodo de vigilancia para un sitio de vigilancia, indicando hora desde y hasta para cada día de la semana.', VIG),
    ('18 a 20. Modificar, Consultar y Eliminar periodo de vigilancia', 'ABMC de los periodos de vigilancia de un sitio.', VIG),
    ('21. Registrar cuenta', 'Registrar una cuenta con los datos del usuario seleccionando el tipo de plan deseado.', USU),
    ('22 a 24. Modificar, Consultar y Eliminar cuenta', 'Actualizar o visualizar los datos de la cuenta y el tipo de plan elegido, o darla de baja para que no pueda ser usada para monitoreo.', USU),
    ('25. Registrar cuenta con Google', 'Registrar cuenta de usuario, validando las credenciales a través del servicio provisto por Google.', 'AP: Usuario<br>AS: Autenticación Google'),
    ('26. Iniciar sesión', 'Iniciar una sesión del sistema validando los permisos del usuario. Alternativamente el inicio de sesión puede hacerse con la cuenta de Google del usuario.', 'AP: Usuario<br>AS: Servicio Autenticación Google'),
    ('27. Cerrar sesión', 'Cerrar la sesión del usuario.', USU),
    ('28. Establecer dispositivo como cámara', 'Configurar dispositivo en modo cámara asociándole un sitio y zona donde estará ubicado. Solicitar permisos de acceso a cámara y micrófono.', VIG),
    ('29. Establecer cámara activa de dispositivo', 'Seleccionar la cámara activa para un dispositivo en caso de que el dispositivo posea cámara delantera y trasera.', VIG),
    ('30. Establecer dispositivo como monitor', 'Configurar un dispositivo en modo monitor para que pueda acceder a cada sitio de vigilancia y monitorear las cámaras.', VIG),
    ('31. Registrar plan de vigilancia', 'Dar de alta un plan de vigilancia indicando las limitaciones de uso y precio.', ADM),
    ('32 a 34. Modificar, Consultar y Eliminar plan de vigilancia', 'Actualizar o visualizar un plan de vigilancia, o darlo de baja para que no pueda ser seleccionado en las futuras cuentas.', ADM),
    ('35. Activar streaming de vigilancia', 'Acceder al video que se está grabando en ese momento de una cámara particular.', VIG),
    ('36. Detectar movimiento', 'Analizar los cuadros de video y según niveles de sensibilidad registrar en el dispositivo cámara un video con fecha y hora actual. Llama al CU 37 Sincronizar movimiento para enviar y registrar el movimiento en el servidor.', 'AP: N/A<br>AS: Dispositivo Cámara'),
    ('37. Sincronizar movimiento', 'Registrar un movimiento en el servidor asignándole una url privada, notificando al dispositivo monitor por los medios habilitados. Llama al CU 38 Almacenar video de movimiento para guardar el video del movimiento.', 'AS: Dispositivo Monitor'),
    ('38. Almacenar video de movimiento', 'Guardar el video del movimiento en el repositorio de archivos asignándole una url privada.', 'N/A'),
    ('39. Visualizar movimiento', 'Abrir y reproducir el video de un movimiento.', VIG),
    ('40. Clasificar movimiento', 'Marcar un movimiento según sea positivo o falso positivo; de esta forma se va entrenando un algoritmo de machine learning que contribuye a disminuir el registro de eventos que no deberían considerarse movimientos.', VIG),
    ('41. Guardar movimiento', 'Marcar el movimiento para que no sea eliminado dentro de los 7 días incluyendo un título y descripción.', VIG),
    ('42. Generar url pública del movimiento', 'Generar una url pública para el movimiento registrado. Se extiende con el CU 49 Publicar movimiento en redes sociales.', VIG),
    ('43. Caducar movimientos', 'Eliminar el video del movimiento que tenga más de 7 días de antigüedad (la historia del movimiento no se pierde, sí el video).', 'N/A'),
    ('44. Medir salud de dispositivo', 'Registrar los valores censados (nivel de batería, nivel de señal de conexión, cantidad de fotogramas registrados por segundo y cantidad de decibeles por segundo) para un dispositivo cámara cada 5 minutos.', 'AP: N/A<br>AS: Dispositivo Cámara'),
    ('45. Verificar movimiento positivo', 'Marcar aquellos movimientos como positivos si ya han sido vistos por el usuario pasados 3 días desde su creación.', 'N/A'),
    ('46. Generar reporte de salud por dispositivo', 'Mostrar gráficas para cada variable censada de un dispositivo cámara en un periodo de tiempo.', VIG),
    ('47. Generar reporte de movimientos por sitio', 'Mostrar listado de movimientos por sitio de vigilancia en un periodo de tiempo, excluyendo los falsos positivos.', VIG),
    ('48. Generar reporte de movimientos «falso positivo»', 'Mostrar listado de movimientos marcados como falsos positivos en un periodo de tiempo.', VIG),
    ('49. Publicar movimiento en redes sociales', 'Publicar el link público del movimiento en una publicación para compartir por redes sociales de Meta (Facebook, Instagram y/o WhatsApp).', 'AP: Vigilante<br>AS: Servicio Publicación Meta'),
]

RNF = [
    ('1', 'Arquitectura web', 'Las funcionalidades relacionadas a la administración del sistema deben desarrollarse en un entorno web.', 'Sí', 'El lenguaje de programación a utilizar debe ser compatible con la arquitectura web.'),
    ('2', 'Arquitectura mobile', 'Se dispondrá de una aplicación móvil que dará soporte al funcionamiento de un dispositivo como cámara IP de vigilancia, para llevar a cabo el seguimiento de lo que sucede en un espacio determinado en tiempo real, o como monitor para controlar y ver cada uno de los dispositivos establecidos como cámara, asociados a la cuenta.', 'Sí',
     'Se utilizará un lenguaje de programación mobile que permita proveer las funcionalidades descriptas y sea compatible con los sistemas operativos móviles definidos (ver RNF 4).'),
    ('3', 'Internet Wi-Fi', 'Para garantizar el funcionamiento de la aplicación se requiere disponibilidad de conexión a Internet Wi-Fi, 3G o 4G.', 'Sí', 'Los dispositivos deben soportar conexión a Internet Wi-Fi, 3G o 4G, que debe estar disponible para que la aplicación funcione.'),
    ('4', 'Sistema operativo mobile', 'La aplicación debe ser desarrollada para los sistemas operativos Android 16 e iOS 26 o superior.', 'Sí', 'El desarrollo de la aplicación móvil deberá contemplar restricciones y facilidades de las versiones de ambos sistemas operativos sobre los cuales debe desplegarse.'),
    ('5', 'Alta de usuarios con Google', 'Una cuenta de usuario se podrá dar de alta utilizando el servicio de autenticación de Google. Un usuario podrá loguearse utilizando el servicio de autenticación de Google.', 'Sí',
     'Se deberá desarrollar componentes que resuelvan la comunicación con la API provista por Google para permitir la creación de la cuenta así como la autenticación y manipulación de los datos de usuarios.'),
    ('6', 'Permisos de acceso a funcionalidades del dispositivo móvil', 'En cualquiera de los planes elegidos la aplicación solicitará permisos de almacenamiento, acceso a cámara y micrófono del dispositivo móvil para las transmisiones en tiempo real.', 'No',
     'Los mecanismos para el acceso a las funcionalidades de los dispositivos vienen resueltos con el lenguaje de programación elegido.'),
    ('7', 'Sincronización con el servidor central', 'Todos los videos permanecen en la memoria del dispositivo hasta que puedan ser enviados al servidor central en la nube. En caso de no tener acceso a internet serán descartados luego del 3er intento de sincronización. Una vez restablecida la conexión el movimiento se registra en el servidor.', 'Sí',
     'Se deberá indicar en el código de la aplicación que, cada vez que se detecte un movimiento, la aplicación permanezca verificando la conexión a Internet hasta que esté disponible para la sincronización.'),
    ('8', 'Notificación de detección de movimiento', 'Cada vez que se produce un movimiento y es registrado en el servidor, se notificará con una notificación push al dispositivo Monitor si corresponde.', 'Sí', 'Se deberá desarrollar un módulo que resuelva la generación y envío de las notificaciones push.'),
    ('9', 'Compartir movimientos en redes sociales de Meta', 'Los movimientos guardados pueden ser compartidos desde la cuenta del usuario mediante un enlace a WhatsApp, Facebook y/o Instagram, que se hacen por una única API provista por Meta.', 'Sí',
     'La implementación de este requerimiento se llevará a cabo utilizando una API provista por Meta, que será integrada a nuestro sistema para la utilización de este servicio de publicación en las tres redes sociales de Meta.'),
    ('10', 'Uso de servidores cloud', 'Para simplificar el despliegue, lograr una escalabilidad rápida con una menor inversión inicial se ha solicitado que el software sea desplegado en un solo servidor en la nube.', 'Sí',
     'Se deberá hacer uso del patrón <b>Multiple Service per Host</b> para garantizar el despliegue de los servicios deseados.'),
]

SUBDOMINIOS = [('Núcleo (core)', 'Aprendizaje sobre movimientos', 'ServicioAprendizaje', 'Clasificación de movimientos (positivo o falso positivo) y entrenamiento del modelo de machine learning. CU 40 y 45.'),
               ('Núcleo (core)', 'Gestión de movimientos', 'ServicioMovimientos', 'Registro de movimientos, video con url privada, guardar, url pública, caducidad y reportes de movimientos. CU 37, 38, 39, 41 a 43, 47 y 48.'),
               ('Soporte', 'Lugares de vigilancia', 'ServicioLugaresVigilancia', 'Tipos de sitio, sitios, zonas y niveles de sensibilidad. CU 1 a 16.'),
               ('Soporte', 'Cámaras', 'ServicioCamaras', 'Dispositivos en modo cámara o monitor, cámara activa, streaming y salud (mediciones y desconexiones). CU 28 a 30, 35, 44 y 46.'),
               ('Soporte', 'Planes de vigilancia', 'ServicioPlanesVigilancia', 'Planes de vigilancia y los periodos (horarios por día) de cada sitio. CU 17 a 20 y 31 a 34.'),
               ('Soporte', 'Tipos de cuentas de usuario', 'ServicioTiposCuenta', 'Planes free y premium: dispositivos, segundos de grabación, HD, cantidad de planes de vigilancia y precio.'),
               ('Genérico', 'Usuarios', 'ServicioUsuarios', 'Cuentas, perfiles, permisos y sesiones. CU 21 a 27.'),
               ('Genérico', 'Integración con Google', 'ServicioIntegracionGoogle', 'Alta e inicio de sesión con la cuenta de Google (RNF 5).'),
               ('Genérico', 'Integración con Meta', 'ServicioIntegracionMeta', 'Publicación en Facebook, Instagram y WhatsApp con la API de Meta (RNF 9).'),
               ('Genérico', 'Notificaciones push', 'ServicioNotificacionesPush', 'Generación y envío de las notificaciones push al monitor (RNF 8).')]

JUST = [
    ('1 a 4. ABMC de nivel de sensibilidad',
     'ABMC representativo: resuelve el acceso a la base de datos, las pantallas web de administración (RNF 1) y los algoritmos de alta, baja, modificación y consulta, y define cómo se hacen los demás ABMC (tipos de sitio, sitios, zonas, periodos y planes). '
     'Además el nivel de sensibilidad es lo que usa la detección: fija los umbrales del algoritmo en cada zona.'),
    ('26. Iniciar sesión', 'Manejo de usuarios, perfiles, permisos y sesiones, con la alternativa de la cuenta de Google (RNF 5, actor secundario). Al iniciar sesión se valida que una cuenta free no supere el máximo de dispositivos del plan.'),
    ('36. Detectar movimiento',
     'Es el corazón del producto y corre en el celular en modo cámara (RNF 2 y 4): cada 10 segundos analiza los fotogramas con inteligencia artificial según la sensibilidad de la zona y graba el movimiento con la duración que permite el plan. No tiene actor principal (lo dispara el dispositivo); el actor secundario es el Dispositivo Cámara.'),
    ('37. Sincronizar movimiento (extiende al 36)',
     'Resuelve la comunicación con el servidor central: guarda el video en memoria y reintenta hasta 3 veces si no hay conexión (RNF 3 y 7), registra el movimiento como Detectado y avisa por push al dispositivo monitor (RNF 8, actor secundario).'),
    ('38. Almacenar video de movimiento (incluido por el 37)', 'Guarda el video en el repositorio de archivos con una url privada: define cómo se maneja el volumen de videos, separado de los datos del movimiento.'),
    ('40. Clasificar movimiento', 'Es del otro subdominio núcleo: marcar un movimiento como falso positivo entrena el algoritmo de machine learning que reduce los eventos que no son movimientos.'),
    ('42. Generar url pública y 49. Publicar movimiento en redes sociales (extiende al 42)',
     'Compartir un movimiento guardado con un link público y publicarlo en Facebook, Instagram o WhatsApp con la única API de Meta (RNF 9, actor secundario).'),
    ('44. Medir salud de dispositivo', 'Proceso automático en cada cámara cada 5 minutos (batería, señal, fotogramas por segundo y decibeles): mucho volumen de datos que llega por la red. Es la base del reporte de salud.'),
    ('46. Generar reporte de salud por dispositivo', 'Reporte representativo: gráficas por variable censada en un periodo, desde la web y desde el monitor (RNF 1 y 2). Define cómo se hacen los reportes de movimientos (47 y 48).'),
]

MS = [('Movimientos', 'BD\nMovimientos'), ('Aprendizaje', 'BD\nAprendizaje'), ('LugaresVigilancia', 'BD\nLugares'), ('Camaras', 'BD\nCámaras'),
      ('PlanesVigilancia', 'BD\nPlanes'), ('TiposCuenta', 'BD Tipos\nde cuenta'), ('Usuarios', 'BD\nUsuarios')]
INTEG = ['ServicioIntegracionGoogle', 'ServicioIntegracionMeta', 'ServicioNotificacionesPush']


def cu_ipcam():
    A = {'adm': (330, 120, 'Administrador\nde APP IPCAM'), 'vig': (560, 120, 'Vigilante'), 'usu': (440, 300, 'Usuario'),
         'meta': (955, 330, 'Servicio\nPublicación Meta', True), 'google': (955, 450, 'Servicio\nAutenticación\nGoogle', True),
         'cam': (70, 560, 'Dispositivo\nCámara', True), 'mon': (560, 745, 'Dispositivo\nMonitor', True)}
    C = {'c1': (110, 50, '1. Registrar nivel\nde sensibilidad', 160), 'c2': (110, 135, '2. Modificar nivel\nde sensibilidad', 160),
         'c3': (110, 220, '3. Consultar nivel\nde sensibilidad', 160), 'c4': (110, 305, '4. Eliminar nivel\nde sensibilidad', 160),
         'c46': (790, 50, '46. Generar reporte de\nsalud por dispositivo', 190), 'c40': (800, 150, '40. Clasificar\nmovimiento', 150),
         'c42': (600, 330, '42. Generar url pública\ndel movimiento', 190), 'c49': (800, 250, '49. Publicar movimiento\nen redes sociales', 190),
         'c26': (640, 450, '26. Iniciar sesión', 150), 'c44': (270, 450, '44. Medir salud\nde dispositivo', 160),
         'c36': (270, 640, '36. Detectar\nmovimiento', 150), 'c37': (560, 640, '37. Sincronizar\nmovimiento', 160), 'c38': (840, 640, '38. Almacenar video\nde movimiento', 180)}
    R = [('adm', x, 'a') for x in ('c1', 'c2', 'c3', 'c4')] + [('vig', x, 'a') for x in ('c46', 'c40', 'c42', 'c49')]
    R += [('adm', 'usu', 'g'), ('vig', 'usu', 'g'), ('c49', 'meta', 'a'), ('c49', 'c42', 'e'), ('usu', 'c26', 'a'), ('c26', 'google', 'a'),
          ('c44', 'cam', 'a'), ('c36', 'cam', 'a'), ('c37', 'c36', 'e'), ('c37', 'c38', 'i'), ('c37', 'mon', 'a')]
    return casos_de_uso(A, C, R, 1010, 800)


def global_ipcam():
    E = [dict(id='app', tipo='sub', x=10, y=90, w=180, h=46, titulo='AppMovilIPCam'),
         dict(id='web', tipo='sub', x=10, y=250, w=180, h=46, titulo='WebUIIPCam'),
         dict(id='gwm', tipo='gw', x=225, y=98, w=200, titulo='MobileAPIGateway'),
         dict(id='gww', tipo='gw', x=225, y=258, w=200, titulo='WebAPIGateway'),
         dict(id='ext', tipo='grupo', x=10, y=420, w=185, titulo='Externos',
              items=[('APIGoogleAuth', 'ext'), ('APIMeta', 'ext'), ('ServicioPushProveedor', 'ext')]),
         dict(id='gwp', tipo='gw', x=225, y=470, w=200, titulo='PublicAPIGateway')]
    for i, (n, bd) in enumerate(MS):
        E.append(dict(id=n, tipo='ms', x=520, y=8 + i * 56, w=300, h=46, titulo='Servicio' + n, bd=bd))
    for i, n in enumerate(INTEG):
        E.append(dict(id=n, tipo='ms', x=520, y=412 + i * 50, w=240, h=42, titulo=n))
    C = [('app', 'gwm', 'nav'), ('web', 'gww', 'nav'), ('ext', 'gwp', 'nav')]
    C += [('gwm', n, 'nav') for n in ('Movimientos', 'Aprendizaje', 'LugaresVigilancia', 'Camaras', 'PlanesVigilancia', 'Usuarios')]
    C += [('gww', n, 'nav') for n, _ in MS]
    C += [('gwp', n, 'nav') for n in INTEG]
    return componentes(E, 830, 570, C)


def detallado_ipcam():
    E = [dict(id='app', tipo='sub', x=10, y=10, w=520, titulo='AppMovilIPCam (Android 16 / iOS 26)', cols=3,
              items=['PresMobileLogin', 'PresMobileCamara', 'PresMobileMonitor', 'PresMobileStreaming', ('DetectorMovimiento', 'ent'), ('AlmacenLocalVideos', 'per'),
                     ('SincronizadorMovimientos', 'ent'), ('MedidorSalud', 'ent'), ('ReceptorPush', 'int')]),
         dict(id='web', tipo='sub', x=545, y=10, w=330, titulo='WebUIIPCam', cols=2,
              items=['PresWebLogin', 'PresWebAdministracion', 'PresWebSitiosYZonas', 'PresWebMovimientos', 'PresWebReportes', 'PresWebCuenta']),
         dict(id='gwm', tipo='gw', x=890, y=12, w=205, titulo='MobileAPIGateway'),
         dict(id='gww', tipo='gw', x=890, y=50, w=205, titulo='WebAPIGateway'),
         dict(id='gwp', tipo='gw', x=890, y=88, w=205, titulo='PublicAPIGateway')]
    comps = {'Movimientos': ['Movimiento', 'EstadoMovimiento', 'ComparticionMovimiento', 'CaducadorMovimientos', 'GeneradorReportesMovimientos', ('RepositorioVideos', 'per'), 'PersistenciaMovimientos'],
             'Aprendizaje': ['ClasificacionMovimiento', 'ModeloML', 'EntrenadorModelo', 'VerificadorPositivos', 'PersistenciaAprendizaje'],
             'LugaresVigilancia': ['TipoSitio', 'SitioVigilancia', 'ZonaVigilancia', 'NivelSensibilidad', 'PersistenciaLugares'],
             'Camaras': ['Dispositivo', 'ConfiguracionCamara', 'MedicionSalud', 'GeneradorReporteSalud', 'ServidorStreaming', 'PersistenciaCamaras'],
             'PlanesVigilancia': ['PlanVigilancia', 'PeriodoVigilancia', 'PersistenciaPlanes'],
             'TiposCuenta': ['TipoCuenta', 'LimiteDePlan', 'PersistenciaTiposCuenta'],
             'Usuarios': ['Usuario', 'Cuenta', 'Perfil', 'Sesion', 'PersistenciaUsuarios']}
    I = []
    pos = {'Movimientos': (10, 180, 205), 'Aprendizaje': (282, 180, 160), 'LugaresVigilancia': (554, 180, 160), 'Camaras': (826, 180, 185),
           'PlanesVigilancia': (10, 425, 110), 'TiposCuenta': (282, 425, 110), 'Usuarios': (554, 425, 160)}
    for n, bd in MS:
        x, y, h = pos[n]
        E.append(dict(id=n, tipo='ms', x=x, y=y, w=262, h=h, titulo='Servicio' + n, bd=bd, items=comps[n]))
        I.append((n, 'arriba', .5, f'I{n}RestAPI'))
    integ = {'ServicioIntegracionGoogle': ['LibreriaGoogleAuth', 'InterfazGoogleAuth'], 'ServicioIntegracionMeta': ['GeneradorPublicacion', 'InterfazMetaAPI'],
             'ServicioNotificacionesPush': ['GeneradorNotificacionPush', 'InterfazServicioPush']}
    for i, n in enumerate(INTEG):
        E.append(dict(id=n, tipo='ms', x=10 + i * 272, y=622, w=262, h=88, titulo=n, items=integ[n]))
        I.append((n, 'arriba', .5, 'I' + n.replace('Servicio', '') + 'API'))
    I.append(('app', 'abajo', .5, 'IMobileAPI')); I.append(('web', 'abajo', .85, 'IWebAPI'))
    E.append(dict(id='nota', tipo='grupo', x=830, y=450, w=260, h=110, titulo='Nota'))
    s = componentes(E, 1100, 716, [], I)
    nota = ("<text x='840' y='488' font-size='8.4' fill='#334155'>Las flechas de los gateways a cada</text>"
            "<text x='840' y='500' font-size='8.4' fill='#334155'>servicio están en el diseño global.</text>"
            "<text x='840' y='516' font-size='8.4' fill='#334155'>Cada servicio expone su RestAPI y</text>"
            "<text x='840' y='528' font-size='8.4' fill='#334155'>tiene su propia base de datos; los</text>"
            "<text x='840' y='540' font-size='8.4' fill='#334155'>videos van al repositorio de archivos.</text>")
    return s.replace('</svg>', nota + '</svg>')


def despliegue_ipcam():
    E = [dict(id='celc', tipo='nodo', x=10, y=10, w=300, titulo='Smartphone en modo cámara', cols=2,
              items=[('«executable» AppIPCam', 'exe'), 'PresMobileCamara', ('DetectorMovimiento', 'ent'), ('AlmacenLocalVideos', 'per'), ('SincronizadorMovimientos', 'ent'), ('MedidorSalud', 'ent')]),
         dict(id='celm', tipo='nodo', x=330, y=10, w=300, titulo='Smartphone en modo monitor', cols=2,
              items=[('«executable» AppIPCam', 'exe'), 'PresMobileMonitor', 'PresMobileStreaming', ('ReceptorPush', 'int')]),
         dict(id='push', tipo='nodo', x=650, y=10, w=210, est='«server»', titulo='Servicio de notificaciones push', items=[('ServicioPushProveedor', 'ext')]),
         dict(id='host', tipo='nodo', x=10, y=200, w=840, est='«server»', titulo='Servidor en la nube (Multiple Services per Host)', cols=4,
              items=[('«executable» ServidorWeb', 'exe'), ('WebUIIPCam', 'pres'), 'MobileAPIGateway', 'WebAPIGateway', 'PublicAPIGateway',
                     ('ServicioMovimientos', 'ent'), ('ServicioAprendizaje', 'ent'), ('ServicioLugaresVigilancia', 'ent'), ('ServicioCamaras', 'ent'),
                     ('ServicioPlanesVigilancia', 'ent'), ('ServicioTiposCuenta', 'ent'), ('ServicioUsuarios', 'ent'),
                     ('ServicioIntegracionGoogle', 'int'), ('ServicioIntegracionMeta', 'int'), ('ServicioNotificacionesPush', 'int'),
                     ('«BD» Movimientos', 'per'), ('«BD» Aprendizaje', 'per'), ('«BD» Lugares', 'per'), ('«BD» Cámaras', 'per'),
                     ('«BD» Planes', 'per'), ('«BD» Tipos de cuenta', 'per'), ('«BD» Usuarios', 'per'), ('RepositorioDeVideos', 'per')]),
         dict(id='google', tipo='nodo', x=880, y=10, w=210, est='«server»', titulo='Servidores de Google', items=[('APIGoogleAuth', 'ext')]),
         dict(id='meta', tipo='nodo', x=880, y=150, w=210, est='«server»', titulo='Servidores de Meta', items=[('APIMeta', 'ext')]),
         dict(id='pc', tipo='nodo', x=880, y=300, w=210, titulo='PC o celular (web)', items=[('«executable» Navegador', 'exe')])]
    C = [('celc', 'host', 'linea', 'HTTPS (Wi-Fi, 3G o 4G)'), ('celm', 'host', 'linea', 'HTTPS / streaming'), ('pc', 'host', 'linea', 'HTTPS'),
         ('host', 'google', 'linea', 'HTTPS'), ('host', 'meta', 'linea', 'HTTPS'), ('host', 'push', 'linea', 'HTTPS'), ('push', 'celm', 'linea', 'push')]
    return componentes(E, 1100, 420, C)


def cab(sub, tit, info):
    return f'<div class="cab"><small>Diseño de Sistemas de Información · Final</small><h1>{tit}</h1><p>{sub}</p></div><div class="enun">{info}</div>'


def doc():
    h = cab('Enunciado transcripto y una resolución propia con microservicios', 'Final 21/04/2026 · Sistema de alarma y monitoreo IP CAM, resuelto',
              '<b class="t">Cómo fue</b><p>Un solo ejercicio práctico de <b>100 puntos</b>, con un mínimo en cada consigna (10, 25 y 15 puntos): «lea y analice atentamente la situación planteada y en base a ello diseñe las siguientes vistas arquitectónicas utilizando un estilo arquitectónico de microservicios». '
              'La cátedra da la descomposición en subdominios y la vista de funcionalidad; se pide justificarla y armar el diseño detallado y el despliegue. Es el práctico del 2º parcial, entero.</p>'
              '<table><tr><th>Consigna</th><th>Puntaje máx./mín.</th></tr>'
              '<tr><td style="text-align:left">1. Dada la vista arquitectónica de la funcionalidad presentada, justifique la inclusión de cada caso de uso en esta vista.</td><td>20 / 10</td></tr>'
              '<tr><td style="text-align:left">2. Vista de diseño detallada, utilizando un diagrama de componentes.</td><td>50 / 25</td></tr>'
              '<tr><td style="text-align:left">3. Vista de despliegue: distribución de software en hardware.</td><td>30 / 15</td></tr></table>'
              '<p>El enunciado está pasado del escaneo que circuló (en blanco). Algunos ABMC de la lista se agruparon en una fila.</p>')
    h += '<h2>Enunciado</h2><h3>Glosario</h3><ul class="glos">' + ''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in GLOS) + '</ul>'
    h += """<h3>Descripción del caso de estudio</h3>
    <p>Una empresa emergente de la ciudad de Córdoba decidió invertir en una solución económica alternativa a los sistemas de alarma y monitoreo privados de costo elevado: una aplicación móvil, <b>IPCam</b>, que convierte un smartphone en una cámara de vigilancia (Android o iOS). Permite seguir en tiempo real lo que sucede en un espacio, como una habitación de una casa o un negocio. Los datos que captura con la cámara y el micrófono se envían a un servidor central, y desde cualquier dispositivo o página web se pueden consultar. Requiere acceso a una red Wi-Fi, 3G o 4G para enviar en tiempo real lo que está capturando.</p>
    <p>IPCam se descarga desde el store de Android o iOS. Una vez instalada se crea una cuenta de usuario (email, nombre y apellido), que permite acceder desde cualquier otro dispositivo al video en tiempo real y demás opciones de configuración. Hay dos <b>planes de usuario</b>: <b>free</b> (gratuito: 1 dispositivo funcionando como cámara, hasta 12 s de grabación por movimiento y un único plan de vigilancia) y <b>premium</b> (precio anual, dispositivos ilimitados, resolución HD, hasta 30 s de grabación por movimiento y hasta 30 planes de vigilancia). En ambos casos la app solicita permisos de almacenamiento, cámara y micrófono. Creada y validada la cuenta, el usuario configura la vigilancia. Al iniciar sesión se valida que una cuenta gratuita no supere el máximo de dispositivos permitido; si lo supera, falla el inicio de sesión.</p>
    <p><b>App Monitor.</b> El dispositivo monitor controla y ve cada uno de los dispositivos establecidos como cámara y asociados a la cuenta. Si el dispositivo se establece como monitor, el sistema solicita registrar y configurar un sitio de vigilancia: nombre, descripción, dirección y tipo de sitio (Hogar, Comercio o Depósito). Los sitios se pueden sectorizar en una o más zonas, con número, superficie y nivel de sensibilidad al movimiento (alta, media o baja). Se puede automatizar la vigilancia definiendo, según los planes de vigilancia disponibles para la cuenta, un <b>periodo de vigilancia</b>: un horario por cada día de la semana en que estará habilitada la detección de movimiento en cada sitio. Desde el monitor se puede elegir cualquier cámara de la cuenta, activar el streaming en tiempo real y cambiar entre la cámara trasera o delantera del dispositivo.</p>
    <p><b>App Cámara.</b> Si al iniciar la aplicación el dispositivo se establece como cámara, se indica un nombre para la cámara, el sitio y la zona de vigilancia en la que estará ubicada. Además se puede establecer la cámara activa (delantera o trasera), habilitar o deshabilitar el micrófono, la resolución HD y la detección y registro de movimiento.</p>
    <p><b>Detección de movimientos.</b> Finalizada la configuración, si está activada la detección, IPCam comienza a grabar. Los videos se analizan cada 10 segundos en busca de cambios en los fotogramas mediante un algoritmo de inteligencia artificial que, con determinados umbrales, establece si hubo o no movimiento; los umbrales varían según la sensibilidad configurada para cada zona. Si no hay movimiento, los últimos 10 segundos se descartan; si lo hay, se guarda el video, de entre 2 segundos y el máximo del plan. Los videos permanecen en la memoria del dispositivo hasta que se puedan enviar al servidor central; si no hay internet, se descartan luego del 3er intento de sincronización y nunca se registra el movimiento. Con conexión, el video se envía al servidor y se crea un movimiento en estado <b>Detectado</b>, con la url de la ubicación del video dentro de un repositorio de archivos, y se envía una notificación push al monitor (si las notificaciones están habilitadas para la zona). Cada movimiento queda asociado a la zona donde se produjo, con fecha y hora de creación, duración y la cámara que lo detectó.</p>
    <p>Al recibir la notificación, el usuario puede reproducir el video (queda registrado que fue visto) y marcarlo como <b>negativo</b> si se trata, por ejemplo, de la mascota o de un cambio de iluminación o un reflejo: así se entrena un algoritmo de machine learning que disminuye los eventos que no deberían considerarse movimientos. Si pasados 3 días de visto no se clasificó como negativo, pasa automáticamente a <b>positivo</b>, para alimentar al algoritmo con casos positivos también. Los videos se mantienen en el servidor 7 días. Si el usuario guarda un movimiento (con un título y un mensaje descriptivo), se registra la fecha y hora y no se elimina a los 7 días, pero sí al mes. Los movimientos guardados se pueden compartir con un link público, registrando la fecha y hora en que se compartió. Si un movimiento no se guardó ni compartió, su video se elimina a los 7 días de su creación.</p>
    <p><b>Estado de salud de las cámaras.</b> Cada dispositivo cámara registra cada 5 minutos su estado de salud: nivel de batería, nivel de señal de conexión, fotogramas registrados por segundo y decibeles por segundo.</p>
    <p><b>Reportes.</b> El usuario puede ver sus movimientos desde el monitor y desde la web, iniciando sesión. Desde ambos puede obtener reportes de los movimientos detectados en un periodo para cada sitio o zona, y el estado de salud de cada dispositivo indicando la cantidad de desconexiones.</p>
    <p><b>Objetivo del producto:</b> gestionar movimientos detectados en zonas de vigilancia utilizando dispositivos como cámaras y obtener reportes relacionados con los movimientos y los dispositivos. <b>Alcance:</b> administrar sitios de vigilancia y sus tipos; administrar zonas de vigilancia; administrar niveles de sensibilidad; gestionar planes de vigilancia; gestionar dispositivos; gestionar movimientos; administrar usuarios con sus perfiles y permisos; generar reportes de movimientos detectados y de la salud de los dispositivos.</p>
    <p><b>Listado de casos de uso</b> (no exhaustivo):</p>"""
    h += P.tabla(['Caso de uso', 'Objetivo o breve descripción', 'Actor'], CU, 'lcu')
    h += '<p><b>Requerimientos no funcionales</b></p>' + P.tabla(['Nº', 'Nombre', 'Descripción', 'SPA', 'Justificación'], RNF, 'rnf')
    h += """<h3>Descomposición por subdominios (la da la cátedra)</h3>
    <p>Tres «service containment spaces»: <b>dominios core</b> (Aprendizaje sobre movimientos, Gestión de movimientos), <b>dominios de soporte</b> (Lugares de vigilancia, Cámaras, Planes de vigilancia, Tipos de cuentas de usuario) y <b>dominios genéricos</b> (Integración con Google, Integración con Meta, Notificaciones push, Usuarios). La vista de funcionalidad que da la cátedra está en la primera hoja apaisada.</p>
    <h2>Resolución</h2>
    <div class="porque">Una resolución posible, con el formato de los casos resueltos de la cátedra (App Reclamos y el tipo parcial del Consultorio, en el 2º parcial). Lo que más se evalúa: que cada caso de uso tenga una razón arquitectónica (un RNF, un subdominio núcleo, un actor secundario externo o un patrón que define a los demás) y que cada subdominio sea un microservicio con su base.</div>
    <h3>1 · Por qué cada caso de uso de la vista de funcionalidad</h3>"""
    h += P.tabla(['Caso de uso', 'Justificación'], JUST, 'just')
    h += '<h3>Subdominios y microservicios</h3><p>Cada subdominio es un microservicio (patrón <b>descomposición por subdominio</b>) con su propia base (<b>base de datos por servicio</b>); los genéricos de integración no guardan datos.</p>'
    h += P.tabla(['Tipo', 'Subdominio', 'Microservicio', 'Qué tiene y qué CU resuelve'], SUBDOMINIOS, 'just')
    h += """<h3>2 · Patrones de microservicios aplicados</h3><ul>
    <li><b>Descomposición por subdominio</b> y <b>base de datos por servicio</b>: un servicio por subdominio, con sus datos privados.</li>
    <li><b>API Gateway con Backends for Frontends:</b> un gateway para la app móvil, otro para la web y uno público para los sistemas externos (Google, Meta y el proveedor de notificaciones push).</li>
    <li><b>Multiple Services per Host</b> (RNF 10): todo en un solo servidor en la nube, cada servicio en su proceso o contenedor.</li></ul>
    <p>Ojo con lo que corre <b>en el celular</b>: la detección (cada 10 segundos, con los umbrales de la zona), el almacén local de videos con los 3 reintentos de sincronización y la medición de salud cada 5 minutos van en la app, no en el servidor. Las hojas que siguen tienen la vista de funcionalidad, el diseño global, el diseño detallado y el despliegue.</p>"""
    h += P.hoja('1 · Vista arquitectónica de la funcionalidad (la da la cátedra)', cu_ipcam(),
                '<p>El Administrador y el Vigilante heredan de Usuario el inicio de sesión. El 37 <b>extiende</b> al 36 (si hay movimiento, se sincroniza) e <b>incluye</b> al 38; el 49 extiende al 42. Los dispositivos y los servicios de Google y Meta son actores secundarios.</p>', alto=156)
    nota = """<ul><li><b>Interfaces de usuario:</b> la app móvil (modo cámara y modo monitor) y la web para administración y reportes.</li>
    <li><b>Backends for Frontends:</b> cada interfaz entra por su gateway; los sistemas externos, por el PublicAPIGateway.</li>
    <li><b>Un microservicio por subdominio</b>, cada uno con su base; los de integración (Google, Meta, push) sin base.</li></ul>"""
    h += P.hoja('2 · Vista arquitectónica del diseño: diseño global', global_ipcam(), nota, alto=128)
    h += P.hoja('2 · Vista arquitectónica del diseño: diseño detallado', detallado_ipcam(),
                '<p>Adentro de cada microservicio, sus componentes (entidades, lógica y persistencia) y la RestAPI que expone; en la app, los componentes que corren en el celular (detección, almacén local, sincronización con reintentos, salud y recepción de push).</p>', alto=136)
    nota = """<ul><li><b>Multiple Services per Host</b> (RNF 10): la web, los gateways, los microservicios, sus bases y el repositorio de videos en un único servidor en la nube.</li>
    <li>Los <b>smartphones</b> (Android 16 o iOS 26: RNF 2 y 4) se conectan por Wi-Fi, 3G o 4G (RNF 3). En modo cámara llevan la detección, el almacén local con los reintentos (RNF 7) y la medición de salud; en modo monitor, el streaming y la recepción de push (RNF 8).</li>
    <li>Los sistemas externos (Google para el login, RNF 5; Meta para publicar, RNF 9; el proveedor de push) se acceden por HTTPS desde los servicios de integración.</li></ul>"""
    h += P.hoja('3 · Vista arquitectónica del despliegue', despliegue_ipcam(), nota, alto=122)
    css = A.CSS + P1.CSS_EXTRA + P.CSS_EXTRA
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body>{h}</body></html>'


if __name__ == '__main__':
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    n = html_a_pdf(doc(), DEST, 'Diseño de Sistemas de Información · Final 21/04/2026 (IP CAM), resuelto', 'DSI · Final 21/04/2026 (IP CAM), resuelto')
    print(os.path.relpath(DEST, RAIZ), n, 'págs.')
