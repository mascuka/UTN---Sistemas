# Notas para trabajar en este repo

Todo está explicado en `LEEME.md`. Lo más importante para no romper nada:

- **El cifrado de `material/` se hace por tandas, solo cuando el dueño lo pide** (por ejemplo, al terminar una materia). En el trabajo de todos los días se suman y cambian archivos de `material/` sin cifrar, como siempre, y no se corre `cifrar.js` para no gastar tiempo ni tokens. Ver «Archivos cifrados» en `LEEME.md`.
- **Cuando el dueño pide cifrar:**
  - Los originales van al repo privado `mascuka/UTN---Sistemas-originales`. Hay que clonarlo al lado, en `../UTN---Sistemas-originales`, y la app de Claude en GitHub tiene que tener acceso a ese repo.
  - `node herramientas/cifrado/cifrar.js --revisar` muestra qué quedó sin cifrar.
  - `node herramientas/cifrado/cifrar.js` cifra lo nuevo o cambiado y guarda el original en el repo privado.
  - Después se hace commit y push en los dos repos.
  - Para usar las herramientas con archivos ya cifrados: `node herramientas/cifrado/cifrar.js --abrir`.
- No hay que cambiar ni crear las llaves: la privada está solo en Firebase (`llaves/archivos`); para cifrar alcanza con la pública (`cifrado/publica.json`). El service worker (`sw.js`) abre igual los archivos cifrados y los que no.
- **El material se elige; no se acumula.** El dueño pasa todo lo que tiene, con mucho repetido o que no sirve. La idea es tener los menos archivos posibles, pero que con eso se entienda todo y se apruebe:
  - Antes de subir, comparar lo que trata lo mismo (dos resúmenes, un libro y un apunte, filminas repetidas) y quedarse con el que lo explica más claro y más corto. Lo otro se descarta, aunque sea más completo.
  - Si un tema está repartido en muchas hojas que dicen lo mismo, conviene armar un solo archivo que lo explique bien.
  - Se prefiere lo que se lee rápido (50 hojas claras antes que un libro entero).
  - Después vienen el quiz, el banco de preguntas y lo que ayude a practicar.
  - Al terminar, contarle en una lista corta qué quedó, qué se descartó y por qué.
- **Los trabajos prácticos van siempre, en una parte aparte.** Los TP, laboratorios, exposiciones y demás entregables sirven de base para quien curse después, aunque el dueño no los mencione (no se acuerda de todo lo que pasa). Van en su propia parte, «Trabajos prácticos», al lado de los parciales (1º Parcial, 2º Parcial, Trabajos prácticos y, si hay, Final), nunca adentro de un parcial. Si hay resolución, va la resuelta, sin nombres, legajos ni mails del grupo.
- **Antes de descartar algo por «copia» o «repetido», mirar qué tiene adentro:** a veces la copia es la versión resuelta.
- **Parciales y finales de cualquier materia: en papel, anotados y después resueltos** (como en DSI y SSL). Si se ve solo una resolución con estilo de IA, la gente la ignora. Por cada examen:
  1. La hoja tal como la entrega la cátedra (encabezado, tabla de consignas, puntajes, tipografía), pasada en limpio y bien clara. Nunca la foto ni el escaneo: se transcribe.
  2. Encima, anotaciones a mano (letra manuscrita, resaltador, flechas): la respuesta corta de cada consigna y, si la hoja estaba corregida, lo que marcó el docente.
  3. Después, la resolución completa y clara, consigna por consigna.
  Herramientas: `herramientas/quiz/anotar.py` (anotaciones sobre un PDF), `dsi_parciales_papel.py` y `ssl_papel.py` (hojas tipo cátedra).
- Las reglas de Firestore están en `firestore.rules`, con el mail del dueño como `MAIL_DEL_DUEÑO`. Si cambian, el dueño las pega en Firebase con su mail real. El mail no se escribe en el repo, que es público.
